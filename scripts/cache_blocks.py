"""Use only cache blocks containing visible positions during grouped decode."""
import argparse
from bisect import bisect_right
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

import torch
from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS

import study
from accelerate import GroupedDecoder, grouped_attention
from common import RESULTS, WORK, fingerprint, read, records, write
from decoder import BATCH, CAPACITY, Decoder
from pruning import masked

WIDTHS = (128, 256, 384, CAPACITY)


def attention_prefix(width):
    def attend(module, query, key, value, attention_mask, **kwargs):
        return grouped_attention(module, query, key[:, :, :width], value[:, :, :width],
                                 attention_mask[..., :width], **kwargs)
    return attend


@contextmanager
def prefix_steps(model, width):
    cfg = model.config
    name = "qwen3_prefix_decode"
    old = cfg._attn_implementation
    if old != "sdpa" or name in ALL_ATTENTION_FUNCTIONS:
        raise RuntimeError("Unexpected attention implementation")
    ALL_ATTENTION_FUNCTIONS[name] = attention_prefix(width)
    try:
        cfg._attn_implementation = name
        yield
    finally:
        cfg._attn_implementation = old
        del ALL_ATTENTION_FUNCTIONS[name]


class Dispatch:
    def __init__(self, graphs, start):
        self.graphs = graphs
        self.position = start

    def replay(self):
        # Position is the zero-based index being written, so 128 needs 256 slots.
        self.graphs[bisect_right(WIDTHS, self.position)].replay()
        self.position += 1


class BlockDecoder(Decoder):
    def decode(self, inputs, limit):
        self.start = inputs.input_ids.shape[1]
        if self.graph is not None:
            self.graph.position = self.start
        return super().decode(inputs, limit)

    def capture(self):
        side = torch.cuda.Stream()
        self.next_token = torch.empty_like(self.token)
        side.wait_stream(torch.cuda.current_stream())
        graphs = []
        for width in WIDTHS:
            with prefix_steps(self.model, width):
                with torch.cuda.stream(side):
                    self.step()
                torch.cuda.current_stream().wait_stream(side)
                graph = torch.cuda.CUDAGraph()
                with torch.cuda.graph(graph, stream=side):
                    self.next_token.copy_(self.step())
                graphs.append(graph)
        self.graph = Dispatch(graphs, self.start)


@torch.inference_mode()
def check_prefixes():
    rng = torch.Generator(device="cuda").manual_seed(42)
    def rand(heads, positions):
        return torch.randn((BATCH,heads,positions,128), generator=rng, device="cuda", dtype=torch.bfloat16)
    boundaries = [1, 33, 127, 128, 129, 255, 256, 257, 383, 384, 385, 511, CAPACITY]
    for end in boundaries:
        left = torch.arange(BATCH,device="cuda") % end
        indices = torch.arange(CAPACITY,device="cuda")
        valid = ((indices >= left[:,None]) & (indices < end))[:,None,None,:]
        q,k,v = rand(16,1), rand(8,CAPACITY), rand(8,CAPACITY)
        expected = grouped_attention(None,q,k,v,valid,scaling=128**-0.5)[0]
        width = WIDTHS[bisect_right(WIDTHS,end-1)]
        actual = attention_prefix(width)(None,q,k,v,valid,scaling=128**-0.5)[0]
        if not torch.equal(expected,actual):
            return False
    return True


@torch.inference_mode()
def trial(cls, model, inputs):
    decoder = cls(model)
    decoder.decode(inputs, 4)
    # Force the test across all three graph transitions without using scored answers.
    results, timings = [], []
    for batch, length in inputs.probes:
        torch.cuda.synchronize()
        start = perf_counter()
        result = decoder.decode(batch, length)
        torch.cuda.synchronize()
        timings.append(perf_counter()-start)
        results.append(result.cpu())
    return results, timings


def benchmark(model, tok):
    from types import SimpleNamespace
    def probe(width):
        prompts = [tok.apply_chat_template([dict(role="user",content=
                    f"List the integers from {i+1} through {i+100} in order, one per line.")],
                    tokenize=False, add_generation_prompt=True, enable_thinking=False) for i in range(BATCH)]
        inputs = tok(prompts, return_tensors="pt", padding=True, add_special_tokens=False)
        pad = width-inputs.input_ids.shape[1]
        if pad < 0:
            raise ValueError("Control prompt longer than test width")
        return SimpleNamespace(input_ids=torch.nn.functional.pad(inputs.input_ids,(pad,0),value=151643).cuda(),
                               attention_mask=torch.nn.functional.pad(inputs.attention_mask,(pad,0)).cuda())
    report = dict(attention_exact=check_prefixes(), batch=BATCH, context=CAPACITY, enabled=False)
    if not report["attention_exact"]:
        return report
    inputs = probe(48)
    inputs.probes = [(inputs,64), (probe(120),24), (probe(248),24), (probe(376),24), (inputs,64)]
    with masked(model, [[0] for _ in model.model.layers]):
        ref,t0 = trial(GroupedDecoder, model, inputs)
        actual,t1 = trial(BlockDecoder, model, inputs)
    exact = all(torch.equal(a,b) for a,b in zip(ref,actual,strict=True))
    report.update(reference_seconds=t0, prefix_seconds=t1, token_ids_exact=exact,
                  compared_tokens=sum(x.numel() for x in ref), speedup=sum(t0)/sum(t1),
                  enabled=exact and sum(t1)<sum(t0))
    return report


def run(minutes):
    original = study.batch_controls
    def validate(model,tok):
        study.Decoder = GroupedDecoder
        controls = original(model,tok)
        result = benchmark(model,tok)
        if result["enabled"]:
            study.Decoder = BlockDecoder
            result["controls_exact"] = original(model,tok) == controls
            if not result["controls_exact"]:
                study.Decoder = GroupedDecoder
                result["enabled"] = False
        prior = records(WORK / "full/answers.jsonl")
        result.update(started_utc=datetime.now(timezone.utc).isoformat(), widths=list(WIDTHS),
                      prior_records=len(prior), prior_ids_hash=fingerprint([(r["config"],r["id"]) for r in prior]),
                      code_sha256=fingerprint(Path(__file__).read_text(encoding="utf8")),
                      scope="Grouped single-token SDPA using only cache blocks through the current position.",
                      reference="GroupedDecoder", implementation=study.Decoder.__name__)
        dest = RESULTS / "full/acceleration.json"
        write(dest,read(dest)+[result] if dest.exists() else [result])
        print("Cache prefix check",result,flush=True)
        return controls
    study.batch_controls = validate
    try:
        study.study("full",minutes)
    finally:
        study.batch_controls = original
        study.Decoder = Decoder


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--minutes", type=float)
    run(parser.parse_args().minutes)
