"""Shared paths, content fingerprints and crash-safe records."""
import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(os.environ.get("SCALE_MODELS", r"D:\scale_vs_precision\models"))
MODEL = DATA / "Qwen3-1.7B"
BENCH = ROOT / "benchmarks"
WORK = ROOT / ".work"
RESULTS = ROOT / "results"
SENSITIVE = {"safe", "unsafe"}
MODES = ("pilot", "sampled", "full")


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".partial")
    tmp.write_text(json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf8")
    tmp.replace(path)


def freeze(path, obj):
    if path.exists() and fingerprint(read(path)) != fingerprint(obj):
        raise ValueError(f"Frozen inputs differ at {path}. Use a separate experiment directory.")
    write(path, obj)


def records(path, repair=False):
    if not path.exists():
        return []
    rows = []
    with path.open("r+b" if repair else "rb") as f:
        while line := f.readline():
            if not line.endswith(b"\n"):
                if repair:
                    f.seek(-len(line), 1)
                    f.truncate()
                break
            rows.append(json.loads(line))
    return rows


def append(path, row):
    with path.open("ab") as f:
        f.write(json.dumps(row, allow_nan=False).encode() + b"\n")
        f.flush()
        os.fsync(f.fileno())


def suite(mode):
    split = "pilot" if mode == "pilot" else "main"
    items = read(WORK / f"{split}.json")
    if fingerprint(items) != read(BENCH / "manifest.json")[split]["sha256"]:
        raise ValueError("Benchmark drift. Repeat preparation with the original files.")
    return items
