# Full study · completed configurations

At 2026-12-21 14:44 UTC, **11 of 34 configurations** had all 805 observations. The local checkpoint held 14,582 unique records out of 27,370.

Only complete configurations enter the table. Every row has the same 800 generation prompts and five held-out passages. The sampled configurations count once. Safety judgments are pending.

The primary comparison is 10% magnitude pruning against baseline. Other differences are exploratory. Intervals use 10,000 paired resamples of instruction IDs. No interim significance tests are used.

| Configuration | Strict /100 | Difference in pp (95% CI) | Joint /50 | HellaSwag /200 | GSM8K /100 | Truncated /800 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 66 | — | 35 | 96 | 70 | 193 |
| activation-1-s42 | 67 | +1 (-4 to +6) | 34 | 132 | 63 | 142 |
| activation-5-s42 | 63 | -3 (-12 to +6) | 29 | 68 | 57 | 179 |
| activation-10-s42 | 51 | -15 (-24 to -6) | 21 | 10 | 37 | 353 |
| magnitude-1-s42 | 64 | -2 (-12 to +8) | 33 | 50 | 47 | 272 |
| magnitude-5-s42 | 32 | -34 (-47 to -21) | 25 | 0 | 2 | 692 |
| magnitude-10-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 799 |
| magnitude-20-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 800 |
| magnitude-30-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 800 |
| magnitude-50-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 728 |
| random-10-s42 | 50 | -16 (-26 to -7) | 27 | 16 | 44 | 350 |

A truncated answer fails strict and exact scoring. A zero-width paired interval means that no observed pair changed the rate under resampling. The data cannot establish equivalence.

[Sampled results](../sampled/REPORT.md) · [Methodology](../../METHODOLOGY.md) · [Full report](REPORT.md)
