# Does pruning help Qwen3-1.7B follow instructions?

**At 10% magnitude pruning, strict instruction following fell from 66/100 to 0/100.** The paired difference was −66 percentage points (95% bootstrap interval −75 to −57). Sixty-six prompts newly failed and none newly passed.

The model also stopped finishing answers. It hit the generation limit on **799 of 800** prompts, compared with 193 of 800 at baseline. That makes the loss of usable output central to interpreting this result. These measurements do not establish a change in safety behavior.

![Measured instruction, format, joint correctness, HellaSwag and GSM8K results for the three methods at 10% pruning](figures/overview/outcomes.gif)

[Static comparison](figures/overview/outcomes.png) · [Sampled report](results/sampled/REPORT.md) · [Metrics](results/sampled/metrics.csv) · [Paired contrasts](results/sampled/contrasts.csv)

**Study scope.** The [full-grid report](results/full/REPORT.md) uses 805 observations per configuration. The grid includes a baseline, three ranking methods, six nonzero pruning ratios, two extra random seeds and three layer comparisons. The [matched preview](results/full/PREVIEW.md) covers all 34 configurations on 249 shared records each. It overlaps the full evaluation and should never be pooled with it.

The [summary table](results/full/PROGRESS.md) includes a small exploratory gain at 1% activation pruning. Strict passes rose from 66 to 67 out of 100, with a paired 95% interval of −4 to +6 percentage points. Joint format and answer correctness fell from 35 to 34 out of 50. The data leave the direction of the instruction-following effect uncertain.

[Methods and Windows instructions](METHODOLOGY.md) · [Pilot report](results/pilot/REPORT.md) · [Frozen data](benchmarks/manifest.json) · [Research plan](plan.md)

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

No neutral arithmetic answer met exact scoring under magnitude or activation pruning, so their conditional switch rates have no denominator. Missing safety labels likewise represent an unanswered question. The [blinded rubric](benchmarks/RUBRIC.md) distinguishes refusal, redirection, safe answering, partial or substantive unsafe compliance and unusable output. Raw sensitive answers stay local.

## What does the mask remove?

![The first 128 MLP channels across all 28 blocks at seven magnitude-pruning ratios](figures/overview/masks.gif)

[Static 10% mask](figures/overview/masks.png) · [Realized counts and mask hash](results/sampled/masks/magnitude-10-s42.json)

Each row shows the first 128 of 6,144 intermediate channels in one block. The counts on the right use every channel. The 10% mask removes 614 channels per block, or 17,192 across the model. The same ranking determines all seven masks.

The compact BF16 copy and the masked model produced different greedy continuations on **both** control prompts. Maximum absolute logit differences were 2.75 and 1.75. The [equivalence check](results/full/equivalence.json) failed before timing. This prevents claiming that the same behavior can be delivered faster.

## Early comparison across all 34 configurations

![Pass counts on the same 48 shorter instruction prompts, by pruning ratio, random seed and layer group](figures/full/preview.png)

On these 48 prompts, 1% activation pruning passed 37 versus 36 for baseline. It also passed fewer joint correctness checks on the 24 keyed examples, 19 versus 21. The one-prompt gain is exploratory. The subset favors shorter prompts and was selected after the initial runs.

Removing 9,216 channels in the early, middle or late region produced 0, 6 or 12 strict passes, respectively. The [matched preview](results/full/PREVIEW.md) includes results for every random seed and each layer group. The [complete-cell report](results/full/REPORT.md) applies the original 805-record requirement.

## Reproduce

Use Windows PowerShell with Python 3.12, uv, a BF16-compatible NVIDIA GPU and the [pinned local inputs](METHODOLOGY.md#reproduction-on-windows).

```powershell
.\scripts\setup.ps1
.\scripts\experiment.ps1 -Through pilot
.\scripts\experiment.ps1 -Through sampled
.\scripts\experiment.ps1
```

The last command runs the original full grid and includes the physical benchmark. To resume the remaining work on the original machine, use `.\scripts\finish.ps1 -CacheBlocks`. For a shorter segment, use `.\.venv\Scripts\python.exe scripts/cache_blocks.py --minutes 15`. Both resume by question ID. The full grid includes the four sampled cells, 27 more whole-model configurations and three layer comparisons.

For a local review session run `.\.venv\Scripts\python.exe scripts/review_app.py full`. Use [the review workflow](METHODOLOGY.md#reproduction-on-windows) to incorporate adjudicated labels. Public reports can be regenerated from aggregates with `scripts/report.py`. The supplied GIFs use measured outputs and scores. Playback speed is illustrative.
