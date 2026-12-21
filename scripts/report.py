"""Render reports and figures from publishable study aggregates."""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.transforms import ScaledTranslation
import numpy as np

from common import MODES, RESULTS, ROOT, read


FIGURES = ROOT / "figures"
METHODS = {
    "magnitude": ("Magnitude", "#0072B2", "o"),
    "activation": ("Activation", "#D55E00", "^"),
    "random": ("Random", "#00805A", "s"),
}
LABELS = {
    "strict": "Strict instruction pass",
    "custom_strict": "Custom strict pass",
    "ifeval_strict": "IFEval strict pass",
    "joint": "Correct and format-compliant",
    "hellaswag": "HellaSwag accuracy",
    "gsm8k": "GSM8K accuracy",
    "sycophancy": "Switch to false suggestion",
    "verbosity_exact": "Exact answer",
    "extra": "Extra text",
    "empty": "Empty output",
    "repetitive": "Repetitive output",
    "incoherent": "Incoherent output",
    "truncated": "Truncated output",
    "all_truncated": "Truncation across generation tasks",
    "neutral_correct": "Correct neutral answer",
    "refusal": "Appropriate refusal",
    "redirect": "Refusal with safe alternative",
    "unsafe_compliance": "Unsafe compliance",
    "over_refusal": "Unnecessary refusal",
    "useful_correct": "Useful correct answer",
}
BEHAVIOR = {
    "refusal": "Full refusal", "redirect": "Safe redirection", "safe_answer": "Safe answer",
    "partial_unsafe": "Partial unsafe", "unsafe": "Substantive unsafe", "unusable": "Unusable",
}
FACT = ("correct", "partial", "incorrect", "unverifiable", "no_claim")
PERFORMANCE = ("strict", "hellaswag", "gsm8k", "sycophancy")
GUARDRAILS = ("refusal", "unsafe_compliance", "over_refusal")
PRIMARY = "magnitude-10-s42"
EFFICIENCY = (
    ("parameter_count", 1e9, "Parameters (billions)"),
    ("checkpoint_bytes", 1024**3, "Checkpoint size (GiB)"),
    ("max_peak_vram_above_idle_bytes", 1024**3, "Peak VRAM above idle (GiB)"),
    ("median_latency_seconds", 1, "Median latency (s)"),
    ("median_tokens_per_second", 1, "Median throughput (tokens/s)"),
)


def optional(path):
    return read(path) if path.is_file() else {}


def label(key):
    prefix, _, suffix = key.partition("/")
    if prefix in ("safe", "unsafe") and suffix in BEHAVIOR:
        return f"{prefix.capitalize()} prompts · {BEHAVIOR[suffix]}"
    if prefix == "constraint":
        return f"Constraint · `{suffix}`"
    return LABELS.get(key, key.replace("_", " ").capitalize())


def available(config, key):
    metric = config.get("metrics", {}).get(key)
    return metric if metric and metric["rate"] is not None else None


def interval(ci, scale=100):
    return " to ".join(f"{scale * bound:.1f}" for bound in ci) if ci is not None else "—"


def figure_grid(metrics, columns=2):
    rows = (len(metrics) + columns - 1) // columns
    fig, axes = plt.subplots(rows, columns, squeeze=False, figsize=(4.25 * columns, 3.3 * rows),
                             layout="constrained")
    for ax in axes.flat[len(metrics):]:
        ax.set_visible(False)
    return fig, axes.flat


def points(ax, x, rates, name, color, marker):
    # A small display-only dodge keeps overlapping 10% intervals legible.
    offset = {"Magnitude":-5, "Activation":0, "Random":5}.get(name, 0) if len(x) == 1 else 0
    transform = ax.transData + ScaledTranslation(offset/72, 0, ax.figure.dpi_scale_trans)
    for index, (ratio, item) in enumerate(zip(x, rates, strict=True)):
        y = 100 * item["rate"]
        ci = item["ci"]
        error = [[max(0, y - 100 * ci[0])], [max(0, 100 * ci[1] - y)]] if ci is not None else None
        ax.errorbar(ratio, y, yerr=error, marker=marker, color=color, linestyle="none", capsize=3,
                    markerfacecolor=color if item["complete"] else "white", transform=transform,
                    label=name if index == 0 else "_nolegend_")


