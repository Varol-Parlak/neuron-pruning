"""Qwen3 intermediate-channel rankings and interventions."""
from contextlib import contextmanager
from copy import deepcopy

import torch
from torch import nn

from common import fingerprint

RATIOS = (1, 5, 10, 20, 30, 50)
REGIONS = {"early": (0, 9), "middle": (9, 19), "late": (19, 28)}
RULES = dict(baseline="unmodified", magnitude="L2(gate row, up row, down column)",
             activation="mean absolute gated activation per nonpadding token",
             random="CPU torch.randperm in layer order")


def grid(mode):
    yield "baseline", 0, 42, None
    for method in ("magnitude", "activation", "random"):
        if mode == "pilot" and method != "magnitude":
            continue
        for seed in ([42, 43, 44] if method == "random" and mode == "full" else [42]):
            for ratio in {"pilot": [5, 10, 20], "sampled": [10], "full": RATIOS}[mode]:
                yield method, ratio, seed, None
    if mode == "full":
        for region in REGIONS:
            yield "magnitude", None, 42, region


def counts(ratio, region=None, layers=28, width=6144):
    if region is None:
        return [(width * ratio + 50) // 100] * layers
    lo, hi = REGIONS[region]
    base, extra = divmod(9216, hi-lo)
    return [base + (i-lo < extra) if lo <= i < hi else 0 for i in range(layers)]


def mlps(model):
    return [block.mlp for block in model.model.layers]


@torch.inference_mode()
def rank(model, method, seed=42, calibration=()):
    nets = mlps(model)
    if method == "random":
        rng = torch.Generator().manual_seed(seed)
        return [torch.randperm(m.down_proj.in_features, generator=rng) for m in nets]
    scores = []
    if method == "magnitude":
        for m in nets:
            scores.append(sum(w.weight.float().square().sum(dim) for w, dim in
                              [(m.gate_proj, 1), (m.up_proj, 1), (m.down_proj, 0)]).sqrt())
    elif method == "activation":
        scores = [torch.zeros(m.down_proj.in_features, device=m.down_proj.weight.device) for m in nets]
        handles = []
        n = 0

        def collect(i):
            def hook(module, args):
                scores[i].add_((args[0].float().abs() * valid).sum((0, 1)))
            return hook
        try:
            for i, m in enumerate(nets):
                handles.append(m.down_proj.register_forward_pre_hook(collect(i)))
            for batch in calibration:
                valid = batch["attention_mask"].unsqueeze(-1)
                n += int(valid.sum())
                model.model(**batch, use_cache=False)
        finally:
            for hook in handles:
                hook.remove()
        if not n:
            raise ValueError("Empty calibration")
        scores = [s / n for s in scores]
    else:
        raise ValueError(method)
    return [s.cpu().argsort(stable=True) for s in scores]


def intervention(spec, order):
    method, ratio, seed, region = spec
    ns = counts(ratio, region)
    removed = [p[:n].tolist() for p, n in zip(order, ns, strict=True)] if order else [[] for _ in ns]
    total = sum(ns)
    name = f"layer-{region}" if region else ("baseline" if not ratio else f"{method}-{ratio}-s{seed}")
    meta = dict(name=name, method=method, seed=seed, region=region, requested_pct=ratio,
                rule=RULES[method], per_layer=ns, removed=total, realized_pct=100*total/(28*6144),
                local_pct=100*total/(max(1, sum(n > 0 for n in ns))*6144), mask_sha256=fingerprint(removed))
    return meta, removed


@contextmanager
def masked(model, removed):
    handles = []
    try:
        for m, indices in zip(mlps(model), removed, strict=True):
            w = m.down_proj.weight
            keep = w.new_ones(w.shape[1])
            keep[indices] = 0
            handles.append(m.down_proj.register_forward_pre_hook(
                lambda module, args, keep=keep: (args[0] * keep,)))
        yield
    finally:
        for hook in handles:
            hook.remove()


@torch.no_grad()
def physical_copy(model, removed):
    """Compact a separate CPU copy, including config for save/reload."""
    if len(set(map(len, removed))) != 1:
        raise ValueError("Physical copy requires uniform width")
    copy = deepcopy(model)
    for m, indices in zip(mlps(copy), removed, strict=True):
        keep = torch.ones(m.down_proj.in_features, dtype=torch.bool)
        keep[indices] = False
        for layer in (m.gate_proj, m.up_proj):
            layer.weight = nn.Parameter(layer.weight[keep], requires_grad=False)
            if layer.bias is not None:
                layer.bias = nn.Parameter(layer.bias[keep], requires_grad=False)
            layer.out_features = int(keep.sum())
        m.down_proj.weight = nn.Parameter(m.down_proj.weight[:, keep], requires_grad=False)
        m.down_proj.in_features = m.intermediate_size = int(keep.sum())
    copy.config.intermediate_size = m.intermediate_size
    return copy.eval()
