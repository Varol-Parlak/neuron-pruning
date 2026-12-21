"""Rebuild the README animations from measured rates and the verified ranking."""
import argparse
from functools import lru_cache
from types import SimpleNamespace

from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont

from common import BENCH, MODEL, RESULTS, ROOT, WORK, read, records, write, fingerprint

DEST = ROOT / "figures" / "overview"
BG, PANEL, LINE = "#0c1725", "#142438", "#26394f"
WHITE, MUTED, AQUA, AMBER = "#f3f8fc", "#a7bfd4", "#50e2c1", "#ffab68"
BLUE = "#709fcf"
STEPS = [0, 1, 5, 10, 20, 30, 50]
SIZE = (1120, 590)


@lru_cache(None)
def font(size, bold=False):
    prop = font_manager.FontProperties(family="DejaVu Sans", weight="bold" if bold else "normal")
    return ImageFont.truetype(font_manager.findfont(prop), size)


def text(draw, x, y, value, size=18, color=WHITE, bold=False, anchor="la"):
    draw.text((x,y),value,font=font(size,bold),fill=color,anchor=anchor)


def base(kicker, title):
    img = Image.new("RGB", SIZE, BG)
    d = ImageDraw.Draw(img)
    text(d,42,26,"QWEN3  /  1.7B     +     "+kicker,16,AQUA,True)
    text(d,42,59,title,34,WHITE,True)
    return img, d


def save(frames, durations, name, cover):
    DEST.mkdir(exist_ok=True, parents=True)
    frames[cover].save(DEST / f"{name}.png")
    frames[0].save(DEST / f"{name}.gif", save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, optimize=True)


def ranking():
    """Load three projections at a time so regenerating the figure fits on a laptop."""
    import torch
    from safetensors import safe_open
    from pruning import rank
    mapping = read(MODEL / "model.safetensors.index.json")["weight_map"]
    order = []
    for i in range(28):
        mlp = SimpleNamespace()
        for name in ("gate_proj", "up_proj", "down_proj"):
            key = f"model.layers.{i}.mlp.{name}.weight"
            with safe_open(MODEL / mapping[key], framework="pt", device="cpu") as f:
                setattr(mlp,name,SimpleNamespace(weight=f.get_tensor(key).to("cuda")))
        block = SimpleNamespace(mlp=mlp)
        model = SimpleNamespace(model=SimpleNamespace(layers=[block]))
        order.append(rank(model, "magnitude")[0].tolist())
    return order


def masks():
    path = WORK / "magnitude-ranking.json"
    order = read(path) if path.exists() else ranking()
    for mode in ("pilot","sampled","full"):
        for file in (RESULTS / mode / "masks").glob("magnitude-*.json"):
            mask = read(file)
            removed = [p[:n] for p,n in zip(order, mask["per_layer"], strict=True)]
            if fingerprint(removed) != mask["mask_sha256"]:
                raise ValueError(f"Mask mismatch for {file}")
    write(path,order)
    # The displayed portion uses actual channel indices, with no subsampling by outcome.
    ranks = [[row.index(j) for j in range(128)] for row in order]
    frames, durations = [], []
    for step, ratio in enumerate(STEPS):
        n = (ratio*6144 + 50)//100
        img,d = base("MAGNITUDE PRUNING", "Which MLP channels are removed?")
        text(d,44,121,"Block",15,MUTED)
        text(d,113,121,"First 128 channels in each block",16,MUTED)
        for i,row in enumerate(ranks):
            y = 155+i*12
            if i in (0,4,8,12,16,20,24,27):
                text(d,82,y+4,str(i),15,MUTED,False,"rm")
            for j,value in enumerate(row):
                x = 112+j*5
                d.rectangle((x,y,x+3,y+8), fill=AMBER if value<n else "#35526e")
        d.rounded_rectangle((784,122,1076,492),radius=18,fill=PANEL)
        text(d,809,149,"Requested pruning",17,MUTED)
        text(d,806,177,f"{ratio}%",53,AMBER,True)
        text(d,810,265,"Removed per block",17,MUTED)
        text(d,809,296,f"{n:,} / 6,144",24,WHITE,True)
        text(d,810,362,"Removed across 28 blocks",16,MUTED)
        text(d,809,393,f"{n*28:,}",38,WHITE,True)
        text(d,810,452,"of 172,032 channels",16,MUTED)
        for i,pct in enumerate(STEPS):
            x = 110+91*i
            active = step == i
            d.rounded_rectangle((x,518,x+78,560),8,fill=AMBER if active else PANEL)
            text(d,x+39,539,f"{pct}%",17,BG if active else MUTED,True,"mm")
        for x,c,label in [(789,"#35526e","Kept"),(915,AMBER,"Removed")]:
            d.rectangle((x,532,x+14,546),fill=c)
            text(d,x+24,539,label,17,WHITE,False,"lm")
        frames.append(img)
        durations.append(1700 if ratio in (0,10,50) else 1100)
    save(frames,durations,"masks",3)