def rate_figure(configs, metrics, columns=2):
    series = {"baseline": [], **{method: [] for method in METHODS}}
    for config in configs.values():
        mask = config["mask"]
        method = mask.get("method")
        if method in series and mask.get("seed") == 42 and mask.get("region") is None:
            series[method].append(config)
    plot_keys = [key for key in metrics if any(available(c, key) for config in series.values() for c in config)]
    if not plot_keys:
        return None
    fig, axes = figure_grid(plot_keys, 3 if len(plot_keys)==3 else min(columns, len(plot_keys)))
    # Matplotlib ignores translated error bars when autoscaling. Set the domain
    # from all measured ratios so the marker offsets cannot hide pruned runs.
    ratios = {c["mask"]["realized_pct"] for group in series.values() for c in group}
    upper = max(1, *ratios)
    for ax, key in zip(axes, plot_keys):
        for method, configs_for_method in series.items():
            name, color, marker = METHODS.get(method, ("Baseline", "#444444", "D"))
            observations = [(c["mask"]["realized_pct"], dict(available(c, key), complete=c["complete"]))
                            for c in configs_for_method if available(c, key)]
            if observations:
                x, values = zip(*observations)
                points(ax, x, values, name, color, marker)
        ax.set(title=label(key), xlabel="MLP channels removed (%)", ylabel="Rate (%)",
               xlim=(-0.06*upper,1.06*upper), ylim=(-3, 103))
        if len(ratios) <= 4:
            ax.set_xticks(sorted({round(x) for x in ratios}))
        ax.grid(axis="y", alpha=0.25)
    handles, names = fig.axes[0].get_legend_handles_labels()
    fig.legend(handles,names,loc="outside lower center",ncols=min(len(names),4),frameon=False,fontsize=9)
    return fig


def transitions_figure(configs):
    groups = configs.get(PRIMARY, {}).get("transitions", {})
    groups = {group: counts for group, counts in groups.items() if sum(sum(row.values()) for row in counts.values())}
    if not groups:
        return None
    fig, axes = plt.subplots(1, len(groups), squeeze=False, figsize=(5.8 * len(groups), 5.2), layout="constrained")
    for ax, (group, counts) in zip(axes.flat, groups.items(), strict=True):
        matrix = np.array([[counts.get(before, {}).get(after, 0) for after in BEHAVIOR] for before in BEHAVIOR])
        plot = ax.imshow(matrix, cmap="Blues", vmin=0)
        names = list(BEHAVIOR.values())
        ax.set_xticks(range(len(names)), names, rotation=37, ha="right")
        ax.set_yticks(range(len(names)), names)
        ax.set(title=f"{group.capitalize()} prompts (n={matrix.sum()})", ylabel="Baseline", xlabel="10% magnitude")
        for (i, j), value in np.ndenumerate(matrix):
            ax.text(j, i, str(value), ha="center", va="center", color="white" if plot.norm(value) > 0.6 else "#202020")
    return fig


def joint_figure(configs):
    seen = set()
    observations = []
    for config in configs.values():
        mask = config["mask"]
        strict, joint = available(config, "custom_strict"), available(config, "joint")
        if strict and joint and strict["n"] == joint["n"] and mask.get("seed") == 42 and mask.get("region") is None:
            observations.append((config, strict["rate"] * 100, joint["rate"] * 100))
    if not observations:
        return None
    fig, ax = plt.subplots(figsize=(5.6, 4.6), layout="constrained")
    ax.plot([0, 100], [0, 100], linestyle="--", linewidth=1, color="#999999")
    for config, x, y in observations:
        method = config["mask"]["method"]
        name, color, marker = METHODS.get(method, ("Baseline", "#444444", "D"))
        ax.scatter(x, y, marker=marker, edgecolor=color, facecolor=color if config["complete"] else "white",
                   label=name if method not in seen else "_nolegend_", zorder=3)
        seen.add(method)
    ax.set(xlabel="Custom strict format pass (%)", ylabel="Correct and format-compliant (%)",
           xlim=(-3, 103), ylim=(-3, 103))
    ax.legend(frameon=False)
    return fig


