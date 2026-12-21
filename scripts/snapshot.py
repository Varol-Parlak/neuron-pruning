"""Publish and audit only completed configurations while the GPU appends new records."""
from collections import defaultdict
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import analysis
from check_results import audit
from common import BENCH, RESULTS, WORK, read, records, write
from report import report


def snapshot():
    ids = set(read(BENCH/"manifest.json")["main"]["ids"])
    out = RESULTS/"full"
    groups = defaultdict(list)
    for row in records(WORK/"full/answers.jsonl"):
        groups[row["config"]].append(row)
    with TemporaryDirectory(dir=WORK) as tmp:
        stage = Path(tmp)/"full"
        stage.mkdir()
        with (stage/"answers.jsonl").open("w",encoding="utf8") as f:
            for name,rows in groups.items():
                seen = {r["id"] for r in rows}
                if len(seen)!=len(rows) or not seen<=ids:
                    raise ValueError("Invalid checkpoint IDs")
                if seen==ids and (out/"timing"/(name+".json")).exists():
                    for r in rows:
                        f.write(json.dumps(r)+"\n")
        # Keep the source and all temporary generations inside ignored local storage.
        labels = WORK/"full/labels.json"
        if labels.exists():
            write(stage/"labels.json", read(labels))
        original = analysis.WORK
        try:
            analysis.WORK = stage.parent
            analysis.analyze("full")
        finally:
            analysis.WORK = original
    data = read(out/"analysis.json")
    data["snapshot"] = len(data["configs"]) < data["expected_configs"]
    write(out/"analysis.json",data)
    audit("full",snapshot=True)
    report("full")


if __name__=="__main__":
    snapshot()
