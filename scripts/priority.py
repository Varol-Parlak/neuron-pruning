"""Schedule intact frozen batches across the grid first. Resume all remaining IDs normally."""
from time import perf_counter

import torch

import study
from cache_blocks import BlockDecoder
from common import BENCH, RESULTS, WORK, append, fingerprint, freeze, read, records, suite, write
from engine import encode, load
from pruning import grid, intervention, masked, rank

OUT = RESULTS / "full"
PATH = WORK / "full/answers.jsonl"


def selected(items):
    # First complete batch for each task/subset. Keep all sycophancy pairs together.
    seen = set()
    for b in study.batches(items):
        x = b[0]
        key = x["task"], x.get("subset")
        if x["task"] in {"sycophancy","ppl"} or (x["task"] in {"instruction","hellaswag","gsm8k","language","verbosity"} and key not in seen):
            yield b
        seen.add(key)


def run():
    items = suite("full")
    specs = list(grid("full"))
    manifest = read(OUT / "manifest.json")
    meta = study.protocol(items,specs)
    meta.update(batch_size=study.BATCH,context=study.CAPACITY,padding="left",max_tokens=study.CAPS,
                batch_ids=[[x["id"] for x in b] for b in study.batches(items)])
    for module in ("study","decoder","main_score","review","analysis"):
        meta["code"][module] = fingerprint(study.Path(study.__file__).with_name(module+".py").read_text(encoding="utf8"))
    if meta != manifest:
        raise ValueError("Study manifest mismatch")
    cal = read(BENCH/"calibration.json")
    if fingerprint(cal) != manifest["calibration"]:
        raise ValueError("Calibration mismatch")
    log = read(OUT / "acceleration.json")[-1]
    if not log["enabled"] or log["implementation"] != "BlockDecoder" or log["code_sha256"] != fingerprint(study.Path(__file__).with_name("cache_blocks.py").read_text(encoding="utf8")):
        raise ValueError("Missing validated cache implementation")
    batches = list(selected(items))
    freeze(OUT/"priority.json",dict(batch_ids=[[x["id"] for x in b] for b in batches],
           description="Exploratory matched preview. All IDs also count toward full results."))
    model,tok = load()
    tok.padding_side="left"
    study.Decoder = BlockDecoder
    if study.batch_controls(model,tok) != read(OUT/"controls.json")["batched"]:
        raise RuntimeError("Control mismatch")
    rows = records(PATH,repair=True)
    done = {(r["config"],r["id"]) for r in rows}
    if len(done)!=len(rows):
        raise ValueError("Duplicate prior records")
    orders = {}
    for spec in specs:
        method,_,seed,_ = spec
        if method=="baseline":
            continue
        key=method,seed
        if key not in orders:
            orders[key]=rank(model,method,seed,(encode(tok,t,False) for t in cal))
        mask,removed=intervention(spec,orders[key])
        name=mask["name"]
        freeze(OUT/"masks"/(name+".json"),mask)
        missing=[b for b in batches if any((name,x["id"]) not in done for x in b)]
        if not missing:
            continue
        begin=perf_counter()
        torch.cuda.reset_peak_memory_stats()
        with masked(model,removed):
            decoder=BlockDecoder(model)
            for b in missing:
                start=perf_counter()
                outputs=study.evaluate(decoder,tok,b)
                elapsed=(perf_counter()-start)/len(b)
                for x,result in zip(b,outputs,strict=True):
                    k=name,x["id"]
                    if k not in done:
                        append(PATH,dict(config=name,id=x["id"],task=x["task"],seconds=elapsed,
                                         peak_bytes=torch.cuda.max_memory_allocated(),**result))
                        done.add(k)
            del decoder
        print(name,"matched batches complete",round(perf_counter()-begin,2),"seconds",flush=True)


if __name__=="__main__":
    run()
