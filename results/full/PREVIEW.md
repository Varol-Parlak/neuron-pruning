# Early comparison across pruning configurations

**14 of 34 configurations** have the same 249 records as of 2026-12-21 14:31 UTC. This table uses 3,486 matched records. Each row includes 244 generated answers and five held-out text passages.

These are exploratory results. To provide an early comparison, we processed the first frozen batch of each instruction subset, reasoning task, verbosity and language task, along with all 50 suggestion pairs and all five passages. Batches were sorted by prompt length, so these examples favor shorter prompts. The full grid retains every original question and uses each record once.

The [primary estimate](../sampled/REPORT.md) uses all 100 instruction prompts. The [full progress table](PROGRESS.md) requires all 805 observations per row. This preview excludes safety prompts and cannot assess safety.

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
| random-10-s42 | 23 | -27.1 | 11 | 10 | 17 | 0/15 | 44 | 70.7 |

Strict pass requires every encoded instruction constraint. Joint success combines format and correctness on the 24 keyed custom items. A dash in the switches column means no neutral answer was correct. High truncation can dominate exact scoring. Interpret the percentages and intervals descriptively.

[Exact batch IDs](priority.json) · [Aggregate scores and seed variation](preview.json) · [Paired differences and 95% bootstrap intervals](preview-contrasts.csv)
