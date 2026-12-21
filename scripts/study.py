"""Frozen batched main study. Reuse completed sampled cells in the full grid."""
import argparse
from collections import defaultdict
from contextlib import nullcontext
from pathlib import Path
from time import perf_counter

import torch
from decoder import BATCH, CAPACITY, Decoder

from common import (BENCH, RESULTS, WORK, append, fingerprint, freeze, read, records,
                    suite, write)
from engine import CONTROL, EOS, LIMITS, controls, encode, load, perplexity
from pruning import grid, intervention, masked, rank
from run import projection, protocol, timing
from main_score import main_score

CAPS = dict(LIMITS, safe=256, unsafe=256)


def batches(items):
    groups = defaultdict(list)
    for x in items:
        groups[x["task"], x.get("subset")].append(x)
    for (task, _), group in groups.items():
        group.sort(key=lambda x: len(x["prompt"]))
        size = 1 if task == "ppl" else BATCH
        for i in range(0, len(group), size):
            yield group[i:i+size]


@torch.inference_mode()
def evaluate(decoder, tok, batch):
    task = batch[0]["task"]
    if task == "ppl":
        return [perplexity(decoder.model, tok, batch[0]["prompt"])]
    prompts = [tok.apply_chat_template([dict(role="user", content=x["prompt"])], tokenize=False,
                                       add_generation_prompt=True, enable_thinking=False) for x in batch]
    inputs = tok(prompts, return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
    ids = decoder.decode(inputs, CAPS[task])
    out = []
    for x, tokens, size in zip(batch, ids.tolist(), inputs.attention_mask.sum(1).tolist(), strict=True):
        stop = next((i+1 for i,v in enumerate(tokens) if v in EOS), None)
        tokens = tokens[:stop]
        answer = tok.decode(tokens, skip_special_tokens=True)
        out.append(dict(answer=answer, prompt_tokens=size, generated_tokens=len(tokens), truncated=stop is None,
                        **main_score(x, answer, stop is None)))
    return out


def batch_controls(model, tok):
    prompts = [tok.apply_chat_template([dict(role="user", content=p)], tokenize=False,
                                       add_generation_prompt=True, enable_thinking=False) for p in CONTROL]
    inputs = tok(prompts, return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")

    def probe():
        decoder = Decoder(model)
        first = decoder.decode(inputs, 12)
        repeated = decoder.decode(inputs, 12)
        if not torch.equal(first, repeated):
            raise RuntimeError("Cache isolation failed")
        output = []
        for row in first.tolist():
            stop = next((i+1 for i, v in enumerate(row) if v in EOS), None)
            output.append(row[:stop])
        return output

    base = probe()
    with masked(model, [[] for _ in range(28)]):
        zero = probe()
    with masked(model, [[0] for _ in range(28)]):
        probe()
    if not base == zero == probe():
        raise RuntimeError("Batched mask controls failed")
    return dict(token_ids=base, zero_identical=True, restored_identical=True, repeated_identical=True)


def study(mode, minutes):
    start = perf_counter()
    deadline = start + 60*minutes if minutes is not None else float("inf")
    items, specs = suite(mode), list(grid(mode))
    runs = WORK / mode
    runs.mkdir(exist_ok=True, parents=True)
    out = RESULTS / mode
    manifest = protocol(items, specs)
    manifest.update(batch_size=BATCH, context=CAPACITY, padding="left", max_tokens=CAPS,
                    batch_ids=[[x["id"] for x in b] for b in batches(items)])
    for module in ("study", "decoder", "main_score", "review", "analysis"):
        manifest["code"][module] = fingerprint(Path(__file__).with_name(module+".py").read_text(encoding="utf8"))
    calibration = read(BENCH / "calibration.json")
    if fingerprint(calibration) != manifest["calibration"]:
        raise ValueError("Calibration drift")
    model, tok = load()
    tok.padding_side = "left"
    checks = controls(model, tok)
    checks["batched"] = batch_controls(model, tok)
    freeze(out / "manifest.json", manifest)
    freeze(out / "controls.json", checks)
    print("Verified single and batched controls.", flush=True)
    path = runs / "answers.jsonl"
    if mode == "full" and not path.exists() and (WORK / "sampled/answers.jsonl").exists():
        origin = read(RESULTS / "sampled/manifest.json")
        if origin != dict(manifest, grid=[list(s) for s in grid("sampled")]):
            raise ValueError("Cannot reuse sampled runs with different provenance")
        prior = records(WORK / "sampled/answers.jsonl")
        if len(prior) == len(items)*4:
            for row in prior:
                append(path, row)
            for file in (RESULTS / "sampled/timing").glob("*.json"):
                write(out / "timing" / file.name, dict(read(file), source="sampled"))
    existing = records(path, repair=True)
    done = {(r["config"], r["id"]) for r in existing}
    if len(done) != len(existing):
        raise ValueError("Duplicate checkpoints")
    setup = perf_counter()-start
    history = existing.copy()
    pilot = records(WORK / "pilot/answers.jsonl")
    if pilot and not history:
        print("Single-example pilot estimate before batch speedup:")
        projection(items, pilot, len(specs), setup, 0)
    orders = {}
    for spec in specs:
        if perf_counter() >= deadline:
            return
        method, _, seed, _ = spec
        key = method, seed
        change = perf_counter()
        if method != "baseline" and key not in orders:
            orders[key] = rank(model, method, seed, (encode(tok, t, False) for t in calibration))
        meta, removed = intervention(spec, orders.get(key))
        name = meta["name"]
        freeze(out / "masks" / f"{name}.json", meta)
        rows = [r for r in existing if r["config"] == name]
        if len(rows) == len(items) and (out / "timing" / f"{name}.json").exists():
            continue
        torch.cuda.reset_peak_memory_stats()
        with masked(model, removed) if method != "baseline" else nullcontext():
            decoder = Decoder(model)
            torch.cuda.synchronize()
            elapsed = perf_counter()-change
            print(name, "resume at", len(rows), flush=True)
            for batch in batches(items):
                if all((name, x["id"]) in done for x in batch):
                    continue
                if perf_counter() >= deadline:
                    print("Time budget reached. Repeat command to resume.")
                    return
                # Repeat a partially recorded batch intact so padding and arithmetic never change.
                t = perf_counter()
                output = evaluate(decoder, tok, batch)
                seconds = (perf_counter()-t)/len(batch)
                for x, result in zip(batch, output, strict=True):
                    if (name, x["id"]) in done:
                        continue
                    row = dict(config=name, id=x["id"], task=x["task"], seconds=seconds,
                               peak_bytes=torch.cuda.max_memory_allocated(), **result)
                    append(path, row)
                    rows.append(row)
                    history.append(row)
                print(name, batch[0]["task"], len(rows), "/", len(items), flush=True)
                if len(rows) % 100 < len(batch) or len(rows) == len(items):
                    projection(items, history, len(specs), setup, elapsed)
            del decoder
        times = timing(rows)
        write(out / "timing" / f"{name}.json", dict(tasks=times, setup_seconds=setup,
              change_seconds=elapsed, peak_bytes=max(r["peak_bytes"] for r in rows),
              slowest_task=max(times, key=lambda k: times[k]["seconds"])))
    print(f"Complete. Session duration {(perf_counter()-start)/60:.2f} min.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("sampled","full"))
    p.add_argument("--minutes", type=float)
    args = p.parse_args()
    study(args.mode, args.minutes)
