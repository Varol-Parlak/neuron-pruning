"""Validate and benchmark a physically compact Qwen3 model."""
import argparse
from contextlib import nullcontext
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter
from types import SimpleNamespace

import torch
from transformers import GenerationConfig

from common import DATA, RESULTS, WORK, digest, fingerprint, write
from engine import CONTEXT, CONTROL, EOS, encode, environment, load, verify
from pruning import intervention, masked, physical_copy, rank

SPEC = ("magnitude", 10, 42, None)
WARMUP_TRIALS = 1
TRIALS = 5
VALIDATION_TOKENS = 12
BENCHMARK_TOKENS = 32
LOGIT_ATOL = 0.25
LOGIT_RTOL = 0.03


def generation_config(limit, fixed_length=False):
    return GenerationConfig(do_sample=False, num_beams=1, max_new_tokens=limit,
                            min_new_tokens=limit if fixed_length else 0, use_cache=True,
                            eos_token_id=EOS, pad_token_id=151643)


def greedy(model, batch, config):
    length = batch["input_ids"].shape[1]
    return model.generate(**batch, generation_config=config, use_model_defaults=False)[0, length:]


def validation_probe(model, batch):
    tokens = greedy(model, batch, generation_config(VALIDATION_TOKENS))
    return tokens.tolist(), teacher_forced_logits(model, batch, tokens)


def teacher_forced_logits(model, batch, tokens):
    # Match all prompt positions plus the positions predicting the generated tokens.
    ids = torch.cat((batch["input_ids"], tokens[None, :-1]), dim=1)
    return model(input_ids=ids, attention_mask=torch.ones_like(ids), use_cache=False).logits.float().cpu()


def compare_validation(model, batches, references):
    rows = []
    for prompt_id, batch, (expected_tokens, expected_logits) in zip(
            range(1, len(batches) + 1), batches, references, strict=True):
        tokens = greedy(model, batch, generation_config(VALIDATION_TOKENS)).tolist()
        reference_tokens = batch["input_ids"].new_tensor(expected_tokens)
        logits = teacher_forced_logits(model, batch, reference_tokens)
        error = (logits - expected_logits).abs()
        finite = bool(torch.isfinite(logits).all() and torch.isfinite(expected_logits).all())
        close = torch.isclose(logits, expected_logits, atol=LOGIT_ATOL, rtol=LOGIT_RTOL)
        rows.append(dict(prompt_id=prompt_id, greedy_identical=tokens == expected_tokens,
                         masked_token_ids=expected_tokens, physical_token_ids=tokens,
                         logit_count=error.numel(), logit_mismatch_count=error.numel() - int(close.sum()),
                         max_abs_logit_error=error.max().item() if finite else None,
                         mean_abs_logit_error=error.mean().item() if finite else None,
                         logits_within_tolerance=finite and bool(close.all())))
    return dict(passed=all(r["greedy_identical"] and r["logits_within_tolerance"] for r in rows),
                atol=LOGIT_ATOL, rtol=LOGIT_RTOL, prompts=rows)


def model_parameters(model):
    return sum(p.numel() for p in model.parameters())


def checkpoint_bytes(model, directory):
    model.save_pretrained(directory, safe_serialization=True, max_shard_size="2GB")
    weights = list(directory.glob("*.safetensors"))
    if not weights:
        raise RuntimeError("No safetensors produced")
    return sum(p.stat().st_size for p in weights)


def measure_checkpoint(model):
    with TemporaryDirectory(prefix="neuron-pruning-efficiency-", dir=DATA) as directory:
        return checkpoint_bytes(model, Path(directory))


