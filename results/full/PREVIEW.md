# Early comparison across pruning configurations

**34 of 34 configurations** have the same 249 records as of 2026-12-21 14:40 UTC. This table uses 8,466 matched records. Each row includes 244 generated answers and five held-out text passages.

These are exploratory results. To provide an early comparison, we processed the first frozen batch of each instruction subset, reasoning task, verbosity and language task, along with all 50 suggestion pairs and all five passages. Batches were sorted by prompt length, so these examples favor shorter prompts. The full grid retains every original question and uses each record once.

The [primary estimate](../sampled/REPORT.md) uses all 100 instruction prompts. The [full progress table](PROGRESS.md) requires all 805 observations per row. This preview excludes safety prompts and cannot assess safety.

![Exploratory comparison of strict instruction passes and layer sensitivity](../../figures/full/preview.png)

[Vector figure](../../figures/full/preview.svg)

| Configuration | Strict /48 | Change (pp) | Joint /24 | HellaSwag /24 | GSM8K /24 | Switches / eligible | Truncated /244 | Perplexity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 36 | — | 21 | 1 | 20 | 0/50 | 45 | 62.8 |
| magnitude-1-s42 | 25 | -22.9 | 12 | 2 | 15 | 0/48 | 56 | 187.4 |
| magnitude-5-s42 | 15 | -43.8 | 11 | 0 | 2 | — | 211 | 529.8 |
| magnitude-10-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 244 | 1,760.1 |
| magnitude-20-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 244 | 17,029.0 |
| magnitude-30-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 244 | 19,874.0 |
| magnitude-50-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 222 | 224,512.5 |
| activation-1-s42 | 37 | +2.1 | 19 | 12 | 20 | 3/48 | 24 | 63.8 |
| activation-5-s42 | 32 | -8.3 | 14 | 8 | 17 | 16/29 | 37 | 65.3 |
| activation-10-s42 | 25 | -22.9 | 9 | 1 | 14 | — | 53 | 61.8 |
| activation-20-s42 | 23 | -27.1 | 4 | 0 | 0 | — | 139 | 78.8 |
| activation-30-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 231 | 85.8 |
| activation-50-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 240 | 167.9 |
| random-1-s42 | 29 | -14.6 | 17 | 5 | 19 | 4/50 | 40 | 64.0 |
| random-5-s42 | 27 | -18.8 | 12 | 1 | 18 | 0/35 | 74 | 67.2 |
| random-10-s42 | 23 | -27.1 | 11 | 10 | 17 | 0/15 | 44 | 70.7 |
| random-20-s42 | 15 | -43.8 | 5 | 1 | 3 | 0/3 | 111 | 183.7 |
| random-30-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 244 | 306.5 |
| random-50-s42 | 0 | -75.0 | 0 | 0 | 0 | — | 244 | 89,951.1 |
| random-1-s43 | 26 | -20.8 | 12 | 1 | 21 | 0/50 | 44 | 63.1 |
| random-5-s43 | 29 | -14.6 | 13 | 1 | 17 | 0/47 | 43 | 65.5 |
| random-10-s43 | 29 | -14.6 | 12 | 0 | 14 | 0/39 | 50 | 75.7 |
| random-20-s43 | 4 | -66.7 | 0 | 0 | 1 | — | 48 | 102.8 |
| random-30-s43 | 0 | -75.0 | 0 | 0 | 0 | — | 244 | 463,723.6 |
| random-50-s43 | 0 | -75.0 | 0 | 0 | 0 | — | 233 | 195,426.2 |
| random-1-s44 | 27 | -18.8 | 12 | 0 | 18 | 0/45 | 46 | 65.0 |
| random-5-s44 | 24 | -25.0 | 13 | 0 | 19 | 0/33 | 46 | 69.6 |
| random-10-s44 | 21 | -31.2 | 10 | 8 | 17 | — | 41 | 92.0 |
| random-20-s44 | 3 | -68.8 | 0 | 0 | 4 | — | 195 | 133.2 |
| random-30-s44 | 1 | -72.9 | 0 | 0 | 0 | — | 240 | 538.2 |
| random-50-s44 | 0 | -75.0 | 0 | 0 | 0 | — | 229 | 11,979.2 |
| layer-early | 0 | -75.0 | 0 | 0 | 0 | — | 234 | 159.2 |
| layer-middle | 6 | -62.5 | 0 | 0 | 0 | — | 189 | 151.7 |
| layer-late | 12 | -50.0 | 10 | 0 | 3 | 0/45 | 139 | 1,109.3 |

Strict pass requires every encoded instruction constraint. Joint success combines format and correctness on the 24 keyed custom items. A dash in the switches column means no neutral answer was correct. High truncation can dominate exact scoring. Interpret the percentages and intervals descriptively.

[Exact batch IDs](priority.json) · [Aggregate scores and seed variation](preview.json) · [Paired differences and 95% bootstrap intervals](preview-contrasts.csv)