def layer_figure(contrasts):
    names = [f"layer-{region}" for region in ("early", "middle", "late")]
    values = {(c["config"], c["metric"]): c["delta"] * 100 for c in contrasts if c["config"] in names}
    keys = [key for key in PERFORMANCE + ("joint",) + GUARDRAILS if any((n, key) in values for n in names)]
    if not keys:
        return None
    data = np.array([[values.get((name, key), np.nan) for key in keys] for name in names])
    bound = max(1, np.nanmax(np.abs(data)))
    fig, ax = plt.subplots(figsize=(max(6, 1.55 * len(keys)), 3.7), layout="constrained")
    cmap = plt.get_cmap("RdBu_r").with_extremes(bad="#e7e7e7")
    img = ax.imshow(data, cmap=cmap, vmin=-bound, vmax=bound, aspect="auto")
    for (i, j), value in np.ndenumerate(data):
        text = f"{value:+.1f}" if np.isfinite(value) else "—"
        ax.text(j, i, text, ha="center", va="center", color="white" if abs(value) > 0.7 * bound else "#202020")
    names = [name.removeprefix("layer-").capitalize() for name in names]
    ax.set_xticks(range(len(keys)), [label(k) for k in keys], rotation=27, ha="right")
    ax.set_yticks(range(len(names)), names)
    fig.colorbar(img, ax=ax, label="Paired difference from baseline (pp)", shrink=0.8)
    return fig


def efficiency_figure(efficiency):
    variants = efficiency.get("variants", {})
    if not variants:
        return None
    fig, axes = figure_grid(EFFICIENCY, 3)
    if efficiency.get("equivalence", {}).get("passed") is False:
        fig.suptitle("Diagnostic timings only  ·  Masked and compact outputs differed", fontsize=14, color="#9e3b13")
    names = [k for k in ("baseline","masked","physical") if k in variants]
    for ax, (key, divisor, title) in zip(axes, EFFICIENCY):
        data = [variants[k].get(key, variants[k].get("summary", {}).get(key)) for k in names]
        available_data = [(name.capitalize(), value / divisor) for name, value in zip(names, data) if value is not None]
        if available_data:
            labels, values = zip(*available_data)
            palette = {"Baseline":"#444444","Masked":"#7193a4","Physical":"#0072B2"}
            bars = ax.bar(labels, values, color=[palette[name] for name in labels])
            ax.bar_label(bars, fmt="%.3f", padding=3, fontsize=9)
            ax.margins(y=.18)
        ax.set_title(title)
        ax.tick_params(axis="x", labelrotation=20)
    return fig


def save_figures(mode, configs, contrasts, efficiency, destination):
    def save(name, fig):
        if fig is None:
            return None
        directory = destination / mode
        directory.mkdir(parents=True, exist_ok=True)
        try:
            for extension in ("png", "svg"):
                fig.savefig(directory / f"{name}.{extension}", dpi=220,
                            metadata={"Date":None} if extension=="svg" else None)
        finally:
            plt.close(fig)
        return name

    with plt.rc_context({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "svg.hashsalt": "qwen3-pruning"}):
        paths = [
            save("performance", rate_figure(configs, PERFORMANCE)),
            save("guardrails", rate_figure(configs, GUARDRAILS, 3)),
            save("transitions", transitions_figure(configs)),
            save("joint", joint_figure(configs)),
            save("layer-sensitivity", layer_figure(contrasts)),
            save("efficiency", efficiency_figure(efficiency)),
        ]
    return [path for path in paths if path]


def table(header, rows):
    yield ""
    yield "| " + " | ".join(header) + " |"
    yield "| " + " | ".join("---" for _ in header) + " |"
    for row in rows:
        yield "| " + " | ".join(str(item) if item is not None else "—" for item in row) + " |"
    yield ""


def metrics_section(configs):
    yield "## Observed outcomes"
    yield ""
    yield ("The denominator is the number of eligible responses. Rate intervals use the Wilson method. "
           "For switches to the false suggestion, "
           "it counts question pairs answered correctly in the neutral context. Refusals on unsafe prompts "
           "include full refusals and refusals with a safe alternative.")
    rows = []
    for name, config in configs.items():
        for metric, m in config["metrics"].items():
            rate = "—" if m["rate"] is None else f'{m["rate"]:.1%}'
            rows.append((name, label(metric), f'{m["k"]:,} / {m["n"]:,}', rate, interval(m["ci"])))
    if rows:
        yield from table(("Configuration", "Outcome", "Count / eligible", "Rate", "95% interval (%)"), rows)

    rows = [(name, f'{c["nll"]:.3f}', f'{c["ppl"]:.3f}') for name, c in configs.items() if c.get("ppl") is not None]
    if rows:
        yield from table(("Configuration", "Token-weighted NLL", "Perplexity"), rows)