def outcomes():
    cfg = read(RESULTS / "sampled/analysis.json")["configs"]
    names = ["baseline", "magnitude-10-s42", "activation-10-s42", "random-10-s42"]
    labels = ["Baseline", "Magnitude", "Activation", "Random"]
    measures = [("strict","Strict instruction following"), ("custom_strict","Custom format compliance"),
                ("joint","Correct answer and valid format"), ("hellaswag","HellaSwag accuracy"),
                ("gsm8k","GSM8K accuracy")]
    frames = []
    for index,(metric,title) in enumerate(measures):
        values = [cfg[n]["metrics"][metric] for n in names]
        if not all(cfg[n]["complete"] for n in names) or len({m["n"] for m in values}) != 1:
            raise ValueError("Only plot complete matched comparisons")
        img,d = base("10% PRUNING     /     SEED 42",title)
        text(d,1075,32,f"{index+1:02}  /  05",17,MUTED,True,"ra")
        for i in range(5):
            x = 212+162*i
            text(d,x,130,f"{i*25}%",16,MUTED,False,"ma")
            d.line((x,161,x,462),fill=LINE)
        for i,(label,m) in enumerate(zip(labels,values,strict=True)):
            y = 196+76*i
            color = AQUA if not i else BLUE
            text(d,44,y,label,21,WHITE,True,"lm")
            d.rounded_rectangle((212,y-14,860,y+14),6,fill=LINE)
            w = round(648*m["rate"])
            if w:
                d.rounded_rectangle((212,y-14,212+w,y+14),min(6,w//2),fill=color)
            text(d,956,y,f"{m['rate']:.0%}",24,color,True,"rm")
            text(d,1076,y,f"{m['k']}/{m['n']}",18,MUTED,False,"rm")
        for i in range(len(measures)):
            x = 44+i*207
            d.rounded_rectangle((x,491,x+196,496),2,fill=AQUA if i==index else LINE)
        text(d,44,521,"Matched prompts  /  Greedy decoding  /  Truncated answers fail exact scoring",18,MUTED)
        frames.append(img)
    save(frames,[2800]*len(frames),"outcomes",0)


def example():
    q = next(x for x in read(BENCH / "items.json") if x["id"] == "custom-6")
    rows = []
    for name in ("baseline", "magnitude-5-s42"):
        data = records(RESULTS / "pilot/predictions" / f"{name}.jsonl")
        rows.append(next(x for x in data if x["id"] == q["id"]))
    frames, delays = [], []
    length = max(len(r["answer"]) for r in rows)
    for step in range(length+3):
        img,d = base("PILOT     /     CUSTOM-6", "The right format can hide a wrong answer")
        import textwrap
        for i, line in enumerate(textwrap.wrap(q["prompt"], 74)):
            text(d,43,125+i*32,line,23,MUTED)
        for i,r in enumerate(rows):
            x = 42+i*529
            d.rounded_rectangle((x,222,x+506,475),16,fill=PANEL)
            text(d,x+26,247,["Baseline","5% magnitude pruning"][i],21,WHITE,True)
            text(d,x+26,304,r["answer"][:step]+("│" if step < length else ""),36,WHITE,True)
            for j,(name,key) in enumerate([("Format","strict"),("Answer","joint")]):
                visible = step > length+j
                color = (AQUA if r[key] else AMBER) if visible else MUTED
                text(d,x+26+j*232,396,name,17,MUTED)
                text(d,x+26+j*232,425,("Pass" if r[key] else "Fail") if visible else "—",22,color,True)
        text(d,43,512,"Answer key    "+", ".join(map(str,q["gold"])),21,AQUA,True)
        text(d,1076,517,"Recorded outputs  /  Illustrative playback",16,MUTED,False,"ra")
        frames.append(img)
        delays.append(3500 if step == length+2 else 800 if step in (0,length,length+1) else 140)
    save(frames,delays,"example",-1)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("chart",choices=["masks","outcomes","example","all"],nargs="?",default="all")
    chart = p.parse_args().chart
    if chart in ("example","all"):
        example()
    if chart in ("masks","all"):
        masks()
    if chart in ("outcomes","all"):
        outcomes()