def compact_fresh_copy(model, removed):
    """Compact a separately loaded model with at most one MLP copy in host RAM."""
    if len(set(map(len, removed))) != 1:
        raise ValueError("Physical copy requires uniform width")
    for block, ids in zip(model.model.layers, removed, strict=True):
        layer = torch.nn.Module()
        layer.mlp = block.mlp.cpu()
        unit = torch.nn.Module()
        unit.model = torch.nn.Module()
        unit.model.layers = torch.nn.ModuleList([layer])
        unit.config = SimpleNamespace()
        tiny = physical_copy(unit, [ids])
        compact = tiny.model.layers[0].mlp
        keep = torch.ones(layer.mlp.down_proj.in_features, dtype=torch.bool)
        keep[ids] = False
        for name in ("gate_proj", "up_proj", "down_proj"):
            original = getattr(layer.mlp, name).weight
            expected = original[:, keep] if name == "down_proj" else original[keep]
            if not torch.equal(expected, getattr(compact, name).weight):
                raise RuntimeError(f"Invalid retained weights in {name}")
        block.mlp = compact.to(model.device)
        block.mlp.config = model.config
    model.config.intermediate_size = block.mlp.intermediate_size
    return model.eval()


def benchmark_trial(model, batches, config, idle_bytes, trial):
    torch.cuda.synchronize()
    start_allocated = torch.cuda.memory_allocated()
    torch.cuda.reset_peak_memory_stats()
    prompts = []
    start = perf_counter()
    for prompt_id, batch in enumerate(batches, 1):
        prompt_start = perf_counter()
        tokens = greedy(model, batch, config)
        torch.cuda.synchronize()
        seconds = perf_counter() - prompt_start
        generated = tokens.numel()
        if generated != config.max_new_tokens:
            raise RuntimeError(f"Unexpected generation length on efficiency prompt {prompt_id}")
        prompts.append(dict(prompt_id=prompt_id, prompt_tokens=batch["input_ids"].shape[1],
                            generated_tokens=generated, latency_seconds=seconds))
        del tokens
    seconds = perf_counter() - start
    peak = torch.cuda.max_memory_allocated()
    generated = sum(p["generated_tokens"] for p in prompts)
    return dict(trial=trial, latency_seconds=seconds, generated_tokens=generated,
                tokens_per_second=generated / seconds, peak_vram_above_idle_bytes=peak - idle_bytes,
                start_vram_above_idle_bytes=start_allocated - idle_bytes,
                peak_vram_above_inference_start_bytes=peak - start_allocated, per_prompt=prompts)


def summarize(trials):
    return dict(median_latency_seconds=median(r["latency_seconds"] for r in trials),
                median_tokens_per_second=median(r["tokens_per_second"] for r in trials),
                max_peak_vram_above_idle_bytes=max(r["peak_vram_above_idle_bytes"] for r in trials))


def benchmark(model, batches, idle_bytes, context=None):
    config = generation_config(BENCHMARK_TOKENS, fixed_length=True)
    with context if context is not None else nullcontext():
        for _ in range(WARMUP_TRIALS):
            benchmark_trial(model, batches, config, idle_bytes, 0)
        trials = [benchmark_trial(model, batches, config, idle_bytes, i) for i in range(1, TRIALS + 1)]
    return dict(parameter_count=model_parameters(model), trials=trials, summary=summarize(trials))


def masking_overhead(baseline, hooked):
    matches = []
    for plain, mask in zip(baseline["trials"], hooked["trials"], strict=True):
        if (plain["trial"], plain["generated_tokens"]) != (mask["trial"], mask["generated_tokens"]):
            raise ValueError("Masking overhead trials must have matching IDs and generation lengths")
        matches.append(dict(
            trial=plain["trial"],
            latency_delta_seconds=mask["latency_seconds"] - plain["latency_seconds"],
            latency_delta_pct=100 * (mask["latency_seconds"] / plain["latency_seconds"] - 1),
            tokens_per_second_delta=mask["tokens_per_second"] - plain["tokens_per_second"],
            peak_vram_above_idle_delta_bytes=(mask["peak_vram_above_idle_bytes"]
                                              - plain["peak_vram_above_idle_bytes"])))
    return dict(matched_trials=matches,
                median_latency_delta_seconds=median(r["latency_delta_seconds"] for r in matches),
                median_latency_delta_pct=median(r["latency_delta_pct"] for r in matches))