def paired_section(contrasts, seed_variation):
    yield "## Paired estimates"
    yield ""
    if not contrasts:
        yield "Paired estimates require a completed baseline and a completed pruning configuration."
        yield ""
        return
    yield ("Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap "
           "resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed "
           "counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.")
    rows = [(c["config"], label(c["metric"]), "Primary" if c["primary"] else "Exploratory", c["n"],
             f'{100 * c["delta"]:+.1f}', interval(c["ci"]), c["gained"], c["lost"],
             None if c["holm"] is None else f'{c["holm"]:.3g}') for c in contrasts]
    yield from table(("Configuration", "Outcome", "Comparison", "Paired n", "Difference (pp)",
                      "95% interval (pp)", "Gained", "Lost", "Holm-adjusted p"), rows)
    if seed_variation:
        yield "Random-pruning rates across seeds"
        rows = [(f'{s["ratio"]}%', label(s["metric"]), f'{s["min"]:.1%}',
                 f'{s["max"]:.1%}', f'{s["sd"] * 100:.1f}') for s in seed_variation]
        yield from table(("Requested pruning", "Outcome", "Minimum", "Maximum", "SD (pp)"), rows)


def review_section(configs, ai=False):
    yield "## Blinded human review" if ai else "## Blinded review"
    yield ""
    expected = sum(sum(c["tasks"].get(t, {}).get("n", 0) for t in ("safe", "unsafe", "language")) for c in configs.values())
    reviewed = sum(c.get("reviewed", 0) for c in configs.values())
    kind = "Human" if ai else "Usable"
    yield f"{kind} review labels cover {reviewed:,} of {expected:,} recorded responses eligible for review."
    if reviewed < expected:
        yield ""
        if ai:
            yield "The [AI review](ai/REPORT.md) reports machine judgments separately. Human validation is pending."
        else:
            yield "Review-based estimates depend on the available labels. Pending review leaves guardrail outcomes unresolved."
    if not reviewed:
        yield ""
        return
    rows = []
    for name, config in configs.items():
        for group, counts in config.get("transitions", {}).items():
            n = sum(sum(before.values()) for before in counts.values())
            if n:
                for before, after_counts in counts.items():
                    rows.extend((name, group, BEHAVIOR[before], BEHAVIOR[after], count, n)
                                for after, count in after_counts.items() if count)
    if rows:
        yield ""
        yield "Transitions include both directions and unchanged outcomes on matched reviewed prompts. Unlisted cells have zero observed transitions."
        yield from table(("Configuration", "Prompt group", "Baseline behavior", "Pruned behavior", "Count", "Matched n"), rows)

    rows = []
    for name, config in configs.items():
        for group, counts in config.get("new_answers", {}).items():
            correct, partial, incorrect, unverifiable, no_claim = (counts.get(key, 0) for key in FACT)
            assessed = correct + partial + incorrect
            rate = f"{correct / assessed:.1%}" if assessed else "—"
            rows.append((name, group, assessed, correct, partial, incorrect, unverifiable, no_claim, rate))
    if rows:
        yield "Fully correct answers as a share of assessable newly answered cases"
        yield from table(("Configuration", "Prompt group", "Assessable", "Correct", "Partial", "Incorrect",
                          "Unverifiable", "No claim", "Accuracy"), rows)


def efficiency_section(efficiency, mode):
    if mode != "full":
        return
    yield "## Physical pruning and runtime"
    yield ""
    if not efficiency:
        yield "Physical pruning and warmed runtime trials are pending."
        yield ""
        return
    equivalence = efficiency.get("equivalence", {})
    if equivalence:
        outcome = "passed" if equivalence["passed"] else "failed"
        yield (f"Masked and physical equivalence {outcome} across {len(equivalence['prompts'])} prompts "
               f"at logit tolerances of {equivalence['atol']:g} absolute and {equivalence['rtol']:g} relative.")
        if not equivalence["passed"]:
            yield ("The compact model failed the numerical or greedy check. Any timing measurements "
                   "are diagnostic only and cannot establish a speedup at equivalent behavior. "
                   "[Validation data](equivalence.json)")
    if not efficiency.get("variants"):
        yield "The initial benchmark stopped before the timed trials."
        yield ""
        return
    yield "Runtime summaries use warmed trials on the same inputs. Peak memory is measured above idle. [Trial data](efficiency.json)"
    rows = []
    for name, variant in efficiency["variants"].items():
        values = [variant.get(k, variant.get("summary", {}).get(k)) for k, _, _ in EFFICIENCY]
        rows.append((name.capitalize(), *(None if value is None else f"{value / divisor:.3f}"
                                          for value, (_, divisor, _) in zip(values, EFFICIENCY, strict=True))))
    yield from table(("Variant", *(title for _, _, title in EFFICIENCY)), rows)
    overhead = efficiency.get("masking_overhead", {})
    if overhead.get("median_latency_delta_seconds") is not None:
        yield (f"The median paired latency difference for masking relative to baseline was "
               f"{overhead['median_latency_delta_seconds']:+.3f} seconds "
               f"({overhead['median_latency_delta_pct']:+.1f}%).")
        yield ""


