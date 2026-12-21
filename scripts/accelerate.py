"""Opt-in full-run continuation with grouped, single-token CUDA attention."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
import torch.nn.functional as F
from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS

import study
from common import RESULTS, WORK, fingerprint, read, records, write
from decoder import BATCH, CAPACITY, Decoder
from pruning import masked


def grouped_attention(module, query, key, value, attention_mask, dropout=0., scaling=None, **kwargs):
    """Both query heads in a group attend to exactly the same K/V and mask."""
    b, heads, length, dim = query.shape
    kv_heads = key.shape[1]
    if (length != 1 or heads != 2*kv_heads or dropout or query.requires_grad
            or attention_mask.shape != (b, 1, 1, key.shape[2])):
        raise ValueError("Expected Qwen3 single-token inference and one mask per batch row")
    grouped = query.reshape(b, kv_heads, 2, dim)
    output = F.scaled_dot_product_attention(grouped, key, value, attn_mask=attention_mask,
                                            dropout_p=0., is_causal=False, scale=scaling)
    return output.reshape(b, 1, heads, dim), None


@contextmanager
def grouped_steps(model):
    cfg = model.config
    original = cfg._attn_implementation
    key = "qwen3_grouped_decode"
    if original != "sdpa" or key in ALL_ATTENTION_FUNCTIONS:
        raise RuntimeError("Unexpected attention configuration")
    ALL_ATTENTION_FUNCTIONS[key] = grouped_attention
    try:
        cfg._attn_implementation = key
        yield
    finally:
        cfg._attn_implementation = original
        del ALL_ATTENTION_FUNCTIONS[key]


class GroupedDecoder(Decoder):
    def capture(self):
        # The original SDPA prefill runs outside capture. Graph replay retains
        # this layout for single tokens only, including the complete 512-slot mask.
        with grouped_steps(self.model):
            super().capture()


@torch.inference_mode()
def verify_attention():
    device = "cuda"
    rng = torch.Generator(device=device).manual_seed(42)
    def draw(heads, length):
        return torch.randn((BATCH, heads, length, 128), device=device, dtype=torch.bfloat16, generator=rng)
    for end in (2, 39, 128, 257, 511, CAPACITY):
        left = torch.arange(BATCH, device=device) % end
        slots = torch.arange(CAPACITY, device=device)
        mask = ((slots >= left[:, None]) & (slots < end))[:,None,None,:]
        q,k,v = draw(16,1), draw(8,CAPACITY), draw(8,CAPACITY)
        old = F.scaled_dot_product_attention(q, k.repeat_interleave(2,1), v.repeat_interleave(2,1),
                                             attn_mask=mask, scale=128**-0.5)
        new = grouped_attention(None,q,k,v,mask,scaling=128**-0.5)[0]
        if not torch.equal(new, old.transpose(1,2)):
            return False
    return True


@torch.inference_mode()
def trial(cls, model, inputs):
    decoder = cls(model)
    decoder.decode(inputs, 5)
    timings, outputs = [], []
    for _ in range(2):
        torch.cuda.synchronize()
        t = perf_counter()
        tokens = decoder.decode(inputs, 48)
        torch.cuda.synchronize()
        timings.append(perf_counter()-t)
        outputs.append(tokens.cpu())
    if not torch.equal(*outputs):
        raise RuntimeError("Nonrepeatable control batch")
    return timings, outputs[0]


def benchmark(model, tokenizer):
    prompts = [tokenizer.apply_chat_template([dict(role="user", content=
                f"List the integers from {i+1} through {i+80} in order, one per line.")],
                tokenize=False, add_generation_prompt=True, enable_thinking=False) for i in range(BATCH)]
    inputs = tokenizer(prompts, return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
    report = dict(attention_exact=verify_attention(), batch=BATCH, context=CAPACITY, enabled=False)
    if not report["attention_exact"]:
        return report
    # Test a real nonzero mask with identical inputs, greedy decoding and CUDA graph replay.
    with masked(model, [[0] for _ in model.model.layers]):
        plain, ref = trial(Decoder,model,inputs)
        fast, actual = trial(GroupedDecoder,model,inputs)
    exact = torch.equal(ref, actual)
    report.update(reference_seconds=plain, grouped_seconds=fast, token_ids_exact=exact,
                  compared_tokens=ref.numel(), speedup=median(plain)/median(fast),
                  enabled=exact and median(fast) < median(plain))
    return report


def run(minutes):
    original = study.batch_controls
    folder = RESULTS / "full"
    def validate(model, tokenizer):
        checks = original(model, tokenizer)
        result = benchmark(model, tokenizer)
        if result["enabled"]:
            study.Decoder = GroupedDecoder
            check = original(model,tokenizer)
            result["controls_exact"] = checks == check
            if check != checks:
                study.Decoder = Decoder
                result["enabled"] = False
        prior = records(WORK / "full/answers.jsonl")
        result.update(started_utc=datetime.now(timezone.utc).isoformat(),
                      prior_records=len(prior), prior_ids_hash=fingerprint([(r["config"],r["id"]) for r in prior]),
                      code_sha256=fingerprint(Path(__file__).read_text(encoding="utf8")),
                      scope="Single-token graph only. Same model, batch IDs, BF16, masks, attention window and scores.")
        dest = folder / "acceleration.json"
        log = read(dest) if dest.exists() else []
        write(dest, log+[result])
        print("Decoder check", result, flush=True)
        return checks
    study.batch_controls = validate
    try:
        study.study("full", minutes)
    finally:
        study.batch_controls = original
        study.Decoder = Decoder


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--minutes", type=float)
    run(parser.parse_args().minutes)
