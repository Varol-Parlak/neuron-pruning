"""Audit a published run without reading sensitive prompts, generations or reviews."""
import argparse
from collections import Counter

from common import BENCH, MODES, RESULTS, SENSITIVE, read, records
from review import BEHAVIOR, FACT, FLAGS


def require(condition, message):
    if not condition:
        raise ValueError(message)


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
        require(sum(x["n"] for x in read(out / "timing" / f"{name}.json")["tasks"].values()) == len(rows),
                f"{name} timing mismatch")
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