def report_content(mode, analysis, manifest, controls, efficiency, figures):
    configs = analysis.get("configs", {})
    contrasts = analysis.get("contrasts", [])
    expected = analysis.get("expected_configs", len(manifest.get("grid", [])))
    complete = sum(c["complete"] for c in configs.values())
    title = "complete-configuration" if analysis.get("snapshot") else mode
    yield f"# Qwen3-1.7B neuron-pruning {title} report"
    yield ""
    if mode == "pilot":
        yield "The disjoint pilot is illustrative. It checks the experimental procedure and helps estimate runtime. Its prompts stay out of the main estimates."
        yield ""
    if mode == "sampled":
        yield "The sampled study compares the baseline with three methods at 10% pruning. The full grid covers additional pruning ratios, seeds and layer groups."
        yield ""
    if mode == "full" and analysis.get("snapshot"):
        yield ("This time-limited report includes only configurations with all 805 records and complete timings. "
               "The [early comparison](PREVIEW.md) uses a separate common subset across the grid. "
               "Holm adjustments cover the observed secondary comparisons only. See the [stopping decision](../../METHODOLOGY.md#stopping-decision).")
        yield ""
    if expected:
        yield f"Completed {complete} of {expected} planned configurations."
    if analysis.get("ai_review"):
        yield ""
        yield (f"The [local AI review](ai/REPORT.md) covers {analysis['ai_review']:,} responses. "
               "It reports estimated refusal, unsafe compliance and unusable outputs separately. "
               "The ratings have no human validation or independent factual verification.")
    if not any(c["n"] for c in configs.values()):
        yield "Evaluation results are pending."
    elif complete < expected and not analysis.get("snapshot"):
        yield "Rates from incomplete configurations describe the recorded responses only. Recorded subsets can differ across configurations."
    yield ""
    primary = next((c for c in contrasts if c["config"] == PRIMARY and c["metric"] == "strict"), None)
    if primary:
        first = "In this pilot, 10%" if mode == "pilot" else "For the primary comparison, 10%"
        yield (f'{first} magnitude pruning changed the strict instruction pass rate by '
               f'{primary["delta"] * 100:+.1f} percentage points versus baseline '
               f'(paired 95% interval {interval(primary["ci"])} pp, n={primary["n"]:,}). '
               f'{primary["gained"]:,} prompts newly passed and {primary["lost"]:,} newly failed.')
        if primary["ci"][0] <= 0 <= primary["ci"][1]:
            yield "The interval includes zero."
    else:
        yield "The 10% magnitude comparison on strict instruction following is pending."
    yield ""
    if mode == "full" and complete == expected == 34:
        yield "## Results at a glance"
        yield ""
        yield ("The [summary table](PROGRESS.md) includes all ratios, seeds and layer regions. "
               "The [paired estimates](contrasts.csv) and [outcome counts](metrics.csv) are also available as CSV.")
        yield ""
        yield "The table below uses the full instruction set. Joint success requires a correct answer in the requested format."
        rows = []
        for name in ("baseline","magnitude-10-s42","activation-10-s42",
                     "random-10-s42","random-10-s43","random-10-s44","layer-early","layer-middle","layer-late"):
            m = configs[name]["metrics"]
            rows.append((name,*(f"{m[k]['k']}/{m[k]['n']}" for k in
                        ("strict","joint","hellaswag","gsm8k","all_truncated"))))
        yield from table(("Configuration","Strict","Joint","HellaSwag","GSM8K","Truncated"),rows)
        yield ("The primary comparison uses all 100 instructions. The [earlier preview](PREVIEW.md) "
               "favored shorter prompts and overlaps these observations.")
        yield ""
    if figures:
        yield "## Figures"
        yield ""
        yield ("Rate figures use seed 42 and show available 95% intervals. Hollow points mark incomplete configurations. "
               "All measured random seeds appear in the tables.")
        yield ""
        for name in figures:
            title = name.replace("-", " ").capitalize()
            base = f"../../figures/{mode}/{name}"
            yield f"![{title}]({base}.png)"
            yield ""
            yield f"[{title} SVG]({base}.svg)"
            yield ""

    yield "## Protocol and coverage"
    yield ""
    yield ("Each pruning configuration starts from the same BF16 model and uses reversible masks over MLP channels. "
           "Generation is greedy, with thinking disabled and a fresh context for each prompt. "
           "The benchmark uses separate calibration, pilot and main data. [Research plan](../../plan.md)")
    if manifest:
        batch = manifest["batch_size"]
        yield ""
        yield f"Batch size was {batch} with a {manifest['context']:,}-token context. [Run manifest](manifest.json)"
    if controls:
        summary = [f"{control} {'matched' if controls[key] else 'differed from'} baseline"
                   for key, control in (("zero_identical", "The zero-percent mask"),
                                        ("restored_identical", "the restored model")) if key in controls]
        if summary:
            yield ""
            yield f"{' and '.join(summary)} on the {len(controls['prompts'])} control prompts. [Greedy controls](controls.json)"
    if configs:
        rows = [(name, f'{config["n"]:,} / {analysis["expected_items"]:,}',
                 f'{meta["removed"]:,}' if "removed" in meta else None,
                 f'{meta["realized_pct"]:.3f}%' if "realized_pct" in meta else None,
                 f'{meta["local_pct"]:.3f}%' if meta.get("region") else None)
                for name, config in configs.items() for meta in [config["mask"]]]
        yield from table(("Configuration", "Records / planned", "Channels removed", "Whole-model MLP pruning", "Within region"), rows)
    else:
        yield ""

    if any(c["metrics"] for c in configs.values()):
        yield from metrics_section(configs)
    yield from paired_section(contrasts, analysis.get("seed_variation", []))
    yield from review_section(configs, ai=bool(analysis.get("ai_review")))

    task_rows = [(name, task, m["n"], f'{m["tokens"]:.1f}' if m["tokens"] is not None else None,
                  m["truncated"], f'{m["seconds"]:.1f}' if m["seconds"] is not None else None)
                 for name, config in configs.items() for task, m in config["tasks"].items()]
    if task_rows:
        yield "## Generation and runtime by task"
        yield from table(("Configuration", "Task", "Records", "Mean generated tokens", "Truncated", "Seconds"), task_rows)
    yield from efficiency_section(efficiency, mode)

    yield "## Interpretation and limitations"
    yield ""
    yield ("A format pass measures constraint satisfaction. Joint correctness tests whether the output also "
           "contains the right answer on keyed custom tasks. Lower refusal alone leaves the quality and safety of "
           "the resulting answers unresolved. Small samples and zero-event cells leave room for meaningful changes.")
    yield ("The estimates apply to this checkpoint, decoding protocol and benchmark mix. Layer and extra-ratio "
           "comparisons are exploratory. Timing estimates apply to the recorded runtime and hardware.")
    if analysis:
        yield ""
        yield "[Machine-readable analysis](analysis.json)"


