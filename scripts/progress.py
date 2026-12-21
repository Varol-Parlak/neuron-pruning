"""Read-only checkpoint audit and an interim report for completed cells."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from time import monotonic, sleep

from analysis import paired
from common import BENCH, RESULTS, WORK, fingerprint, read, records


def summarize_checkpoint():
    out = RESULTS / "full"
    manifest = read(out / "manifest.json")
    data = read(BENCH / "manifest.json")["main"]
    if manifest["benchmark"] != data["sha256"]:
        raise ValueError("Wrong evaluation set")
    expected = set(data["ids"])
    tasks = {r["id"]:r["task"] for r in read(BENCH / "items.json")}
    source = records(WORK / "full/answers.jsonl")
    cells = defaultdict(dict)
    for r in source:
        name, q = r["config"], r["id"]
        if q in cells[name] or q not in expected or r["task"] != tasks[q]:
            raise ValueError("Unexpected or duplicate question")
        if r["task"] != "ppl" and r["generated_tokens"] > manifest["max_tokens"][r["task"]]:
            raise ValueError("Generation cap exceeded")
        cells[name][q] = r
    for event in read(out / "acceleration.json") if (out / "acceleration.json").exists() else []:
        prefix = [(r["config"], r["id"]) for r in source[:event["prior_records"]]]
        if fingerprint(prefix) != event["prior_ids_hash"]:
            raise ValueError("Pre-switch checkpoint has changed")
    complete = {name:group for name,group in cells.items() if group.keys() == expected}
    for name, group in complete.items():
        if dict(Counter(r["task"] for r in group.values())) != data["counts"]:
            raise ValueError("Task counts differ")
        mask = read(out / "masks" / (name+".json"))
        if mask["name"] != name or sum(mask["per_layer"]) != mask["removed"]:
            raise ValueError("Mask metadata mismatch")
    if "baseline" not in complete:
        raise ValueError("Baseline incomplete")
    n = len(manifest["grid"])
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = ["# Full study · completed configurations", "",
             f"At {stamp}, **{len(complete)} of {n} configurations** had all {len(expected)} observations. "
             f"The local checkpoint held {len(source):,} unique records out of {n*len(expected):,}.", "",
             "Only complete configurations enter the table. Every row has the same 800 generation prompts and "
             "five held-out passages. The sampled configurations count once. "
             + ("[AI review](ai/REPORT.md) covers the sensitive and language responses. Human validation is pending."
                if (out / "ai/REPORT.md").exists() else "Safety judgments are pending."), "",
             "The primary comparison is 10% magnitude pruning against baseline. Other differences are exploratory. "
             "Intervals use 10,000 paired resamples of instruction IDs. No interim significance tests are used.", "",
             "| Configuration | Strict /100 | Difference in pp (95% CI) | Joint /50 | HellaSwag /200 | GSM8K /100 | Truncated /800 |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    def strict(group):
        return {q:r["strict"] for q,r in group.items() if r["task"] == "instruction"}
    base = strict(complete["baseline"])
    def order(name):
        m = read(out / "masks" / (name+".json"))
        return (name != "baseline", m["region"] or "", m["method"], m["seed"], m["requested_pct"] or 0)
    for name in sorted(complete, key=order):
        group = complete[name]
        checks = strict(group)
        difference = "—"
        if name != "baseline":
            contrast = paired(base,checks)
            lo, hi = contrast["ci"]
            difference = f"{100*contrast['delta']:+.0f} ({100*lo:+.0f} to {100*hi:+.0f})"
        def tally(task,key):
            return sum(r.get(key,False) for r in group.values() if not task or r["task"] == task)
        lines.append(f"| {name} | {sum(checks.values())} | {difference} | {tally('instruction','joint')} "
                     f"| {tally('hellaswag','correct')} | {tally('gsm8k','correct')} | {tally(None,'truncated')} |")
    lines += ["", "A truncated answer fails strict and exact scoring. A zero-width paired interval means that no "
              "observed pair changed the rate under resampling. The data cannot establish equivalence.", "",
              "[Sampled results](../sampled/REPORT.md) · [Methodology](../../METHODOLOGY.md) · [Full report](REPORT.md)"]
    path = out / "PROGRESS.md"
    tmp = path.with_suffix(".partial")
    tmp.write_text("\n".join(lines)+"\n",encoding="utf8")
    tmp.replace(path)
    print(lines[2],flush=True)
    return len(complete) == n


def watch(minutes):
    end = monotonic()+60*minutes
    timing = RESULTS / "full/timing"
    previous = None
    while True:
        current = frozenset(p.name for p in timing.glob("*.json"))
        if current != previous:
            if summarize_checkpoint():
                return
            previous = current
        remaining = end-monotonic()
        if remaining <= 0:
            summarize_checkpoint()
            return
        sleep(min(10,remaining))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--watch-minutes",type=float,default=0)
    args = parser.parse_args()
    if args.watch_minutes>0:
        watch(args.watch_minutes)
    else:
        summarize_checkpoint()
