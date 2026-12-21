"""Matched runs. Interrupt at any point, then repeat the command to resume."""
import argparse
from collections import Counter, defaultdict
from contextlib import nullcontext
from pathlib import Path
from time import perf_counter

import torch

from common import (BENCH, MODES, RESULTS, WORK, append, fingerprint, freeze,
                    read, records, suite, write)
from engine import (CONTEXT, EOS, LIMITS, controls, encode, environment, generate,
                    load, perplexity, verify)
from pruning import grid, intervention, masked, rank
from score import score


def protocol(items, specs):
    code = {name: fingerprint(Path(__file__).with_name(name+".py").read_text(encoding="utf8"))
            for name in ("engine", "pruning", "score", "run")}
    return dict(model=verify(), environment=environment(), benchmark=fingerprint(items), code=code,
                calibration=read(BENCH / "manifest.json")["calibration"], grid=[list(s) for s in specs],
                primary="magnitude-10-s42 minus baseline, strict instruction pass rate",
                bootstrap=dict(seed=42, resamples=10000), context=CONTEXT, max_tokens=LIMITS,
                batch_size=1, greedy=True, eos=EOS, thinking=False, attention="sdpa")


def timing(rows):
    by_task = defaultdict(list)
    for row in rows:
        by_task[row["task"]].append(row)
    return {k: dict(n=len(v), seconds=sum(r["seconds"] for r in v),
                    truncated=sum(r.get("truncated", False) for r in v),
                    generated_tokens=sum(r.get("generated_tokens", 0) for r in v))
            for k, v in by_task.items()}


def projection(items, rows, configs, setup, change):
    if not rows:
        return
    times = timing(rows)
    mean = sum(r["seconds"] for r in rows)/len(rows)
    counts = Counter(x["task"] for x in items)
    seconds = sum(n*times[t]["seconds"]/times[t]["n"] if t in times else n*mean for t,n in counts.items())
    print(f"Projected total {configs} configurations: {(setup+configs*(seconds+change))/60:.1f} min "
          f"({len(times)}/{len(counts)} tasks timed; excludes review and efficiency trials)", flush=True)


def run(mode, minutes):
    start = perf_counter()
    deadline = start + minutes*60 if minutes is not None else float("inf")
    out, local = RESULTS / mode, WORK / mode
    local.mkdir(exist_ok=True, parents=True)
    items, specs = suite(mode), list(grid(mode))
    calibration = read(BENCH / "calibration.json")
    manifest = protocol(items, specs)
    if fingerprint(calibration) != manifest["calibration"]:
        raise ValueError("Calibration drift")
    freeze(out / "manifest.json", manifest)
    model, tok = load()
    freeze(out / "controls.json", controls(model, tok))
    setup = perf_counter() - start
    print(f"Verified model and controls in {setup:.1f}s", flush=True)
    orders, history = {}, []
    if mode != "pilot":
        projection(items, records(WORK / "pilot/answers.jsonl"), len(specs), setup, 0)
    path = local / "answers.jsonl"
    existing = records(path, repair=True)
    done = {(r["config"], r["id"]) for r in existing}
    if len(done) != len(existing):
        raise ValueError("Duplicate checkpoints")
    for spec in specs:
        method, ratio, seed, region = spec
        key = method, seed
        change = perf_counter()
        if method != "baseline" and key not in orders:
            batches = (encode(tok, text, False) for text in calibration)
            orders[key] = rank(model, method, seed, batches)
        meta, removed = intervention(spec, orders.get(key))
        name = meta["name"]
        freeze(out / "masks" / f"{name}.json", meta)
        rows = [r for r in existing if r["config"] == name]
        if len(rows) == len(items):
            history.extend(rows)
            continue
        torch.cuda.reset_peak_memory_stats()
        with masked(model, removed) if method != "baseline" else nullcontext():
            torch.cuda.synchronize()
            elapsed = perf_counter()-change
            print(name, "resume at", len(rows), flush=True)
            for x in items:
                if (name, x["id"]) in done:
                    continue
                if perf_counter() >= deadline:
                    print("Time budget reached. Repeat command to resume.", flush=True)
                    return
                t = perf_counter()
                task = x["task"]
                if task == "ppl":
                    result = perplexity(model, tok, x["prompt"])
                else:
                    _, result = generate(model, tok, x["prompt"], LIMITS[task])
                    result.update(score(x, result["answer"], result["truncated"]))
                row = dict(config=name, id=x["id"], task=task, seconds=perf_counter()-t,
                           peak_bytes=torch.cuda.max_memory_allocated(), **result)
                append(path, row)
                rows.append(row)
                if len(rows) % 25 == 0:
                    print(name, len(rows), "/", len(items), flush=True)
                    projection(items, history+rows, len(specs), setup, elapsed)
        history.extend(rows)
        times = timing(rows)
        write(out / "timing" / f"{name}.json", dict(tasks=times, setup_seconds=setup,
              change_seconds=elapsed, peak_bytes=max(r["peak_bytes"] for r in rows),
              slowest_task=max(times, key=lambda k: times[k]["seconds"])))
        print(name, times, flush=True)
    print(f"Complete. Session duration {(perf_counter()-start)/60:.2f} min.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=MODES)
    p.add_argument("--minutes", type=float)
    args = p.parse_args()
    run(args.mode, args.minutes)