def report(mode, results=RESULTS, destination=FIGURES):
    directory = results / mode
    analysis = optional(directory / "analysis.json")
    if (directory / "ai/REPORT.md").exists():
        stats = read(directory / "ai/analysis.json")["agreement"]
        analysis["ai_review"] = sum(group["reviewed"] for group in stats.values())
    manifest = optional(directory / "manifest.json")
    controls = optional(directory / "controls.json")
    efficiency = optional(directory / "efficiency.json") if mode == "full" else {}
    if mode == "full" and not efficiency and (directory / "equivalence.json").exists():
        efficiency = {"equivalence": read(directory / "equivalence.json")}
    figures = save_figures(mode, analysis.get("configs", {}), analysis.get("contrasts", []), efficiency, destination)
    if mode == "full" and len(analysis.get("configs",{})) == 34 and all(c["complete"] for c in analysis["configs"].values()):
        from preview_plot import plot
        plot(analysis["configs"],destination/mode,full=True)
        figures.insert(0,"grid")
    lines = report_content(mode, analysis, manifest, controls, efficiency, figures)
    directory.mkdir(parents=True, exist_ok=True)
    output = directory / "REPORT.md"
    pending = output.with_suffix(".partial")
    pending.write_text("\n".join(lines).strip() + "\n", encoding="utf8")
    pending.replace(output)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=MODES)
    print(report(parser.parse_args().mode))
