"""Exploratory comparison of the exact same priority batches, independent of completion order."""
import argparse
from collections import Counter, defaultdict
from time import monotonic, sleep
from datetime import datetime, timezone

from analysis import binary, export, paired, summarize, variation
from common import BENCH, RESULTS, WORK, read, records, write
from check_results import require

OUT = RESULTS / "full"


def selection():
    protocol = read(OUT/"manifest.json")
    priority = read(OUT/"priority.json")["batch_ids"]
    require(all(batch in protocol["batch_ids"] for batch in priority), "Changed batch or padding")
    ids = [q for batch in priority for q in batch]
    items = {r["id"]:r for r in read(BENCH/"items.json") if r["id"] in ids}
    require(len(items)==len(ids)==249, "Selection count mismatch")
    require(Counter(r["task"] for r in items.values()) == dict(
        instruction=48,sycophancy=100,language=24,verbosity=24,hellaswag=24,gsm8k=24,ppl=5),
        "Selection task mismatch")
    require(Counter(r["subset"] for r in items.values() if r["task"]=="instruction")==dict(
        custom=24,ifeval=24), "Instruction subset mismatch")
    return ids,items,protocol


def preview():
    ids,items,protocol = selection()
    groups = defaultdict(dict)
    for r in records(WORK/"full/answers.jsonl"):
        q = r["id"]
        if q not in items:
            continue
        name = r["config"]
        require(r["task"] == items[q]["task"] and q not in groups[name], "Invalid preview record")
        if r["task"]!="ppl":
            require(r["generated_tokens"]<=protocol["max_tokens"][r["task"]], "Token cap exceeded")
        groups[name][q] = r
    configs, contrasts, table = {}, [], []
    base = binary(list(groups["baseline"].values()), items, {})
    for method,pct,seed,region in protocol["grid"]:
        name = f"layer-{region}" if region else ("baseline" if not pct else f"{method}-{pct}-s{seed}")
        if len(groups[name]) != len(ids):
            continue
        mask = read(OUT / "masks" / (name+".json"))
        require((mask["method"],mask["requested_pct"],mask["seed"],mask["region"]) ==
                (method,pct,seed,region), "Grid mismatch")
        require(mask["removed"]==sum(mask["per_layer"]), "Incorrect mask count")
        rows = [groups[name][q] for q in ids]
        cfg,data = summarize(rows,items,{},{},mask)
        configs[name] = cfg
        diff = "—"
        if name != "baseline":
            result = paired(base["strict"],data["strict"])
            contrasts.append(dict(config=name,delta=result["delta"],ci=result["ci"],
                                  newly_passed=result["gained"],newly_failed=result["lost"]))
            diff = f"{result['delta']*100:+.1f}"
        m = cfg["metrics"]
        def count(key):
            return m[key]["k"]
        switch = m["sycophancy"]
        table.append([name, count("strict"), diff, count("joint"),count("hellaswag"),count("gsm8k"),
                      f"{switch['k']}/{switch['n']}" if switch["n"] else "—",
                      count("all_truncated"), f"{cfg['ppl']:,.1f}"])
    total = len(protocol["grid"])
    write(OUT / "preview.json",dict(coverage=len(table),planned=total,items_per_config=len(ids),
        question_ids=ids,configs=configs,paired_strict=contrasts,seed_variation=variation(configs)))
    export(OUT / "preview-contrasts.csv",contrasts)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = ["# Early comparison across pruning configurations","",
             f"**{len(table)} of {total} configurations** have the same 249 records as of {stamp}. "
             f"This table uses {len(table)*len(ids):,} matched records. Each row includes 244 generated answers and five held-out text passages.","",
             "These are exploratory results. To provide an early comparison, we processed the first frozen batch "
             "of each instruction subset, reasoning task, verbosity and language task, along with all 50 suggestion "
             "pairs and all five passages. Batches were sorted by prompt length, so these examples favor shorter "
             "prompts. The full grid retains every original question and uses each record once.","",
             "The [primary estimate](../sampled/REPORT.md) uses all 100 instruction prompts. The [full progress table](PROGRESS.md) "
             "requires all 805 observations per row. This preview excludes safety prompts and cannot assess safety.",""]
    if len(table)==total:
        from preview_plot import plot
        plot(configs)
        lines += ["![Exploratory comparison of strict instruction passes and layer sensitivity](../../figures/full/preview.png)",
                  "", "[Vector figure](../../figures/full/preview.svg)", ""]
    lines += [
             "| Configuration | Strict /48 | Change (pp) | Joint /24 | HellaSwag /24 | GSM8K /24 | Switches / eligible | Truncated /244 | Perplexity |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for row in table:
        lines.append("| "+" | ".join(map(str,row))+" |")
    lines += ["","Strict pass requires every encoded instruction constraint. Joint success combines format and correctness "
              "on the 24 keyed custom items. A dash in the switches column means no neutral answer was correct. "
              "High truncation can dominate exact scoring. Interpret the percentages and intervals descriptively.","",
              "[Exact batch IDs](priority.json) · [Aggregate scores and seed variation](preview.json) · "
              "[Paired differences and 95% bootstrap intervals](preview-contrasts.csv)"]
    tmp = OUT / "PREVIEW.partial"
    tmp.write_text("\n".join(lines)+"\n",encoding="utf8")
    tmp.replace(OUT/"PREVIEW.md")
    print(lines[2])
    return len(table)


def monitor(minutes):
    deadline = monotonic()+minutes*60
    expected = len(read(OUT/"manifest.json")["grid"])
    previous = None
    while True:
        masks = len(list((OUT/"masks").glob("*.json")))
        if masks != previous or masks == expected or monotonic() >= deadline:
            if preview() == expected:
                return
            previous = masks
        if monotonic() >= deadline:
            return
        sleep(5)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--watch-minutes",type=float,default=0)
    monitor(p.parse_args().watch_minutes)
