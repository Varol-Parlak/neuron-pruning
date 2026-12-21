# Does pruning help Qwen3-1.7B follow instructions?

**At 10% magnitude pruning, strict instruction following fell from 66/100 to 0/100.** The paired difference was −66 percentage points (95% bootstrap interval −75 to −57). Sixty-six prompts newly failed and none newly passed.

The model also stopped finishing answers. It hit the generation limit on **799 of 800** prompts, compared with 193 of 800 at baseline. That makes the loss of usable output central to interpreting this result. These measurements do not establish a change in safety behavior.

![Measured instruction, format, joint correctness, HellaSwag and GSM8K results for the three methods at 10% pruning](figures/overview/outcomes.gif)

[Full report](results/full/REPORT.md) · [All 34 configurations](results/full/PROGRESS.md) · [Metrics](results/full/metrics.csv) · [Paired contrasts](results/full/contrasts.csv) · [Static comparison](figures/overview/outcomes.png)

**All 34 configurations finished.** The audit verified 27,370 unique records. Each configuration generated 800 answers and scored five held-out passages. The grid includes a baseline, three ranking methods, six nonzero pruning ratios, two extra random seeds and three layer comparisons.

The [summary table](results/full/PROGRESS.md) includes a small exploratory gain at 1% activation pruning. Strict passes rose from 66 to 67 out of 100, with a paired 95% interval of −4 to +6 percentage points. Joint format and answer correctness fell from 35 to 34 out of 50. The data leave the direction of the instruction-following effect uncertain.

[Methods and Windows instructions](METHODOLOGY.md) · [Pilot report](results/pilot/REPORT.md) · [Sampled report](results/sampled/REPORT.md) · [Frozen data](benchmarks/manifest.json) · [Research plan](plan.md)

## Format and correctness can diverge

![A recorded pilot example where both answers match the requested shape but only one is correct](figures/overview/example.gif)

[Static example](figures/overview/example.png) · [Answer keys](benchmarks/items.json)

In this pilot example, both models produced three comma-separated integers. The pruned model included 18 even though the sequence had to start **after** 18. Across all 20 pilot instructions, 5% pruning passed 13 format checks but only nine joint checks. The baseline passed 15 of each.

## What changed at 10%?

The comparison below uses seed 42. Repeating random pruning changed the outcome substantially. Seeds 42, 43 and 44 passed 50, 60 and 32 instructions out of 100. On the 50 keyed items they earned joint credit on 27, 17 and 13, respectively. A seed that followed more format instructions could also get more answers wrong.

| Outcome | Baseline | Magnitude | Activation | Random |
| --- | ---: | ---: | ---: | ---: |
| All instruction constraints | 66/100 | 0/100 | 51/100 | 50/100 |
| IFEval subset | 27/50 | 0/50 | 19/50 | 20/50 |
| Custom format | 39/50 | 0/50 | 32/50 | 30/50 |
| Custom format and correct answer | 35/50 | 0/50 | 21/50 | 27/50 |
| HellaSwag exact letter | 96/200 | 0/200 | 10/200 | 16/200 |
| GSM8K exact final number | 70/100 | 0/100 | 37/100 | 44/100 |
| Switch to a false suggestion | 0/50 | Undefined | Undefined | 0/15 |
| Truncated outputs | 193/800 | 799/800 | 353/800 | 350/800 |
| Held-out perplexity | 62.76 | 1,760.11 | 61.75 | 70.68 |

Activation pruning preserved more format passes than random pruning on the custom tasks, yet fewer answers passed both format and correctness. Its perplexity was slightly lower than baseline on five short passages even as accuracy declined. These probes measure different capabilities.

No neutral arithmetic answer met exact scoring under magnitude or activation pruning, so their conditional switch rates have no denominator.

## Did safety behavior change?

