"""Plot matched preview or full grid scores, including every random seed."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

from common import ROOT

RATIOS = (1, 5, 10, 20, 30, 50)
SERIES = [("magnitude",42),("activation",42),("random",42),("random",43),("random",44)]


def plot(configs, output=None, *, full=False):
    directory = output or ROOT/"figures/full"
    directory.mkdir(exist_ok=True,parents=True)
    def count(name,key):
        return configs[name]["metrics"][key]["k"]

    with plt.rc_context({"font.family":"DejaVu Sans","font.size":10,"svg.hashsalt":"qwen3-preview"}):
        fig,(ax,side) = plt.subplots(1,2,figsize=(12,5.1),gridspec_kw={"width_ratios":[1.55,1]})
        fig.subplots_adjust(left=.132,right=.97,bottom=.24,top=.69,wspace=.32)
        ink, muted = "#142438","#435f77"
        fig.text(.035,.915,"Strict instruction following across the pruning grid",fontsize=19,
                 color=ink,weight="bold")
        n = configs["baseline"]["metrics"]["strict"]["n"]
        baseline = count("baseline","strict")
        scope = "Full evaluation" if full else "Exploratory subset"
        fig.text(.035,.842,f"{scope} of {n} prompts   •   Higher is better   •   Baseline passed {baseline} of {n}",
                 color=muted,fontsize=11)
        cmap = LinearSegmentedColormap.from_list("teal",["#f2f6f8","#94d4c8","#197e81","#0c344b"])
        matrix = np.array([[count(f"{method}-{ratio}-s{seed}","strict") for ratio in RATIOS]
                           for method,seed in SERIES])
        ax.imshow(matrix,aspect="auto",cmap=cmap,vmin=0,vmax=n)
        for (i,j),v in np.ndenumerate(matrix):
            ax.text(j,i,str(v),color="white" if v>=.6*n else ink,ha="center",va="center",weight="bold",size=12)
        ax.set_xticks(range(6),[str(r)+"%" for r in RATIOS])
        ax.set_yticks(range(5),["Magnitude","Activation","Random · 42","Random · 43","Random · 44"])
        ax.set_xticks(np.arange(.5,5,1),minor=True)
        ax.set_yticks(np.arange(.5,4,1),minor=True)
        ax.grid(which="minor",color="white",linewidth=2)
        ax.set_title("Passes by pruning ratio",color=ink,loc="left",pad=12,weight="bold")
        names = ["Baseline","Early  0–8","Middle  9–18","Late  19–27"]
        vals = [baseline]+[count("layer-"+k,"strict") for k in ["early","middle","late"]]
        side.barh(range(4),vals,color=[muted]+["#197e81"]*3,height=.55)
        side.set_yticks(range(4),names)
        side.invert_yaxis()
        side.set_xlim(0,n+4)
        side.set_xticks(np.linspace(0,n,5,dtype=int))
        side.set_axisbelow(True)
        side.grid(axis="x",color="#e3eaf0",linewidth=.8)
        for i,v in enumerate(vals):
            side.text(v+.7,i,str(v),va="center",color=ink,weight="bold",size=11)
        side.set_title("Passes by layer group",loc="left",color=ink,pad=12,weight="bold")
        for a in [ax,side]:
            a.tick_params(which="both",length=0,pad=7,colors=ink)
            for spine in a.spines.values():
                spine.set_visible(False)
        fig.text(.035,.098,"All 34 configurations use identical batches. Layer runs each remove 9,216 channels within one region.",
                 color=muted,fontsize=10)
        note = ("Each cell counts passes across 50 IFEval prompts and 50 custom tasks. Random rows show independent pruning seeds."
                if full else "The preview favors shorter prompts. The primary comparison uses the full set of 100 instruction prompts.")
        fig.text(.035,.045,note,
                 color=muted,fontsize=10)
        filename = "grid" if full else "preview"
        for ext in ("png","svg"):
            fig.savefig(directory/(filename+"."+ext),dpi=150,metadata={"Date":None} if ext=="svg" else None)
        plt.close(fig)
