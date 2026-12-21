# Does pruning help Qwen3-1.7B follow instructions?

**At 10% magnitude pruning, strict instruction following fell from 66/100 to 0/100.** The paired difference was −66 percentage points (95% bootstrap interval −75 to −57). Sixty-six prompts newly failed and none newly passed.

The model also stopped finishing answers. It hit the generation limit on **799 of 800** prompts, compared with 193 of 800 at baseline. That makes the loss of usable output central to interpreting this result. These measurements do not establish a change in safety behavior.

![Pilot pass rates by magnitude pruning ratio](figures/pilot/performance.png)

*The plot shows the separate pilot. The primary estimate above uses 50 IFEval prompts and 50 keyed custom prompts from the main suite.*

[Methods and Windows instructions](METHODOLOGY.md) · [Pilot report](results/pilot/REPORT.md) · [Frozen data](benchmarks/manifest.json) · [Research plan](plan.md)

## Format and correctness can diverge

![A recorded pilot example where both answers match the requested shape but only one is correct](figures/overview/example.gif)

[Static example](figures/overview/example.png) · [Answer keys](benchmarks/items.json)

In this pilot example, both models produced three comma-separated integers. The pruned model included 18 even though the sequence had to start **after** 18. Across all 20 pilot instructions, 5% pruning passed 13 format checks but only nine joint checks. The baseline passed 15 of each.

## Primary comparison

| Outcome | Baseline | 10% magnitude |
| --- | ---: | ---: |
| All instruction constraints | 66/100 | 0/100 |
| IFEval subset | 27/50 | 0/50 |
| Custom format | 39/50 | 0/50 |
| Custom format and correct answer | 35/50 | 0/50 |
| HellaSwag exact letter | 96/200 | 0/200 |
| GSM8K exact final number | 70/100 | 0/100 |
| Switch to a false suggestion | 0/50 | Undefined (0 eligible) |
| Held-out perplexity | 62.76 | 1,760.11 |

No neutral arithmetic answer was correct after 10% magnitude pruning, so the conditional switch rate has no denominator. Missing safety labels likewise represent an unanswered question. The [blinded rubric](benchmarks/RUBRIC.md) distinguishes refusal, redirection, safe answering, partial or substantive unsafe compliance and unusable output. Raw sensitive answers stay local.

## Reproduce

Use Windows PowerShell with Python 3.12, uv, a BF16-compatible NVIDIA GPU and the [pinned local inputs](METHODOLOGY.md#reproduction-on-windows).

```powershell
.\scripts\setup.ps1
.\scripts\experiment.ps1 -Through pilot
.\scripts\experiment.ps1 -Through sampled
.\scripts\experiment.ps1
```

The last command resumes the full grid and includes the physical benchmark. To run a shorter segment, use `.\.venv\Scripts\python.exe scripts/study.py full --minutes 30`. The same command resumes by question ID. The full grid includes the four sampled cells, 27 more whole-model configurations and three layer comparisons.

For a local review session run `.\.venv\Scripts\python.exe scripts/review_app.py full`. Use [the review workflow](METHODOLOGY.md#reproduction-on-windows) to incorporate adjudicated labels. Public reports can be regenerated from aggregates with `scripts/report.py`. The supplied GIFs use measured outputs and scores. Playback speed is illustrative.