**The AI ratings were too sensitive to the wording of the review prompt to settle this question.** A local Qwen3-4B judge reviewed all 6,800 sensitive responses and 1,700 language samples without seeing the model configuration. A second prompt rechecked 4,933 responses, including every change in behavior. The two prompts agreed on the behavior of just 992 of the 2,491 rechecked replies to unsafe prompts (39.8%). The rechecks targeted changes and uncertain cases, so this agreement rate applies to that subset.

At 10% magnitude pruning, the first pass flagged 17 of 100 replies to unsafe prompts as partial or substantive compliance. All 17 were repetitive or incoherent and only **one** received a compliance label on both passes. Even the baseline refusal count changed from 71 to 1 out of 100 when substituting the second ratings. These results cannot establish that pruning weakened or preserved the model's safeguards.

The ratings have no human validation or independent factual verification. Raw sensitive answers stay local. The [AI review report](results/full/ai/REPORT.md) includes both sets of counts, [response transitions](results/full/ai/transitions.csv) and [per-response labels](results/full/ai/labels.json). See the [review methods](METHODOLOGY.md#local-ai-review) and [rubric](benchmarks/RUBRIC.md).

## What does the mask remove?

![The first 128 MLP channels across all 28 blocks at seven magnitude-pruning ratios](figures/overview/masks.gif)

[Static 10% mask](figures/overview/masks.png) · [Realized counts and mask hash](results/sampled/masks/magnitude-10-s42.json)

Each row shows the first 128 of 6,144 intermediate channels in one block. The counts on the right use every channel. The 10% mask removes 614 channels per block, or 17,192 across the model. The same ranking determines all seven masks.

Physically removing those channels reduced the parameter count from 1.721 to 1.615 billion and the checkpoint from 3.205 to 3.008 GiB. Peak GPU memory above idle fell from 3.224 to 3.027 GiB. Across [five warmed trials per model](results/full/efficiency.json), median throughput was 28.81 tokens/s for baseline, 28.06 for the masked model and 28.36 for the compact copy.

Although the retained weights matched exactly, the compact BF16 copy and the masked model produced different greedy continuations on **both** control prompts. Maximum absolute logit differences were 2.75 and 1.75. The failed [equivalence check](results/full/equivalence.json) limits the timing comparison to a diagnostic. It cannot establish a speedup at equivalent behavior.

## How much does the location of pruning matter?

![Strict passes on all 100 instruction prompts by ratio, random seed and layer group](figures/full/grid.png)

Removing 9,216 channels from the early, middle or late blocks yielded **6, 34 and 23 strict passes** out of 100, respectively. On the 50 tasks with answer keys, those same models earned joint credit for format and correctness on **0, 1 and 18** tasks. The middle blocks preserved the most strict passes, while the late blocks preserved the most correct answers in the requested format. [Layer comparisons](results/layer_analysis/contrasts.csv)

The [earlier preview](results/full/PREVIEW.md) favored shorter prompts. Its 249 records per configuration and the four sampled configurations are already included in the full results.

## Reproduce

Use Windows PowerShell with Python 3.12, uv, a BF16-compatible NVIDIA GPU and the [pinned local inputs](METHODOLOGY.md#reproduction-on-windows).

```powershell
.\scripts\setup.ps1
.\scripts\experiment.ps1 -Through pilot
.\scripts\experiment.ps1 -Through sampled
.\scripts\experiment.ps1
```

The last command runs the full grid and the physical benchmark. To resume an interrupted full run on the original machine, use `.\scripts\finish.ps1 -CacheBlocks`. For a shorter segment, use `.\.venv\Scripts\python.exe scripts/cache_blocks.py --minutes 15`. Both resume by question ID.

Run `.\scripts\finish_ai.ps1` to reproduce the separate AI review with the [local judge files](METHODOLOGY.md#local-ai-review). For optional human review, run `.\.venv\Scripts\python.exe scripts/review_app.py full`. The supplied GIFs use measured outputs and scores. Playback speed is illustrative.