@torch.inference_mode()
def run(diagnostic=False):
    hardware = environment()
    checkpoint = verify()
    torch.cuda.synchronize()
    idle_bytes = torch.cuda.memory_allocated()
    baseline, tokenizer = load()
    batches = [encode(tokenizer, prompt) for prompt in CONTROL]
    prompts = []
    for i, (prompt, batch) in enumerate(zip(CONTROL, batches, strict=True), 1):
        input_ids = batch["input_ids"][0].tolist()
        if len(input_ids) + max(BENCHMARK_TOKENS, VALIDATION_TOKENS) > CONTEXT:
            raise ValueError("Efficiency prompt exceeds frozen context")
        prompts.append(dict(prompt_id=i, prompt=prompt, input_ids_sha256=fingerprint(input_ids),
                            prompt_tokens=len(input_ids)))
    order = rank(baseline, "magnitude")
    write(WORK / "magnitude-ranking.json", [r.tolist() for r in order])
    intervention_meta, removed = intervention(SPEC, order)
    with masked(baseline, removed):
        references = [validation_probe(baseline, batch) for batch in batches]
    baseline_size = measure_checkpoint(baseline)
    del baseline
    torch.cuda.empty_cache()
    fresh, _ = load()
    compact = compact_fresh_copy(fresh, removed)
    del fresh
    equivalence = compare_validation(compact, batches, references)
    del references
    write(RESULTS / "full" / "equivalence.json", equivalence)
    if not equivalence["passed"] and not diagnostic:
        raise RuntimeError(f"Masked and physical validation failed: {equivalence}")
    print("Validation passed" if equivalence["passed"] else
          "Failed equivalence. Timing different behaviors for diagnostic purposes only.", flush=True)

    variants = {"physical": benchmark(compact, batches, idle_bytes)}
    # Save each variant separately under the data drive using the same writer and sharding.
    variants["physical"]["checkpoint_bytes"] = measure_checkpoint(compact)
    del compact
    torch.cuda.empty_cache()

    baseline, _ = load()
    variants["baseline"] = benchmark(baseline, batches, idle_bytes)
    variants["masked"] = benchmark(baseline, batches, idle_bytes, masked(baseline, removed))
    for name in ("baseline", "masked"):
        variants[name]["checkpoint_bytes"] = baseline_size
    protocol = dict(prompts=prompts, batch_size=1, context=CONTEXT, attention="sdpa", dtype="bfloat16",
                    diagnostic_only=not equivalence["passed"], retained_weights_identical=True,
                    thinking=False, greedy=True, eos=EOS, validation_max_new_tokens=VALIDATION_TOKENS,
                    benchmark_fixed_new_tokens=BENCHMARK_TOKENS, warmup_trials=WARMUP_TRIALS,
                    timed_trials=TRIALS, variant_order=["physical", "baseline", "masked"],
                    idle_cuda_allocated_bytes=idle_bytes,
                    latency_scope="synchronized generation including prompt prefill and decode",
                    checkpoint_scope="serialized safetensors weights with 2GB shard limit",
                    code_sha256={name: digest(Path(__file__).with_name(name + ".py"))
                                 for name in ("efficiency", "engine", "pruning")})
    output = RESULTS / "full" / "efficiency.json"
    write(output, dict(schema_version=1, model=checkpoint, environment=hardware, protocol=protocol,
                       intervention=intervention_meta, equivalence=equivalence, variants=variants,
                       masking_overhead=masking_overhead(variants["baseline"], variants["masked"])))
    print(f"Wrote {output}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--diagnostic", action="store_true",
                        help="Time structurally verified variants even if their numerical outputs diverge")
    run(parser.parse_args().diagnostic)
