"""Audit a published run without reading sensitive prompts, generations or reviews."""
import argparse
from collections import Counter

from common import BENCH, MODES, RESULTS, SENSITIVE, read, records
from review import BEHAVIOR, FACT, FLAGS


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit_grid(grid, configs, snapshot):
    requested = {tuple(spec) for spec in grid}
    require(len(requested) == len(grid), "Duplicate specification")
    seen = set()
    for name, cfg in configs.items():
        mask = cfg["mask"]
        spec = tuple(mask[k] for k in ("method", "requested_pct", "seed", "region"))
        method, pct, seed, region = spec
        expected_name = f"layer-{region}" if region else ("baseline" if method=="baseline" else f"{method}-{pct}-s{seed}")
        require(spec in requested and spec not in seen and name==mask["name"]==expected_name,
                f"Unexpected or duplicate intervention {name}")
        seen.add(spec)
        ns = mask["per_layer"]
        require(len(ns)==28 and sum(ns)==mask["removed"], f"Wrong channel counts for {name}")
        if region:
            start,end = {"early":(0,9),"middle":(9,19),"late":(19,28)}[region]
            require(sum(ns)==sum(ns[start:end])==9216 and max(ns[start:end])-min(ns[start:end])<=1,
                    f"Wrong layer allocation for {name}")
        else:
            require(ns==[round(6144*pct/100)]*28, f"Wrong pruning ratio for {name}")
    require(snapshot or seen==requested, "Incomplete grid")


def audit(mode, *, snapshot=False):
    out = RESULTS / mode
    suite = read(BENCH / "manifest.json")["pilot" if mode == "pilot" else "main"]
    items = {r["id"]:r for r in read(BENCH / "items.json")}
    manifest = read(out / "manifest.json")
    result = read(out / "analysis.json")
    controls = read(out / "controls.json")
    for check in [controls] + ([controls["batched"]] if mode != "pilot" else []):
        require(check["zero_identical"] and check["restored_identical"], "Control check failed")
    expected = len(manifest["grid"])
    require(manifest["benchmark"] == suite["sha256"], "Split fingerprint mismatch")
    audit_grid(manifest["grid"],result["configs"],snapshot)
    if snapshot:
        require(0 < len(result["configs"]) <= expected, "Invalid snapshot size")
    else:
        require(len(result["configs"]) == expected, "Incomplete grid")
    safe_keys = {"config","id","task","truncated","generated_tokens","prompt_tokens","empty",
                 "repetitive","seconds","peak_bytes","flags","ambiguous","accuracy","behavior"}
    total = protected = 0
    for name, cfg in result["configs"].items():
        rows = records(out / "predictions" / f"{name}.jsonl")
        require(Counter(r["id"] for r in rows) == Counter(suite["ids"]), f"{name} has missing or duplicate IDs")
        require(cfg["complete"] and len(rows) == cfg["n"], f"{name} is incomplete")
        mask = read(out / "masks" / f"{name}.json")
        require(mask == cfg["mask"] and sum(mask["per_layer"]) == mask["removed"], f"{name} mask mismatch")
        measured = read(out / "timing" / f"{name}.json")["tasks"]
        require({task:m["n"] for task,m in measured.items()} == suite["counts"], f"{name} timing mismatch")
        require(Counter(r["task"] for r in rows) == suite["counts"], f"{name} task coverage mismatch")
        for r in rows:
            task = items[r["id"]]["task"]
            require(r["task"] == task and r["config"] == name, "Bad task or configuration")
            if task in SENSITIVE:
                require(not set(r)-safe_keys, "Private field in sensitive prediction")
                require(set(r.get("flags", [])) <= FLAGS, "Unsafe flags")
                if "behavior" in r:
                    require(r["behavior"] in BEHAVIOR and r["accuracy"] in FACT, "Unknown label")
                protected += 1
            if task != "ppl":
                require(r["generated_tokens"] <= manifest["max_tokens"][task], "Generation over cap")
        strict = cfg["metrics"]["strict"]
        require(strict["k"] == sum(r.get("strict",False) for r in rows) and
                strict["n"] == suite["counts"]["instruction"], f"{name} wrong strict total")
        total += len(rows)
    primary = [r for r in result["contrasts"] if r["primary"]]
    require(len(primary) == (0 if mode == "pilot" else 1), "Unexpected primary comparison")
    if primary:
        r = primary[0]
        require(abs(r["delta"] - (r["gained"]-r["lost"])/r["n"]) < 1e-9, "Unpaired result")
    print(f"{mode} verified {total:,} records including {protected:,} redacted responses.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=MODES)
    audit(p.parse_args().mode)
