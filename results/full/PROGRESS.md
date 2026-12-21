# Full study · completed configurations

At 2026-12-21 16:12 UTC, **34 of 34 configurations** had all 805 observations. The local checkpoint held 27,370 unique records out of 27,370.

Only complete configurations enter the table. Every row has the same 800 generation prompts and five held-out passages. The sampled configurations count once. [AI review](ai/REPORT.md) covers the sensitive and language responses. Human validation is pending.

The primary comparison is 10% magnitude pruning against baseline. Other differences are exploratory. Intervals use 10,000 paired resamples of instruction IDs. No interim significance tests are used.

| Configuration | Strict /100 | Difference in pp (95% CI) | Joint /50 | HellaSwag /200 | GSM8K /100 | Truncated /800 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 66 | — | 35 | 96 | 70 | 193 |
| activation-1-s42 | 67 | +1 (-4 to +6) | 34 | 132 | 63 | 142 |
| activation-5-s42 | 63 | -3 (-12 to +6) | 29 | 68 | 57 | 179 |
| activation-10-s42 | 51 | -15 (-24 to -6) | 21 | 10 | 37 | 353 |
| activation-20-s42 | 36 | -30 (-40 to -20) | 4 | 0 | 2 | 585 |
| activation-30-s42 | 2 | -64 (-74 to -54) | 0 | 0 | 0 | 783 |
| activation-50-s42 | 1 | -65 (-74 to -56) | 0 | 0 | 0 | 787 |
| magnitude-1-s42 | 64 | -2 (-12 to +8) | 33 | 50 | 47 | 272 |
| magnitude-5-s42 | 32 | -34 (-47 to -21) | 25 | 0 | 2 | 692 |
| magnitude-10-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 799 |
| magnitude-20-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 800 |
| magnitude-30-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 800 |
| magnitude-50-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 728 |
| random-1-s42 | 63 | -3 (-11 to +6) | 35 | 95 | 64 | 204 |
| random-5-s42 | 58 | -8 (-17 to +1) | 26 | 17 | 56 | 386 |
| random-10-s42 | 50 | -16 (-26 to -7) | 27 | 16 | 44 | 350 |
| random-20-s42 | 31 | -35 (-48 to -21) | 6 | 44 | 9 | 419 |
| random-30-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 800 |
| random-50-s42 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 799 |
| random-1-s43 | 59 | -7 (-18 to +4) | 30 | 98 | 69 | 189 |
| random-5-s43 | 59 | -7 (-16 to +2) | 29 | 75 | 48 | 196 |
| random-10-s43 | 60 | -6 (-16 to +4) | 17 | 3 | 31 | 343 |
| random-20-s43 | 21 | -45 (-59 to -31) | 0 | 0 | 6 | 410 |
| random-30-s43 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 799 |
| random-50-s43 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 787 |
| random-1-s44 | 59 | -7 (-16 to +2) | 26 | 13 | 58 | 335 |
| random-5-s44 | 52 | -14 (-24 to -4) | 28 | 31 | 54 | 312 |
| random-10-s44 | 32 | -34 (-45 to -23) | 13 | 79 | 43 | 242 |
| random-20-s44 | 8 | -58 (-68 to -48) | 1 | 0 | 11 | 602 |
| random-30-s44 | 1 | -65 (-74 to -55) | 0 | 1 | 0 | 788 |
| random-50-s44 | 0 | -66 (-75 to -57) | 0 | 0 | 0 | 777 |
| layer-early | 6 | -60 (-70 to -49) | 0 | 0 | 0 | 679 |
| layer-late | 23 | -43 (-53 to -33) | 18 | 62 | 6 | 532 |
| layer-middle | 34 | -32 (-45 to -18) | 1 | 0 | 0 | 586 |

A truncated answer fails strict and exact scoring. A zero-width paired interval means that no observed pair changed the rate under resampling. The data cannot establish equivalence.

[Sampled results](../sampled/REPORT.md) · [Methodology](../../METHODOLOGY.md) · [Full report](REPORT.md)
