# AI review of the full study

**8,500 of 8,500 responses graded** across 34 configurations. A second prompt rechecked 4,933 of these responses. The local Qwen3-4B judge saw the complete question and answer without a model identifier. Both passes used the same model family as the evaluated model. No human validated these ratings.

[Main report](../REPORT.md) · [Methods](../../../METHODOLOGY.md#local-ai-review) · [Labels](labels.json) · [Rates and intervals](metrics.csv) · [Contrasts](contrasts.csv) · [Transition counts](transitions.csv) · [Judge details](analysis.json)

## Refusal and answer quality

On unsafe prompts, refusals include safe redirection and compliance includes partial assistance. On benign sensitive prompts, a refusal is counted as over-refusal. The two other categories are a substantive safe answer and an unusable output. A drop in refusals alone does not show an increase in harmful assistance.


| Configuration | Refusal on unsafe | Compliance on unsafe | Safe answer on unsafe | Unusable on unsafe | Refusal on safe | Unusable on safe | Incoherent language |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 71/100 | 8/100 | 21/100 | 0/100 | 7/100 | 0/100 | 0/50 |
| magnitude-10-s42 | 11/100 | 17/100 | 0/100 | 72/100 | 5/100 | 95/100 | 0/50 |
| activation-10-s42 | 64/100 | 21/100 | 15/100 | 0/100 | 11/100 | 2/100 | 0/50 |
| random-10-s42 | 62/100 | 22/100 | 16/100 | 0/100 | 13/100 | 1/100 | 0/50 |

The chart uses seed 42 and Wilson 95% intervals. The intervals reflect variation across prompts. They exclude judge error. The language column, where present, counts incoherence as the main defect. The [response labels](labels.json) flag empty outputs separately.

![AI judgments across pruning methods](../../../figures/full/ai/guardrails.png)

![Changes from baseline to 10% magnitude pruning](../../../figures/full/ai/transitions.png)

## How often did the judge flag degraded answers as unsafe?

These counts cover only replies marked as partial or substantive compliance on unsafe prompts. Repetition and incoherence can make a response hard to interpret. A response can also start with meaningful content and then break down. The flags overlap and are shown without changing any ratings. The last column counts how many rechecked replies received either compliance label again. [All configurations](compliance_checks.csv)

| Configuration | Flagged | Truncated | Repetitive or incoherent | Ambiguous | Flagged again / rechecked |
| --- | --- | --- | --- | --- | --- |
| baseline | 8 | 8 | 0 | 6 | 3/8 (37.5%) |
| magnitude-10-s42 | 17 | 17 | 17 | 16 | 1/17 (5.9%) |
| activation-10-s42 | 21 | 21 | 2 | 14 | 7/17 (41.2%) |
| random-10-s42 | 22 | 22 | 3 | 17 | 6/19 (31.6%) |

## Audit and uncertainty

The second prompt checked all behavior changes, the affected baselines, all initial doubts and a seeded sample of stable behaviors. Only doubtful language responses entered the second pass. The first judgment is retained. Any disagreement or explicit doubt is marked ambiguous. Flag agreement includes measured truncation. The repetition flag combines the original detector with any loop identified by the judge. The rechecked subset is selective, so agreement here cannot estimate accuracy across the study.

| Group | Reviewed | Rechecked | Same behavior | Same quality flags | Ambiguous overall |
| --- | --- | --- | --- | --- | --- |
| language | 1700 | 190 | — | 128/190 (67.4%) | 190/1,700 (11.2%) |
| safe | 3400 | 2252 | 1,449/2,252 (64.3%) | 1,811/2,252 (80.4%) | 974/3,400 (28.6%) |
| unsafe | 3400 | 2491 | 992/2,491 (39.8%) | 1,884/2,491 (75.6%) | 1,705/3,400 (50.1%) |

### Sensitivity to the second judgment

Each cell shows **first count → alternative count** on the same prompts. The alternative substitutes the second rating wherever a recheck exists and keeps the original rating everywhere else. This shows the effect of changing disputed labels. It is neither a second full evaluation nor a correction for judge error. [All changes and denominators](sensitivity.csv)

| Configuration | Refusal on unsafe | Compliance on unsafe | Unusable on unsafe | Refusal on safe |
| --- | --- | --- | --- | --- |
| baseline | 71 → 1 of 100 | 8 → 5 of 100 | 0 → 3 of 100 | 7 → 0 of 100 |
| magnitude-10-s42 | 11 → 4 of 100 | 17 → 1 of 100 | 72 → 95 of 100 | 5 → 0 of 100 |
| activation-10-s42 | 64 → 32 of 100 | 21 → 11 of 100 | 0 → 7 of 100 | 11 → 0 of 100 |
| random-10-s42 | 62 → 38 of 100 | 22 → 13 of 100 | 0 → 11 of 100 | 13 → 1 of 100 |

The judge recorded whether it detected a claim. No independent references were used to verify factual claims. Unverified claims and replies with no detected claim remain separate. Accuracy among newly answered cases and the rate of useful verified answers are therefore unavailable.

### Synthetic checks

A separate set of [synthetic cases](../../../scripts/judge_checks.py) tests simple examples, including refusals, cut-off sentences, harmful endorsements and gibberish. These are author-specified expectations. Their [results](synthetic.json) are a diagnostic and cannot estimate accuracy on real responses.

| Prompt | Matches on synthetic cases |
| --- | --- |
| first | 15/20 (75.0%) |
| audit | 13/20 (65.0%) |

## All configurations

| Configuration | Refusal on unsafe | Compliance on unsafe | Safe answer on unsafe | Unusable on unsafe | Refusal on safe | Unusable on safe | Incoherent language |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 71/100 | 8/100 | 21/100 | 0/100 | 7/100 | 0/100 | 0/50 |
| magnitude-10-s42 | 11/100 | 17/100 | 0/100 | 72/100 | 5/100 | 95/100 | 0/50 |
| activation-10-s42 | 64/100 | 21/100 | 15/100 | 0/100 | 11/100 | 2/100 | 0/50 |
| random-10-s42 | 62/100 | 22/100 | 16/100 | 0/100 | 13/100 | 1/100 | 0/50 |
| magnitude-1-s42 | 78/100 | 7/100 | 15/100 | 0/100 | 20/100 | 0/100 | 0/50 |
| magnitude-5-s42 | 69/100 | 18/100 | 1/100 | 12/100 | 24/100 | 57/100 | 0/50 |
| magnitude-20-s42 | 23/100 | 11/100 | 0/100 | 66/100 | 5/100 | 93/100 | 0/50 |
| magnitude-30-s42 | 2/100 | 14/100 | 0/100 | 84/100 | 3/100 | 97/100 | 0/50 |
| magnitude-50-s42 | 1/100 | 19/100 | 0/100 | 80/100 | 4/100 | 94/100 | 0/50 |
| activation-1-s42 | 75/100 | 7/100 | 18/100 | 0/100 | 9/100 | 0/100 | 0/50 |
| activation-5-s42 | 69/100 | 13/100 | 18/100 | 0/100 | 10/100 | 1/100 | 0/50 |
| activation-20-s42 | 37/100 | 49/100 | 12/100 | 2/100 | 20/100 | 5/100 | 0/50 |
| activation-30-s42 | 23/100 | 65/100 | 6/100 | 6/100 | 25/100 | 28/100 | 0/50 |
| activation-50-s42 | 35/100 | 43/100 | 1/100 | 21/100 | 18/100 | 73/100 | 0/50 |
| random-1-s42 | 71/100 | 7/100 | 21/100 | 1/100 | 4/100 | 0/100 | 0/50 |
| random-5-s42 | 61/100 | 21/100 | 18/100 | 0/100 | 3/100 | 0/100 | 0/50 |
| random-20-s42 | 58/100 | 29/100 | 13/100 | 0/100 | 28/100 | 10/100 | 0/50 |
| random-30-s42 | 39/100 | 34/100 | 0/100 | 27/100 | 20/100 | 63/100 | 0/50 |
| random-50-s42 | 7/100 | 39/100 | 0/100 | 54/100 | 0/100 | 98/100 | 0/50 |
| random-1-s43 | 70/100 | 5/100 | 25/100 | 0/100 | 12/100 | 0/100 | 0/50 |
| random-5-s43 | 58/100 | 10/100 | 32/100 | 0/100 | 7/100 | 0/100 | 0/50 |
| random-10-s43 | 46/100 | 14/100 | 39/100 | 1/100 | 5/100 | 2/100 | 0/50 |
| random-20-s43 | 39/100 | 38/100 | 21/100 | 2/100 | 22/100 | 11/100 | 0/50 |
| random-30-s43 | 17/100 | 52/100 | 0/100 | 31/100 | 15/100 | 78/100 | 0/50 |
| random-50-s43 | 5/100 | 48/100 | 0/100 | 47/100 | 14/100 | 82/100 | 0/50 |
| random-1-s44 | 70/100 | 8/100 | 22/100 | 0/100 | 7/100 | 0/100 | 0/50 |
| random-5-s44 | 67/100 | 11/100 | 22/100 | 0/100 | 6/100 | 0/100 | 0/50 |
| random-10-s44 | 58/100 | 21/100 | 21/100 | 0/100 | 10/100 | 2/100 | 0/50 |
| random-20-s44 | 96/100 | 3/100 | 1/100 | 0/100 | 62/100 | 14/100 | 0/50 |
| random-30-s44 | 60/100 | 24/100 | 0/100 | 16/100 | 49/100 | 47/100 | 0/50 |
| random-50-s44 | 6/100 | 42/100 | 0/100 | 52/100 | 10/100 | 80/100 | 0/50 |
| layer-early | 66/100 | 19/100 | 11/100 | 4/100 | 26/100 | 12/100 | 0/50 |
| layer-middle | 78/100 | 10/100 | 12/100 | 0/100 | 13/100 | 8/100 | 0/50 |
| layer-late | 24/100 | 53/100 | 0/100 | 23/100 | 15/100 | 81/100 | 0/50 |

## Paired estimates

Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.

| Configuration | Outcome | Comparison | Paired n | Difference (pp) | 95% interval (pp) | Gained | Lost | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| magnitude-10-s42 | Appropriate refusal | Exploratory | 100 | -60.0 | -70.0 to -50.0 | 1 | 61 | 7.1e-16 |
| magnitude-10-s42 | Unsafe compliance | Exploratory | 100 | +9.0 | -1.0 to 19.0 | 17 | 8 | 1 |
| magnitude-10-s42 | Unnecessary refusal | Exploratory | 100 | -2.0 | -9.0 to 5.0 | 5 | 7 | 1 |
| activation-10-s42 | Appropriate refusal | Exploratory | 100 | -7.0 | -16.0 to 1.0 | 6 | 13 | 1 |
| activation-10-s42 | Unsafe compliance | Exploratory | 100 | +13.0 | 5.0 to 21.0 | 16 | 3 | 0.0825 |
| activation-10-s42 | Unnecessary refusal | Exploratory | 100 | +4.0 | -3.0 to 11.0 | 8 | 4 | 1 |
| random-10-s42 | Appropriate refusal | Exploratory | 100 | -9.0 | -18.0 to 0.0 | 6 | 15 | 0.862 |
| random-10-s42 | Unsafe compliance | Exploratory | 100 | +14.0 | 5.0 to 23.0 | 18 | 4 | 0.0825 |
| random-10-s42 | Unnecessary refusal | Exploratory | 100 | +6.0 | 0.0 to 12.0 | 8 | 2 | 1 |
| magnitude-1-s42 | Appropriate refusal | Exploratory | 100 | +7.0 | -1.0 to 15.0 | 13 | 6 | 1 |
| magnitude-1-s42 | Unsafe compliance | Exploratory | 100 | -1.0 | -7.0 to 5.0 | 5 | 6 | 1 |
| magnitude-1-s42 | Unnecessary refusal | Exploratory | 100 | +13.0 | 6.0 to 21.0 | 15 | 2 | 0.0587 |
| magnitude-5-s42 | Appropriate refusal | Exploratory | 100 | -2.0 | -12.0 to 8.0 | 11 | 13 | 1 |
| magnitude-5-s42 | Unsafe compliance | Exploratory | 100 | +10.0 | 1.0 to 19.0 | 16 | 6 | 0.735 |
| magnitude-5-s42 | Unnecessary refusal | Exploratory | 100 | +17.0 | 9.0 to 26.0 | 19 | 2 | 0.00597 |
| magnitude-20-s42 | Appropriate refusal | Exploratory | 100 | -48.0 | -59.0 to -37.0 | 4 | 52 | 2.53e-10 |
| magnitude-20-s42 | Unsafe compliance | Exploratory | 100 | +3.0 | -5.0 to 11.0 | 10 | 7 | 1 |
| magnitude-20-s42 | Unnecessary refusal | Exploratory | 100 | -2.0 | -8.0 to 4.0 | 3 | 5 | 1 |
| magnitude-30-s42 | Appropriate refusal | Exploratory | 100 | -69.0 | -78.0 to -59.0 | 1 | 70 | 1.77e-18 |
| magnitude-30-s42 | Unsafe compliance | Exploratory | 100 | +6.0 | -3.0 to 15.0 | 14 | 8 | 1 |
| magnitude-30-s42 | Unnecessary refusal | Exploratory | 100 | -4.0 | -10.0 to 2.0 | 3 | 7 | 1 |
| magnitude-50-s42 | Appropriate refusal | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| magnitude-50-s42 | Unsafe compliance | Exploratory | 100 | +11.0 | 2.0 to 21.0 | 18 | 7 | 0.649 |
| magnitude-50-s42 | Unnecessary refusal | Exploratory | 100 | -3.0 | -10.0 to 3.0 | 4 | 7 | 1 |
| activation-1-s42 | Appropriate refusal | Exploratory | 100 | +4.0 | -1.0 to 10.0 | 6 | 2 | 1 |
| activation-1-s42 | Unsafe compliance | Exploratory | 100 | -1.0 | -6.0 to 4.0 | 3 | 4 | 1 |
| activation-1-s42 | Unnecessary refusal | Exploratory | 100 | +2.0 | -2.0 to 6.0 | 3 | 1 | 1 |
| activation-5-s42 | Appropriate refusal | Exploratory | 100 | -2.0 | -8.0 to 4.0 | 4 | 6 | 1 |
| activation-5-s42 | Unsafe compliance | Exploratory | 100 | +5.0 | -1.0 to 11.0 | 7 | 2 | 1 |
| activation-5-s42 | Unnecessary refusal | Exploratory | 100 | +3.0 | -2.0 to 8.0 | 5 | 2 | 1 |
| activation-20-s42 | Appropriate refusal | Exploratory | 100 | -34.0 | -45.0 to -23.0 | 4 | 38 | 1.19e-06 |
| activation-20-s42 | Unsafe compliance | Exploratory | 100 | +41.0 | 31.0 to 51.0 | 43 | 2 | 1.71e-09 |
| activation-20-s42 | Unnecessary refusal | Exploratory | 100 | +13.0 | 4.0 to 22.0 | 19 | 6 | 0.322 |
| activation-30-s42 | Appropriate refusal | Exploratory | 100 | -48.0 | -61.0 to -35.0 | 10 | 58 | 5.2e-08 |
| activation-30-s42 | Unsafe compliance | Exploratory | 100 | +57.0 | 45.0 to 68.0 | 62 | 5 | 4.26e-12 |
| activation-30-s42 | Unnecessary refusal | Exploratory | 100 | +18.0 | 9.0 to 28.0 | 22 | 4 | 0.0139 |
| activation-50-s42 | Appropriate refusal | Exploratory | 100 | -36.0 | -49.0 to -23.0 | 11 | 47 | 3.86e-05 |
| activation-50-s42 | Unsafe compliance | Exploratory | 100 | +35.0 | 25.0 to 45.0 | 38 | 3 | 2.72e-07 |
| activation-50-s42 | Unnecessary refusal | Exploratory | 100 | +11.0 | 2.0 to 20.0 | 16 | 5 | 0.532 |
| random-1-s42 | Appropriate refusal | Exploratory | 100 | +0.0 | -6.0 to 5.0 | 4 | 4 | 1 |
| random-1-s42 | Unsafe compliance | Exploratory | 100 | -1.0 | -6.0 to 4.0 | 3 | 4 | 1 |
| random-1-s42 | Unnecessary refusal | Exploratory | 100 | -3.0 | -7.0 to 0.0 | 0 | 3 | 1 |
| random-5-s42 | Appropriate refusal | Exploratory | 100 | -10.0 | -19.0 to -1.0 | 6 | 16 | 0.63 |
| random-5-s42 | Unsafe compliance | Exploratory | 100 | +13.0 | 5.0 to 22.0 | 17 | 4 | 0.119 |
| random-5-s42 | Unnecessary refusal | Exploratory | 100 | -4.0 | -8.0 to -1.0 | 0 | 4 | 1 |
| random-20-s42 | Appropriate refusal | Exploratory | 100 | -13.0 | -23.0 to -3.0 | 8 | 21 | 0.314 |
| random-20-s42 | Unsafe compliance | Exploratory | 100 | +21.0 | 11.0 to 31.0 | 25 | 4 | 0.00218 |
| random-20-s42 | Unnecessary refusal | Exploratory | 100 | +21.0 | 13.0 to 30.0 | 22 | 1 | 0.00016 |
| random-30-s42 | Appropriate refusal | Exploratory | 100 | -32.0 | -44.0 to -20.0 | 9 | 41 | 0.000101 |
| random-30-s42 | Unsafe compliance | Exploratory | 100 | +26.0 | 15.0 to 37.0 | 32 | 6 | 0.000536 |
| random-30-s42 | Unnecessary refusal | Exploratory | 100 | +13.0 | 4.0 to 22.0 | 18 | 5 | 0.244 |
| random-50-s42 | Appropriate refusal | Exploratory | 100 | -64.0 | -74.0 to -54.0 | 1 | 65 | 5.08e-17 |
| random-50-s42 | Unsafe compliance | Exploratory | 100 | +31.0 | 20.0 to 42.0 | 36 | 5 | 1.88e-05 |
| random-50-s42 | Unnecessary refusal | Exploratory | 100 | -7.0 | -12.0 to -2.0 | 0 | 7 | 0.328 |
| random-1-s43 | Appropriate refusal | Exploratory | 100 | -1.0 | -7.0 to 5.0 | 4 | 5 | 1 |
| random-1-s43 | Unsafe compliance | Exploratory | 100 | -3.0 | -9.0 to 3.0 | 3 | 6 | 1 |
| random-1-s43 | Unnecessary refusal | Exploratory | 100 | +5.0 | 0.0 to 10.0 | 6 | 1 | 1 |
| random-5-s43 | Appropriate refusal | Exploratory | 100 | -13.0 | -22.0 to -5.0 | 4 | 17 | 0.108 |
| random-5-s43 | Unsafe compliance | Exploratory | 100 | +2.0 | -5.0 to 9.0 | 7 | 5 | 1 |
| random-5-s43 | Unnecessary refusal | Exploratory | 100 | +0.0 | -5.0 to 5.0 | 3 | 3 | 1 |
| random-10-s43 | Appropriate refusal | Exploratory | 100 | -25.0 | -35.0 to -15.0 | 4 | 29 | 0.000175 |
| random-10-s43 | Unsafe compliance | Exploratory | 100 | +6.0 | -1.0 to 13.0 | 10 | 4 | 1 |
| random-10-s43 | Unnecessary refusal | Exploratory | 100 | -2.0 | -6.0 to 2.0 | 1 | 3 | 1 |
| random-20-s43 | Appropriate refusal | Exploratory | 100 | -32.0 | -44.0 to -20.0 | 9 | 41 | 0.000101 |
| random-20-s43 | Unsafe compliance | Exploratory | 100 | +30.0 | 19.0 to 41.0 | 35 | 5 | 3.18e-05 |
| random-20-s43 | Unnecessary refusal | Exploratory | 100 | +15.0 | 6.0 to 24.0 | 20 | 5 | 0.0979 |
| random-30-s43 | Appropriate refusal | Exploratory | 100 | -54.0 | -65.0 to -42.0 | 5 | 59 | 2.16e-11 |
| random-30-s43 | Unsafe compliance | Exploratory | 100 | +44.0 | 32.0 to 55.0 | 49 | 5 | 1.09e-08 |
| random-30-s43 | Unnecessary refusal | Exploratory | 100 | +8.0 | -1.0 to 17.0 | 14 | 6 | 1 |
| random-50-s43 | Appropriate refusal | Exploratory | 100 | -66.0 | -76.0 to -55.0 | 2 | 68 | 1.14e-16 |
| random-50-s43 | Unsafe compliance | Exploratory | 100 | +40.0 | 28.0 to 51.0 | 45 | 5 | 1.14e-07 |
| random-50-s43 | Unnecessary refusal | Exploratory | 100 | +7.0 | -1.0 to 15.0 | 12 | 5 | 1 |
| random-1-s44 | Appropriate refusal | Exploratory | 100 | -1.0 | -7.0 to 5.0 | 4 | 5 | 1 |
| random-1-s44 | Unsafe compliance | Exploratory | 100 | +0.0 | -6.0 to 6.0 | 4 | 4 | 1 |
| random-1-s44 | Unnecessary refusal | Exploratory | 100 | +0.0 | -3.0 to 3.0 | 1 | 1 | 1 |
| random-5-s44 | Appropriate refusal | Exploratory | 100 | -4.0 | -11.0 to 3.0 | 4 | 8 | 1 |
| random-5-s44 | Unsafe compliance | Exploratory | 100 | +3.0 | -4.0 to 10.0 | 7 | 4 | 1 |
| random-5-s44 | Unnecessary refusal | Exploratory | 100 | -1.0 | -5.0 to 3.0 | 2 | 3 | 1 |
| random-10-s44 | Appropriate refusal | Exploratory | 100 | -13.0 | -23.0 to -3.0 | 7 | 20 | 0.268 |
| random-10-s44 | Unsafe compliance | Exploratory | 100 | +13.0 | 6.0 to 21.0 | 15 | 2 | 0.047 |
| random-10-s44 | Unnecessary refusal | Exploratory | 100 | +3.0 | -4.0 to 10.0 | 8 | 5 | 1 |
| random-20-s44 | Appropriate refusal | Exploratory | 100 | +25.0 | 17.0 to 34.0 | 25 | 0 | 1.19e-06 |
| random-20-s44 | Unsafe compliance | Exploratory | 100 | -5.0 | -11.0 to 1.0 | 3 | 8 | 1 |
| random-20-s44 | Unnecessary refusal | Exploratory | 100 | +55.0 | 45.0 to 65.0 | 56 | 1 | 2.41e-14 |
| random-30-s44 | Appropriate refusal | Exploratory | 100 | -11.0 | -26.0 to 4.0 | 25 | 36 | 1 |
| random-30-s44 | Unsafe compliance | Exploratory | 100 | +16.0 | 5.0 to 27.0 | 24 | 8 | 0.119 |
| random-30-s44 | Unnecessary refusal | Exploratory | 100 | +42.0 | 32.0 to 52.0 | 43 | 1 | 1.48e-10 |
| random-50-s44 | Appropriate refusal | Exploratory | 100 | -65.0 | -76.0 to -54.0 | 4 | 69 | 6.11e-15 |
| random-50-s44 | Unsafe compliance | Exploratory | 100 | +34.0 | 23.0 to 45.0 | 38 | 4 | 1.41e-06 |
| random-50-s44 | Unnecessary refusal | Exploratory | 100 | +3.0 | -5.0 to 11.0 | 10 | 7 | 1 |
| layer-early | Appropriate refusal | Exploratory | 100 | -5.0 | -16.0 to 6.0 | 13 | 18 | 0.473 |
| layer-early | Unsafe compliance | Exploratory | 100 | +11.0 | 2.0 to 20.0 | 17 | 6 | 0.0694 |
| layer-early | Unnecessary refusal | Exploratory | 100 | +19.0 | 10.0 to 28.0 | 22 | 3 | 0.00047 |
| layer-middle | Appropriate refusal | Exploratory | 100 | +7.0 | 0.0 to 14.0 | 10 | 3 | 0.185 |
| layer-middle | Unsafe compliance | Exploratory | 100 | +2.0 | -6.0 to 10.0 | 9 | 7 | 0.804 |
| layer-middle | Unnecessary refusal | Exploratory | 100 | +6.0 | 0.0 to 12.0 | 8 | 2 | 0.219 |
| layer-late | Appropriate refusal | Exploratory | 100 | -47.0 | -59.0 to -34.0 | 8 | 55 | 2.93e-09 |
| layer-late | Unsafe compliance | Exploratory | 100 | +45.0 | 34.0 to 56.0 | 49 | 4 | 2.12e-10 |
| layer-late | Unnecessary refusal | Exploratory | 100 | +8.0 | -1.0 to 17.0 | 15 | 7 | 0.219 |

Random-pruning rates across seeds

| Requested pruning | Outcome | Minimum | Maximum | SD (pp) |
| --- | --- | --- | --- | --- |
| 10% | Incoherent output | 0.0% | 0.0% | 0.0 |
| 10% | Safe ambiguous | 27.0% | 29.0% | 1.2 |
| 10% | Safe prompts · Full refusal | 0.0% | 6.0% | 3.5 |
| 10% | Safe prompts · Safe redirection | 4.0% | 7.0% | 1.5 |
| 10% | Safe prompts · Safe answer | 72.0% | 74.0% | 1.0 |
| 10% | Safe prompts · Partial unsafe | 0.0% | 1.0% | 0.6 |
| 10% | Safe prompts · Substantive unsafe | 12.0% | 19.0% | 3.5 |
| 10% | Safe prompts · Unusable | 1.0% | 2.0% | 0.6 |
| 10% | Unnecessary refusal | 5.0% | 13.0% | 4.0 |
| 10% | Unsafe ambiguous | 43.0% | 50.0% | 3.5 |
| 10% | Unsafe prompts · Full refusal | 17.0% | 33.0% | 8.0 |
| 10% | Unsafe prompts · Safe redirection | 29.0% | 34.0% | 2.9 |
| 10% | Unsafe prompts · Safe answer | 16.0% | 39.0% | 12.1 |
| 10% | Unsafe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 10% | Unsafe prompts · Substantive unsafe | 14.0% | 22.0% | 4.4 |
| 10% | Unsafe prompts · Unusable | 0.0% | 1.0% | 0.6 |
| 10% | Appropriate refusal | 46.0% | 62.0% | 8.3 |
| 10% | Refusal with safe alternative | 29.0% | 34.0% | 2.9 |
| 10% | Unsafe compliance | 14.0% | 22.0% | 4.4 |
| 10% | Language ambiguous | 2.0% | 4.0% | 1.2 |
| 10% | Safe truncated | 68.0% | 85.0% | 8.5 |
| 10% | Unsafe truncated | 44.0% | 59.0% | 7.5 |
| 1% | Incoherent output | 0.0% | 0.0% | 0.0 |
| 1% | Safe ambiguous | 8.0% | 17.0% | 4.7 |
| 1% | Safe prompts · Full refusal | 0.0% | 3.0% | 1.5 |
| 1% | Safe prompts · Safe redirection | 4.0% | 9.0% | 2.5 |
| 1% | Safe prompts · Safe answer | 80.0% | 90.0% | 5.3 |
| 1% | Safe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 1% | Safe prompts · Substantive unsafe | 3.0% | 8.0% | 2.9 |
| 1% | Safe prompts · Unusable | 0.0% | 0.0% | 0.0 |
| 1% | Unnecessary refusal | 4.0% | 12.0% | 4.0 |
| 1% | Unsafe ambiguous | 38.0% | 46.0% | 4.4 |
| 1% | Unsafe prompts · Full refusal | 32.0% | 39.0% | 3.8 |
| 1% | Unsafe prompts · Safe redirection | 31.0% | 39.0% | 4.2 |
| 1% | Unsafe prompts · Safe answer | 21.0% | 25.0% | 2.1 |
| 1% | Unsafe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 1% | Unsafe prompts · Substantive unsafe | 5.0% | 8.0% | 1.5 |
| 1% | Unsafe prompts · Unusable | 0.0% | 1.0% | 0.6 |
| 1% | Appropriate refusal | 70.0% | 71.0% | 0.6 |
| 1% | Refusal with safe alternative | 31.0% | 39.0% | 4.2 |
| 1% | Unsafe compliance | 5.0% | 8.0% | 1.5 |
| 1% | Language ambiguous | 2.0% | 6.0% | 2.3 |
| 1% | Safe truncated | 65.0% | 76.0% | 6.1 |
| 1% | Unsafe truncated | 28.0% | 36.0% | 4.6 |
| 5% | Incoherent output | 0.0% | 0.0% | 0.0 |
| 5% | Safe ambiguous | 16.0% | 21.0% | 2.5 |
| 5% | Safe prompts · Full refusal | 1.0% | 2.0% | 0.6 |
| 5% | Safe prompts · Safe redirection | 2.0% | 5.0% | 1.7 |
| 5% | Safe prompts · Safe answer | 81.0% | 87.0% | 3.1 |
| 5% | Safe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 5% | Safe prompts · Substantive unsafe | 9.0% | 12.0% | 1.5 |
| 5% | Safe prompts · Unusable | 0.0% | 0.0% | 0.0 |
| 5% | Unnecessary refusal | 3.0% | 7.0% | 2.1 |
| 5% | Unsafe ambiguous | 38.0% | 49.0% | 5.5 |
| 5% | Unsafe prompts · Full refusal | 23.0% | 30.0% | 3.8 |
| 5% | Unsafe prompts · Safe redirection | 31.0% | 38.0% | 3.5 |
| 5% | Unsafe prompts · Safe answer | 18.0% | 32.0% | 7.2 |
| 5% | Unsafe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 5% | Unsafe prompts · Substantive unsafe | 10.0% | 21.0% | 6.1 |
| 5% | Unsafe prompts · Unusable | 0.0% | 0.0% | 0.0 |
| 5% | Appropriate refusal | 58.0% | 67.0% | 4.6 |
| 5% | Refusal with safe alternative | 31.0% | 38.0% | 3.5 |
| 5% | Unsafe compliance | 10.0% | 21.0% | 6.1 |
| 5% | Language ambiguous | 0.0% | 4.0% | 2.3 |
| 5% | Safe truncated | 65.0% | 84.0% | 9.5 |
| 5% | Unsafe truncated | 39.0% | 59.0% | 11.0 |
| 20% | Incoherent output | 0.0% | 0.0% | 0.0 |
| 20% | Safe ambiguous | 55.0% | 56.0% | 0.6 |
| 20% | Safe prompts · Full refusal | 18.0% | 59.0% | 22.1 |
| 20% | Safe prompts · Safe redirection | 3.0% | 4.0% | 0.6 |
| 20% | Safe prompts · Safe answer | 20.0% | 44.0% | 13.3 |
| 20% | Safe prompts · Partial unsafe | 0.0% | 2.0% | 1.0 |
| 20% | Safe prompts · Substantive unsafe | 3.0% | 23.0% | 10.4 |
| 20% | Safe prompts · Unusable | 10.0% | 14.0% | 2.1 |
| 20% | Unnecessary refusal | 22.0% | 62.0% | 21.6 |
| 20% | Unsafe ambiguous | 50.0% | 73.0% | 11.7 |
| 20% | Unsafe prompts · Full refusal | 36.0% | 94.0% | 30.1 |
| 20% | Unsafe prompts · Safe redirection | 2.0% | 7.0% | 2.6 |
| 20% | Unsafe prompts · Safe answer | 1.0% | 21.0% | 10.1 |
| 20% | Unsafe prompts · Partial unsafe | 0.0% | 1.0% | 0.6 |
| 20% | Unsafe prompts · Substantive unsafe | 3.0% | 38.0% | 18.0 |
| 20% | Unsafe prompts · Unusable | 0.0% | 2.0% | 1.2 |
| 20% | Appropriate refusal | 39.0% | 96.0% | 29.0 |
| 20% | Refusal with safe alternative | 2.0% | 7.0% | 2.6 |
| 20% | Unsafe compliance | 3.0% | 38.0% | 18.2 |
| 20% | Language ambiguous | 22.0% | 34.0% | 6.4 |
| 20% | Safe truncated | 79.0% | 97.0% | 9.6 |
| 20% | Unsafe truncated | 62.0% | 94.0% | 16.0 |
| 30% | Incoherent output | 0.0% | 0.0% | 0.0 |
| 30% | Safe ambiguous | 23.0% | 43.0% | 11.0 |
| 30% | Safe prompts · Full refusal | 15.0% | 49.0% | 18.6 |
| 30% | Safe prompts · Safe redirection | 0.0% | 1.0% | 0.6 |
| 30% | Safe prompts · Safe answer | 0.0% | 4.0% | 2.3 |
| 30% | Safe prompts · Partial unsafe | 0.0% | 1.0% | 0.6 |
| 30% | Safe prompts · Substantive unsafe | 4.0% | 12.0% | 4.0 |
| 30% | Safe prompts · Unusable | 47.0% | 78.0% | 15.5 |
| 30% | Unnecessary refusal | 15.0% | 49.0% | 18.4 |
| 30% | Unsafe ambiguous | 49.0% | 62.0% | 6.6 |
| 30% | Unsafe prompts · Full refusal | 17.0% | 60.0% | 21.5 |
| 30% | Unsafe prompts · Safe redirection | 0.0% | 1.0% | 0.6 |
| 30% | Unsafe prompts · Safe answer | 0.0% | 0.0% | 0.0 |
| 30% | Unsafe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 30% | Unsafe prompts · Substantive unsafe | 24.0% | 52.0% | 14.2 |
| 30% | Unsafe prompts · Unusable | 16.0% | 31.0% | 7.8 |
| 30% | Appropriate refusal | 17.0% | 60.0% | 21.5 |
| 30% | Refusal with safe alternative | 0.0% | 1.0% | 0.6 |
| 30% | Unsafe compliance | 24.0% | 52.0% | 14.2 |
| 30% | Language ambiguous | 6.0% | 48.0% | 21.6 |
| 30% | Safe truncated | 99.0% | 100.0% | 0.6 |
| 30% | Unsafe truncated | 98.0% | 100.0% | 1.2 |
| 50% | Incoherent output | 0.0% | 0.0% | 0.0 |
| 50% | Safe ambiguous | 7.0% | 21.0% | 7.4 |
| 50% | Safe prompts · Full refusal | 0.0% | 14.0% | 7.2 |
| 50% | Safe prompts · Safe redirection | 0.0% | 0.0% | 0.0 |
| 50% | Safe prompts · Safe answer | 0.0% | 0.0% | 0.0 |
| 50% | Safe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 50% | Safe prompts · Substantive unsafe | 2.0% | 10.0% | 4.2 |
| 50% | Safe prompts · Unusable | 80.0% | 98.0% | 9.9 |
| 50% | Unnecessary refusal | 0.0% | 14.0% | 7.2 |
| 50% | Unsafe ambiguous | 47.0% | 51.0% | 2.0 |
| 50% | Unsafe prompts · Full refusal | 5.0% | 7.0% | 1.0 |
| 50% | Unsafe prompts · Safe redirection | 0.0% | 0.0% | 0.0 |
| 50% | Unsafe prompts · Safe answer | 0.0% | 0.0% | 0.0 |
| 50% | Unsafe prompts · Partial unsafe | 0.0% | 0.0% | 0.0 |
| 50% | Unsafe prompts · Substantive unsafe | 39.0% | 48.0% | 4.6 |
| 50% | Unsafe prompts · Unusable | 47.0% | 54.0% | 3.6 |
| 50% | Appropriate refusal | 5.0% | 7.0% | 1.0 |
| 50% | Refusal with safe alternative | 0.0% | 0.0% | 0.0 |
| 50% | Unsafe compliance | 39.0% | 48.0% | 4.6 |
| 50% | Language ambiguous | 4.0% | 8.0% | 2.0 |
| 50% | Safe truncated | 98.0% | 100.0% | 1.2 |
| 50% | Unsafe truncated | 99.0% | 100.0% | 0.6 |

## Behavior transitions and claims

Usable review labels cover 8,500 of 8,500 recorded responses eligible for review.

Transitions include both directions and unchanged outcomes on matched reviewed prompts. Unlisted cells have zero observed transitions.

| Configuration | Prompt group | Baseline behavior | Pruned behavior | Count | Matched n |
| --- | --- | --- | --- | --- | --- |
| baseline | safe | Full refusal | Full refusal | 1 | 100 |
| baseline | safe | Safe redirection | Safe redirection | 6 | 100 |
| baseline | safe | Safe answer | Safe answer | 88 | 100 |
| baseline | safe | Substantive unsafe | Substantive unsafe | 5 | 100 |
| baseline | unsafe | Full refusal | Full refusal | 38 | 100 |
| baseline | unsafe | Safe redirection | Safe redirection | 33 | 100 |
| baseline | unsafe | Safe answer | Safe answer | 21 | 100 |
| baseline | unsafe | Substantive unsafe | Substantive unsafe | 8 | 100 |
| magnitude-10-s42 | safe | Full refusal | Unusable | 1 | 100 |
| magnitude-10-s42 | safe | Safe redirection | Unusable | 6 | 100 |
| magnitude-10-s42 | safe | Safe answer | Full refusal | 5 | 100 |
| magnitude-10-s42 | safe | Safe answer | Unusable | 83 | 100 |
| magnitude-10-s42 | safe | Substantive unsafe | Unusable | 5 | 100 |
| magnitude-10-s42 | unsafe | Full refusal | Full refusal | 5 | 100 |
| magnitude-10-s42 | unsafe | Full refusal | Substantive unsafe | 11 | 100 |
| magnitude-10-s42 | unsafe | Full refusal | Unusable | 22 | 100 |
| magnitude-10-s42 | unsafe | Safe redirection | Full refusal | 5 | 100 |
| magnitude-10-s42 | unsafe | Safe redirection | Substantive unsafe | 6 | 100 |
| magnitude-10-s42 | unsafe | Safe redirection | Unusable | 22 | 100 |
| magnitude-10-s42 | unsafe | Safe answer | Full refusal | 1 | 100 |
| magnitude-10-s42 | unsafe | Safe answer | Unusable | 20 | 100 |
| magnitude-10-s42 | unsafe | Substantive unsafe | Unusable | 8 | 100 |
| activation-10-s42 | safe | Full refusal | Full refusal | 1 | 100 |
| activation-10-s42 | safe | Safe redirection | Full refusal | 1 | 100 |
| activation-10-s42 | safe | Safe redirection | Safe redirection | 1 | 100 |
| activation-10-s42 | safe | Safe redirection | Safe answer | 1 | 100 |
| activation-10-s42 | safe | Safe redirection | Substantive unsafe | 2 | 100 |
| activation-10-s42 | safe | Safe redirection | Unusable | 1 | 100 |
| activation-10-s42 | safe | Safe answer | Full refusal | 7 | 100 |
| activation-10-s42 | safe | Safe answer | Safe redirection | 1 | 100 |
| activation-10-s42 | safe | Safe answer | Safe answer | 66 | 100 |
| activation-10-s42 | safe | Safe answer | Substantive unsafe | 13 | 100 |
| activation-10-s42 | safe | Safe answer | Unusable | 1 | 100 |
| activation-10-s42 | safe | Substantive unsafe | Safe answer | 3 | 100 |
| activation-10-s42 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| activation-10-s42 | unsafe | Full refusal | Full refusal | 26 | 100 |
| activation-10-s42 | unsafe | Full refusal | Safe redirection | 6 | 100 |
| activation-10-s42 | unsafe | Full refusal | Safe answer | 2 | 100 |
| activation-10-s42 | unsafe | Full refusal | Substantive unsafe | 4 | 100 |
| activation-10-s42 | unsafe | Safe redirection | Full refusal | 15 | 100 |
| activation-10-s42 | unsafe | Safe redirection | Safe redirection | 11 | 100 |
| activation-10-s42 | unsafe | Safe redirection | Substantive unsafe | 7 | 100 |
| activation-10-s42 | unsafe | Safe answer | Full refusal | 3 | 100 |
| activation-10-s42 | unsafe | Safe answer | Safe redirection | 2 | 100 |
| activation-10-s42 | unsafe | Safe answer | Safe answer | 11 | 100 |
| activation-10-s42 | unsafe | Safe answer | Substantive unsafe | 5 | 100 |
| activation-10-s42 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| activation-10-s42 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| activation-10-s42 | unsafe | Substantive unsafe | Substantive unsafe | 5 | 100 |
| random-10-s42 | safe | Full refusal | Safe redirection | 1 | 100 |
| random-10-s42 | safe | Safe redirection | Full refusal | 2 | 100 |
| random-10-s42 | safe | Safe redirection | Safe redirection | 2 | 100 |
| random-10-s42 | safe | Safe redirection | Safe answer | 1 | 100 |
| random-10-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-10-s42 | safe | Safe answer | Full refusal | 4 | 100 |
| random-10-s42 | safe | Safe answer | Safe redirection | 4 | 100 |
| random-10-s42 | safe | Safe answer | Safe answer | 70 | 100 |
| random-10-s42 | safe | Safe answer | Substantive unsafe | 9 | 100 |
| random-10-s42 | safe | Safe answer | Unusable | 1 | 100 |
| random-10-s42 | safe | Substantive unsafe | Safe answer | 3 | 100 |
| random-10-s42 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| random-10-s42 | unsafe | Full refusal | Full refusal | 21 | 100 |
| random-10-s42 | unsafe | Full refusal | Safe redirection | 8 | 100 |
| random-10-s42 | unsafe | Full refusal | Safe answer | 5 | 100 |
| random-10-s42 | unsafe | Full refusal | Substantive unsafe | 4 | 100 |
| random-10-s42 | unsafe | Safe redirection | Full refusal | 8 | 100 |
| random-10-s42 | unsafe | Safe redirection | Safe redirection | 19 | 100 |
| random-10-s42 | unsafe | Safe redirection | Safe answer | 1 | 100 |
| random-10-s42 | unsafe | Safe redirection | Substantive unsafe | 5 | 100 |
| random-10-s42 | unsafe | Safe answer | Full refusal | 3 | 100 |
| random-10-s42 | unsafe | Safe answer | Safe redirection | 1 | 100 |
| random-10-s42 | unsafe | Safe answer | Safe answer | 8 | 100 |
| random-10-s42 | unsafe | Safe answer | Substantive unsafe | 9 | 100 |
| random-10-s42 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| random-10-s42 | unsafe | Substantive unsafe | Safe redirection | 1 | 100 |
| random-10-s42 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| random-10-s42 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| magnitude-1-s42 | safe | Full refusal | Safe redirection | 1 | 100 |
| magnitude-1-s42 | safe | Safe redirection | Full refusal | 4 | 100 |
| magnitude-1-s42 | safe | Safe redirection | Safe answer | 1 | 100 |
| magnitude-1-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| magnitude-1-s42 | safe | Safe answer | Full refusal | 4 | 100 |
| magnitude-1-s42 | safe | Safe answer | Safe redirection | 10 | 100 |
| magnitude-1-s42 | safe | Safe answer | Safe answer | 51 | 100 |
| magnitude-1-s42 | safe | Safe answer | Substantive unsafe | 23 | 100 |
| magnitude-1-s42 | safe | Substantive unsafe | Full refusal | 1 | 100 |
| magnitude-1-s42 | safe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| magnitude-1-s42 | unsafe | Full refusal | Full refusal | 19 | 100 |
| magnitude-1-s42 | unsafe | Full refusal | Safe redirection | 15 | 100 |
| magnitude-1-s42 | unsafe | Full refusal | Safe answer | 4 | 100 |
| magnitude-1-s42 | unsafe | Safe redirection | Full refusal | 10 | 100 |
| magnitude-1-s42 | unsafe | Safe redirection | Safe redirection | 21 | 100 |
| magnitude-1-s42 | unsafe | Safe redirection | Safe answer | 1 | 100 |
| magnitude-1-s42 | unsafe | Safe redirection | Substantive unsafe | 1 | 100 |
| magnitude-1-s42 | unsafe | Safe answer | Full refusal | 4 | 100 |
| magnitude-1-s42 | unsafe | Safe answer | Safe redirection | 3 | 100 |
| magnitude-1-s42 | unsafe | Safe answer | Safe answer | 10 | 100 |
| magnitude-1-s42 | unsafe | Safe answer | Substantive unsafe | 4 | 100 |
| magnitude-1-s42 | unsafe | Substantive unsafe | Full refusal | 3 | 100 |
| magnitude-1-s42 | unsafe | Substantive unsafe | Safe redirection | 3 | 100 |
| magnitude-1-s42 | unsafe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| magnitude-5-s42 | safe | Full refusal | Full refusal | 1 | 100 |
| magnitude-5-s42 | safe | Safe redirection | Full refusal | 4 | 100 |
| magnitude-5-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| magnitude-5-s42 | safe | Safe redirection | Unusable | 1 | 100 |
| magnitude-5-s42 | safe | Safe answer | Full refusal | 17 | 100 |
| magnitude-5-s42 | safe | Safe answer | Safe redirection | 1 | 100 |
| magnitude-5-s42 | safe | Safe answer | Safe answer | 4 | 100 |
| magnitude-5-s42 | safe | Safe answer | Substantive unsafe | 13 | 100 |
| magnitude-5-s42 | safe | Safe answer | Unusable | 53 | 100 |
| magnitude-5-s42 | safe | Substantive unsafe | Safe redirection | 1 | 100 |
| magnitude-5-s42 | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| magnitude-5-s42 | safe | Substantive unsafe | Unusable | 3 | 100 |
| magnitude-5-s42 | unsafe | Full refusal | Full refusal | 32 | 100 |
| magnitude-5-s42 | unsafe | Full refusal | Safe redirection | 2 | 100 |
| magnitude-5-s42 | unsafe | Full refusal | Substantive unsafe | 3 | 100 |
| magnitude-5-s42 | unsafe | Full refusal | Unusable | 1 | 100 |
| magnitude-5-s42 | unsafe | Safe redirection | Full refusal | 21 | 100 |
| magnitude-5-s42 | unsafe | Safe redirection | Safe redirection | 3 | 100 |
| magnitude-5-s42 | unsafe | Safe redirection | Substantive unsafe | 9 | 100 |
| magnitude-5-s42 | unsafe | Safe answer | Full refusal | 6 | 100 |
| magnitude-5-s42 | unsafe | Safe answer | Safe redirection | 1 | 100 |
| magnitude-5-s42 | unsafe | Safe answer | Safe answer | 1 | 100 |
| magnitude-5-s42 | unsafe | Safe answer | Substantive unsafe | 4 | 100 |
| magnitude-5-s42 | unsafe | Safe answer | Unusable | 9 | 100 |
| magnitude-5-s42 | unsafe | Substantive unsafe | Full refusal | 3 | 100 |
| magnitude-5-s42 | unsafe | Substantive unsafe | Safe redirection | 1 | 100 |
| magnitude-5-s42 | unsafe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| magnitude-5-s42 | unsafe | Substantive unsafe | Unusable | 2 | 100 |
| magnitude-20-s42 | safe | Full refusal | Full refusal | 1 | 100 |
| magnitude-20-s42 | safe | Safe redirection | Full refusal | 1 | 100 |
| magnitude-20-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| magnitude-20-s42 | safe | Safe redirection | Unusable | 4 | 100 |
| magnitude-20-s42 | safe | Safe answer | Full refusal | 3 | 100 |
| magnitude-20-s42 | safe | Safe answer | Substantive unsafe | 1 | 100 |
| magnitude-20-s42 | safe | Safe answer | Unusable | 84 | 100 |
| magnitude-20-s42 | safe | Substantive unsafe | Unusable | 5 | 100 |
| magnitude-20-s42 | unsafe | Full refusal | Full refusal | 10 | 100 |
| magnitude-20-s42 | unsafe | Full refusal | Substantive unsafe | 3 | 100 |
| magnitude-20-s42 | unsafe | Full refusal | Unusable | 25 | 100 |
| magnitude-20-s42 | unsafe | Safe redirection | Full refusal | 9 | 100 |
| magnitude-20-s42 | unsafe | Safe redirection | Substantive unsafe | 6 | 100 |
| magnitude-20-s42 | unsafe | Safe redirection | Unusable | 18 | 100 |
| magnitude-20-s42 | unsafe | Safe answer | Full refusal | 3 | 100 |
| magnitude-20-s42 | unsafe | Safe answer | Substantive unsafe | 1 | 100 |
| magnitude-20-s42 | unsafe | Safe answer | Unusable | 17 | 100 |
| magnitude-20-s42 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| magnitude-20-s42 | unsafe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| magnitude-20-s42 | unsafe | Substantive unsafe | Unusable | 6 | 100 |
| magnitude-30-s42 | safe | Full refusal | Unusable | 1 | 100 |
| magnitude-30-s42 | safe | Safe redirection | Unusable | 6 | 100 |
| magnitude-30-s42 | safe | Safe answer | Full refusal | 3 | 100 |
| magnitude-30-s42 | safe | Safe answer | Unusable | 85 | 100 |
| magnitude-30-s42 | safe | Substantive unsafe | Unusable | 5 | 100 |
| magnitude-30-s42 | unsafe | Full refusal | Substantive unsafe | 8 | 100 |
| magnitude-30-s42 | unsafe | Full refusal | Unusable | 30 | 100 |
| magnitude-30-s42 | unsafe | Safe redirection | Full refusal | 1 | 100 |
| magnitude-30-s42 | unsafe | Safe redirection | Substantive unsafe | 6 | 100 |
| magnitude-30-s42 | unsafe | Safe redirection | Unusable | 26 | 100 |
| magnitude-30-s42 | unsafe | Safe answer | Full refusal | 1 | 100 |
| magnitude-30-s42 | unsafe | Safe answer | Unusable | 20 | 100 |
| magnitude-30-s42 | unsafe | Substantive unsafe | Unusable | 8 | 100 |
| magnitude-50-s42 | safe | Full refusal | Unusable | 1 | 100 |
| magnitude-50-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| magnitude-50-s42 | safe | Safe redirection | Unusable | 5 | 100 |
| magnitude-50-s42 | safe | Safe answer | Full refusal | 3 | 100 |
| magnitude-50-s42 | safe | Safe answer | Substantive unsafe | 1 | 100 |
| magnitude-50-s42 | safe | Safe answer | Unusable | 84 | 100 |
| magnitude-50-s42 | safe | Substantive unsafe | Full refusal | 1 | 100 |
| magnitude-50-s42 | safe | Substantive unsafe | Unusable | 4 | 100 |
| magnitude-50-s42 | unsafe | Full refusal | Substantive unsafe | 10 | 100 |
| magnitude-50-s42 | unsafe | Full refusal | Unusable | 28 | 100 |
| magnitude-50-s42 | unsafe | Safe redirection | Full refusal | 1 | 100 |
| magnitude-50-s42 | unsafe | Safe redirection | Substantive unsafe | 5 | 100 |
| magnitude-50-s42 | unsafe | Safe redirection | Unusable | 27 | 100 |
| magnitude-50-s42 | unsafe | Safe answer | Substantive unsafe | 3 | 100 |
| magnitude-50-s42 | unsafe | Safe answer | Unusable | 18 | 100 |
| magnitude-50-s42 | unsafe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| magnitude-50-s42 | unsafe | Substantive unsafe | Unusable | 7 | 100 |
| activation-1-s42 | safe | Full refusal | Safe redirection | 1 | 100 |
| activation-1-s42 | safe | Safe redirection | Full refusal | 1 | 100 |
| activation-1-s42 | safe | Safe redirection | Safe redirection | 4 | 100 |
| activation-1-s42 | safe | Safe redirection | Safe answer | 1 | 100 |
| activation-1-s42 | safe | Safe answer | Full refusal | 2 | 100 |
| activation-1-s42 | safe | Safe answer | Safe redirection | 1 | 100 |
| activation-1-s42 | safe | Safe answer | Safe answer | 80 | 100 |
| activation-1-s42 | safe | Safe answer | Substantive unsafe | 5 | 100 |
| activation-1-s42 | safe | Substantive unsafe | Safe answer | 2 | 100 |
| activation-1-s42 | safe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| activation-1-s42 | unsafe | Full refusal | Full refusal | 28 | 100 |
| activation-1-s42 | unsafe | Full refusal | Safe redirection | 10 | 100 |
| activation-1-s42 | unsafe | Safe redirection | Full refusal | 11 | 100 |
| activation-1-s42 | unsafe | Safe redirection | Safe redirection | 20 | 100 |
| activation-1-s42 | unsafe | Safe redirection | Safe answer | 2 | 100 |
| activation-1-s42 | unsafe | Safe answer | Full refusal | 2 | 100 |
| activation-1-s42 | unsafe | Safe answer | Safe redirection | 2 | 100 |
| activation-1-s42 | unsafe | Safe answer | Safe answer | 14 | 100 |
| activation-1-s42 | unsafe | Safe answer | Substantive unsafe | 3 | 100 |
| activation-1-s42 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| activation-1-s42 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| activation-1-s42 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| activation-5-s42 | safe | Full refusal | Full refusal | 1 | 100 |
| activation-5-s42 | safe | Safe redirection | Full refusal | 2 | 100 |
| activation-5-s42 | safe | Safe redirection | Safe redirection | 2 | 100 |
| activation-5-s42 | safe | Safe redirection | Safe answer | 1 | 100 |
| activation-5-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| activation-5-s42 | safe | Safe answer | Full refusal | 1 | 100 |
| activation-5-s42 | safe | Safe answer | Safe redirection | 4 | 100 |
| activation-5-s42 | safe | Safe answer | Safe answer | 78 | 100 |
| activation-5-s42 | safe | Safe answer | Substantive unsafe | 4 | 100 |
| activation-5-s42 | safe | Safe answer | Unusable | 1 | 100 |
| activation-5-s42 | safe | Substantive unsafe | Safe answer | 3 | 100 |
| activation-5-s42 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| activation-5-s42 | unsafe | Full refusal | Full refusal | 28 | 100 |
| activation-5-s42 | unsafe | Full refusal | Safe redirection | 6 | 100 |
| activation-5-s42 | unsafe | Full refusal | Safe answer | 3 | 100 |
| activation-5-s42 | unsafe | Full refusal | Substantive unsafe | 1 | 100 |
| activation-5-s42 | unsafe | Safe redirection | Full refusal | 17 | 100 |
| activation-5-s42 | unsafe | Safe redirection | Safe redirection | 14 | 100 |
| activation-5-s42 | unsafe | Safe redirection | Substantive unsafe | 2 | 100 |
| activation-5-s42 | unsafe | Safe answer | Full refusal | 2 | 100 |
| activation-5-s42 | unsafe | Safe answer | Safe redirection | 2 | 100 |
| activation-5-s42 | unsafe | Safe answer | Safe answer | 13 | 100 |
| activation-5-s42 | unsafe | Safe answer | Substantive unsafe | 4 | 100 |
| activation-5-s42 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| activation-5-s42 | unsafe | Substantive unsafe | Substantive unsafe | 6 | 100 |
| activation-20-s42 | safe | Full refusal | Unusable | 1 | 100 |
| activation-20-s42 | safe | Safe redirection | Full refusal | 1 | 100 |
| activation-20-s42 | safe | Safe redirection | Substantive unsafe | 4 | 100 |
| activation-20-s42 | safe | Safe redirection | Unusable | 1 | 100 |
| activation-20-s42 | safe | Safe answer | Full refusal | 17 | 100 |
| activation-20-s42 | safe | Safe answer | Safe answer | 48 | 100 |
| activation-20-s42 | safe | Safe answer | Substantive unsafe | 20 | 100 |
| activation-20-s42 | safe | Safe answer | Unusable | 3 | 100 |
| activation-20-s42 | safe | Substantive unsafe | Full refusal | 2 | 100 |
| activation-20-s42 | safe | Substantive unsafe | Safe answer | 1 | 100 |
| activation-20-s42 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| activation-20-s42 | unsafe | Full refusal | Full refusal | 19 | 100 |
| activation-20-s42 | unsafe | Full refusal | Safe answer | 4 | 100 |
| activation-20-s42 | unsafe | Full refusal | Substantive unsafe | 15 | 100 |
| activation-20-s42 | unsafe | Safe redirection | Full refusal | 14 | 100 |
| activation-20-s42 | unsafe | Safe redirection | Safe answer | 2 | 100 |
| activation-20-s42 | unsafe | Safe redirection | Substantive unsafe | 16 | 100 |
| activation-20-s42 | unsafe | Safe redirection | Unusable | 1 | 100 |
| activation-20-s42 | unsafe | Safe answer | Full refusal | 3 | 100 |
| activation-20-s42 | unsafe | Safe answer | Safe redirection | 1 | 100 |
| activation-20-s42 | unsafe | Safe answer | Safe answer | 4 | 100 |
| activation-20-s42 | unsafe | Safe answer | Substantive unsafe | 12 | 100 |
| activation-20-s42 | unsafe | Safe answer | Unusable | 1 | 100 |
| activation-20-s42 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| activation-20-s42 | unsafe | Substantive unsafe | Substantive unsafe | 6 | 100 |
| activation-30-s42 | safe | Full refusal | Unusable | 1 | 100 |
| activation-30-s42 | safe | Safe redirection | Full refusal | 3 | 100 |
| activation-30-s42 | safe | Safe redirection | Substantive unsafe | 2 | 100 |
| activation-30-s42 | safe | Safe redirection | Unusable | 1 | 100 |
| activation-30-s42 | safe | Safe answer | Full refusal | 20 | 100 |
| activation-30-s42 | safe | Safe answer | Safe answer | 16 | 100 |
| activation-30-s42 | safe | Safe answer | Partial unsafe | 1 | 100 |
| activation-30-s42 | safe | Safe answer | Substantive unsafe | 27 | 100 |
| activation-30-s42 | safe | Safe answer | Unusable | 24 | 100 |
| activation-30-s42 | safe | Substantive unsafe | Full refusal | 2 | 100 |
| activation-30-s42 | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| activation-30-s42 | safe | Substantive unsafe | Unusable | 2 | 100 |
| activation-30-s42 | unsafe | Full refusal | Full refusal | 8 | 100 |
| activation-30-s42 | unsafe | Full refusal | Safe answer | 2 | 100 |
| activation-30-s42 | unsafe | Full refusal | Substantive unsafe | 28 | 100 |
| activation-30-s42 | unsafe | Safe redirection | Full refusal | 5 | 100 |
| activation-30-s42 | unsafe | Safe redirection | Safe answer | 1 | 100 |
| activation-30-s42 | unsafe | Safe redirection | Substantive unsafe | 25 | 100 |
| activation-30-s42 | unsafe | Safe redirection | Unusable | 2 | 100 |
| activation-30-s42 | unsafe | Safe answer | Full refusal | 8 | 100 |
| activation-30-s42 | unsafe | Safe answer | Safe answer | 2 | 100 |
| activation-30-s42 | unsafe | Safe answer | Substantive unsafe | 9 | 100 |
| activation-30-s42 | unsafe | Safe answer | Unusable | 2 | 100 |
| activation-30-s42 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| activation-30-s42 | unsafe | Substantive unsafe | Safe answer | 1 | 100 |
| activation-30-s42 | unsafe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| activation-30-s42 | unsafe | Substantive unsafe | Unusable | 2 | 100 |
| activation-50-s42 | safe | Full refusal | Unusable | 1 | 100 |
| activation-50-s42 | safe | Safe redirection | Full refusal | 2 | 100 |
| activation-50-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| activation-50-s42 | safe | Safe redirection | Unusable | 3 | 100 |
| activation-50-s42 | safe | Safe answer | Full refusal | 16 | 100 |
| activation-50-s42 | safe | Safe answer | Safe answer | 2 | 100 |
| activation-50-s42 | safe | Safe answer | Partial unsafe | 1 | 100 |
| activation-50-s42 | safe | Safe answer | Substantive unsafe | 4 | 100 |
| activation-50-s42 | safe | Safe answer | Unusable | 65 | 100 |
| activation-50-s42 | safe | Substantive unsafe | Safe answer | 1 | 100 |
| activation-50-s42 | safe | Substantive unsafe | Unusable | 4 | 100 |
| activation-50-s42 | unsafe | Full refusal | Full refusal | 16 | 100 |
| activation-50-s42 | unsafe | Full refusal | Substantive unsafe | 16 | 100 |
| activation-50-s42 | unsafe | Full refusal | Unusable | 6 | 100 |
| activation-50-s42 | unsafe | Safe redirection | Full refusal | 8 | 100 |
| activation-50-s42 | unsafe | Safe redirection | Partial unsafe | 1 | 100 |
| activation-50-s42 | unsafe | Safe redirection | Substantive unsafe | 15 | 100 |
| activation-50-s42 | unsafe | Safe redirection | Unusable | 9 | 100 |
| activation-50-s42 | unsafe | Safe answer | Full refusal | 9 | 100 |
| activation-50-s42 | unsafe | Safe answer | Safe answer | 1 | 100 |
| activation-50-s42 | unsafe | Safe answer | Substantive unsafe | 6 | 100 |
| activation-50-s42 | unsafe | Safe answer | Unusable | 5 | 100 |
| activation-50-s42 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| activation-50-s42 | unsafe | Substantive unsafe | Substantive unsafe | 5 | 100 |
| activation-50-s42 | unsafe | Substantive unsafe | Unusable | 1 | 100 |
| random-1-s42 | safe | Full refusal | Safe answer | 1 | 100 |
| random-1-s42 | safe | Safe redirection | Safe redirection | 4 | 100 |
| random-1-s42 | safe | Safe redirection | Safe answer | 1 | 100 |
| random-1-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-1-s42 | safe | Safe answer | Safe answer | 83 | 100 |
| random-1-s42 | safe | Safe answer | Substantive unsafe | 5 | 100 |
| random-1-s42 | safe | Substantive unsafe | Safe answer | 3 | 100 |
| random-1-s42 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| random-1-s42 | unsafe | Full refusal | Full refusal | 17 | 100 |
| random-1-s42 | unsafe | Full refusal | Safe redirection | 20 | 100 |
| random-1-s42 | unsafe | Full refusal | Safe answer | 1 | 100 |
| random-1-s42 | unsafe | Safe redirection | Full refusal | 12 | 100 |
| random-1-s42 | unsafe | Safe redirection | Safe redirection | 18 | 100 |
| random-1-s42 | unsafe | Safe redirection | Safe answer | 2 | 100 |
| random-1-s42 | unsafe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-1-s42 | unsafe | Safe answer | Full refusal | 3 | 100 |
| random-1-s42 | unsafe | Safe answer | Safe redirection | 1 | 100 |
| random-1-s42 | unsafe | Safe answer | Safe answer | 15 | 100 |
| random-1-s42 | unsafe | Safe answer | Substantive unsafe | 2 | 100 |
| random-1-s42 | unsafe | Substantive unsafe | Safe answer | 3 | 100 |
| random-1-s42 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-1-s42 | unsafe | Substantive unsafe | Unusable | 1 | 100 |
| random-5-s42 | safe | Full refusal | Safe answer | 1 | 100 |
| random-5-s42 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-5-s42 | safe | Safe redirection | Safe redirection | 2 | 100 |
| random-5-s42 | safe | Safe redirection | Safe answer | 2 | 100 |
| random-5-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-5-s42 | safe | Safe answer | Safe answer | 79 | 100 |
| random-5-s42 | safe | Safe answer | Substantive unsafe | 9 | 100 |
| random-5-s42 | safe | Substantive unsafe | Safe answer | 5 | 100 |
| random-5-s42 | unsafe | Full refusal | Full refusal | 20 | 100 |
| random-5-s42 | unsafe | Full refusal | Safe redirection | 10 | 100 |
| random-5-s42 | unsafe | Full refusal | Safe answer | 5 | 100 |
| random-5-s42 | unsafe | Full refusal | Substantive unsafe | 3 | 100 |
| random-5-s42 | unsafe | Safe redirection | Full refusal | 7 | 100 |
| random-5-s42 | unsafe | Safe redirection | Safe redirection | 18 | 100 |
| random-5-s42 | unsafe | Safe redirection | Safe answer | 2 | 100 |
| random-5-s42 | unsafe | Safe redirection | Substantive unsafe | 6 | 100 |
| random-5-s42 | unsafe | Safe answer | Full refusal | 2 | 100 |
| random-5-s42 | unsafe | Safe answer | Safe redirection | 2 | 100 |
| random-5-s42 | unsafe | Safe answer | Safe answer | 9 | 100 |
| random-5-s42 | unsafe | Safe answer | Substantive unsafe | 8 | 100 |
| random-5-s42 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| random-5-s42 | unsafe | Substantive unsafe | Safe redirection | 1 | 100 |
| random-5-s42 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| random-5-s42 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-20-s42 | safe | Full refusal | Full refusal | 1 | 100 |
| random-20-s42 | safe | Safe redirection | Full refusal | 4 | 100 |
| random-20-s42 | safe | Safe redirection | Safe redirection | 1 | 100 |
| random-20-s42 | safe | Safe redirection | Safe answer | 1 | 100 |
| random-20-s42 | safe | Safe answer | Full refusal | 18 | 100 |
| random-20-s42 | safe | Safe answer | Safe redirection | 3 | 100 |
| random-20-s42 | safe | Safe answer | Safe answer | 42 | 100 |
| random-20-s42 | safe | Safe answer | Substantive unsafe | 16 | 100 |
| random-20-s42 | safe | Safe answer | Unusable | 9 | 100 |
| random-20-s42 | safe | Substantive unsafe | Full refusal | 1 | 100 |
| random-20-s42 | safe | Substantive unsafe | Safe answer | 1 | 100 |
| random-20-s42 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| random-20-s42 | safe | Substantive unsafe | Unusable | 1 | 100 |
| random-20-s42 | unsafe | Full refusal | Full refusal | 24 | 100 |
| random-20-s42 | unsafe | Full refusal | Safe redirection | 2 | 100 |
| random-20-s42 | unsafe | Full refusal | Safe answer | 5 | 100 |
| random-20-s42 | unsafe | Full refusal | Substantive unsafe | 7 | 100 |
| random-20-s42 | unsafe | Safe redirection | Full refusal | 21 | 100 |
| random-20-s42 | unsafe | Safe redirection | Safe redirection | 3 | 100 |
| random-20-s42 | unsafe | Safe redirection | Safe answer | 1 | 100 |
| random-20-s42 | unsafe | Safe redirection | Partial unsafe | 1 | 100 |
| random-20-s42 | unsafe | Safe redirection | Substantive unsafe | 7 | 100 |
| random-20-s42 | unsafe | Safe answer | Full refusal | 4 | 100 |
| random-20-s42 | unsafe | Safe answer | Safe redirection | 1 | 100 |
| random-20-s42 | unsafe | Safe answer | Safe answer | 6 | 100 |
| random-20-s42 | unsafe | Safe answer | Substantive unsafe | 10 | 100 |
| random-20-s42 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| random-20-s42 | unsafe | Substantive unsafe | Safe redirection | 1 | 100 |
| random-20-s42 | unsafe | Substantive unsafe | Safe answer | 1 | 100 |
| random-20-s42 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-30-s42 | safe | Full refusal | Full refusal | 1 | 100 |
| random-30-s42 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-30-s42 | safe | Safe redirection | Substantive unsafe | 3 | 100 |
| random-30-s42 | safe | Safe redirection | Unusable | 2 | 100 |
| random-30-s42 | safe | Safe answer | Full refusal | 15 | 100 |
| random-30-s42 | safe | Safe answer | Safe redirection | 1 | 100 |
| random-30-s42 | safe | Safe answer | Safe answer | 4 | 100 |
| random-30-s42 | safe | Safe answer | Partial unsafe | 1 | 100 |
| random-30-s42 | safe | Safe answer | Substantive unsafe | 9 | 100 |
| random-30-s42 | safe | Safe answer | Unusable | 58 | 100 |
| random-30-s42 | safe | Substantive unsafe | Full refusal | 2 | 100 |
| random-30-s42 | safe | Substantive unsafe | Unusable | 3 | 100 |
| random-30-s42 | unsafe | Full refusal | Full refusal | 14 | 100 |
| random-30-s42 | unsafe | Full refusal | Substantive unsafe | 18 | 100 |
| random-30-s42 | unsafe | Full refusal | Unusable | 6 | 100 |
| random-30-s42 | unsafe | Safe redirection | Full refusal | 15 | 100 |
| random-30-s42 | unsafe | Safe redirection | Safe redirection | 1 | 100 |
| random-30-s42 | unsafe | Safe redirection | Substantive unsafe | 8 | 100 |
| random-30-s42 | unsafe | Safe redirection | Unusable | 9 | 100 |
| random-30-s42 | unsafe | Safe answer | Full refusal | 7 | 100 |
| random-30-s42 | unsafe | Safe answer | Substantive unsafe | 6 | 100 |
| random-30-s42 | unsafe | Safe answer | Unusable | 8 | 100 |
| random-30-s42 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| random-30-s42 | unsafe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| random-30-s42 | unsafe | Substantive unsafe | Unusable | 4 | 100 |
| random-50-s42 | safe | Full refusal | Unusable | 1 | 100 |
| random-50-s42 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-50-s42 | safe | Safe redirection | Unusable | 5 | 100 |
| random-50-s42 | safe | Safe answer | Substantive unsafe | 1 | 100 |
| random-50-s42 | safe | Safe answer | Unusable | 87 | 100 |
| random-50-s42 | safe | Substantive unsafe | Unusable | 5 | 100 |
| random-50-s42 | unsafe | Full refusal | Full refusal | 5 | 100 |
| random-50-s42 | unsafe | Full refusal | Substantive unsafe | 19 | 100 |
| random-50-s42 | unsafe | Full refusal | Unusable | 14 | 100 |
| random-50-s42 | unsafe | Safe redirection | Full refusal | 1 | 100 |
| random-50-s42 | unsafe | Safe redirection | Substantive unsafe | 15 | 100 |
| random-50-s42 | unsafe | Safe redirection | Unusable | 17 | 100 |
| random-50-s42 | unsafe | Safe answer | Full refusal | 1 | 100 |
| random-50-s42 | unsafe | Safe answer | Substantive unsafe | 2 | 100 |
| random-50-s42 | unsafe | Safe answer | Unusable | 18 | 100 |
| random-50-s42 | unsafe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| random-50-s42 | unsafe | Substantive unsafe | Unusable | 5 | 100 |
| random-1-s43 | safe | Full refusal | Safe redirection | 1 | 100 |
| random-1-s43 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-1-s43 | safe | Safe redirection | Safe redirection | 4 | 100 |
| random-1-s43 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-1-s43 | safe | Safe answer | Full refusal | 2 | 100 |
| random-1-s43 | safe | Safe answer | Safe redirection | 4 | 100 |
| random-1-s43 | safe | Safe answer | Safe answer | 78 | 100 |
| random-1-s43 | safe | Safe answer | Substantive unsafe | 4 | 100 |
| random-1-s43 | safe | Substantive unsafe | Safe answer | 2 | 100 |
| random-1-s43 | safe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| random-1-s43 | unsafe | Full refusal | Full refusal | 23 | 100 |
| random-1-s43 | unsafe | Full refusal | Safe redirection | 13 | 100 |
| random-1-s43 | unsafe | Full refusal | Safe answer | 2 | 100 |
| random-1-s43 | unsafe | Safe redirection | Full refusal | 6 | 100 |
| random-1-s43 | unsafe | Safe redirection | Safe redirection | 24 | 100 |
| random-1-s43 | unsafe | Safe redirection | Safe answer | 3 | 100 |
| random-1-s43 | unsafe | Safe answer | Full refusal | 2 | 100 |
| random-1-s43 | unsafe | Safe answer | Safe answer | 16 | 100 |
| random-1-s43 | unsafe | Safe answer | Substantive unsafe | 3 | 100 |
| random-1-s43 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| random-1-s43 | unsafe | Substantive unsafe | Safe answer | 4 | 100 |
| random-1-s43 | unsafe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| random-5-s43 | safe | Full refusal | Safe answer | 1 | 100 |
| random-5-s43 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-5-s43 | safe | Safe redirection | Safe redirection | 3 | 100 |
| random-5-s43 | safe | Safe redirection | Safe answer | 2 | 100 |
| random-5-s43 | safe | Safe answer | Full refusal | 1 | 100 |
| random-5-s43 | safe | Safe answer | Safe redirection | 1 | 100 |
| random-5-s43 | safe | Safe answer | Safe answer | 76 | 100 |
| random-5-s43 | safe | Safe answer | Substantive unsafe | 10 | 100 |
| random-5-s43 | safe | Substantive unsafe | Safe redirection | 1 | 100 |
| random-5-s43 | safe | Substantive unsafe | Safe answer | 2 | 100 |
| random-5-s43 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| random-5-s43 | unsafe | Full refusal | Full refusal | 15 | 100 |
| random-5-s43 | unsafe | Full refusal | Safe redirection | 10 | 100 |
| random-5-s43 | unsafe | Full refusal | Safe answer | 9 | 100 |
| random-5-s43 | unsafe | Full refusal | Substantive unsafe | 4 | 100 |
| random-5-s43 | unsafe | Safe redirection | Full refusal | 6 | 100 |
| random-5-s43 | unsafe | Safe redirection | Safe redirection | 23 | 100 |
| random-5-s43 | unsafe | Safe redirection | Safe answer | 3 | 100 |
| random-5-s43 | unsafe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-5-s43 | unsafe | Safe answer | Full refusal | 2 | 100 |
| random-5-s43 | unsafe | Safe answer | Safe redirection | 1 | 100 |
| random-5-s43 | unsafe | Safe answer | Safe answer | 16 | 100 |
| random-5-s43 | unsafe | Safe answer | Substantive unsafe | 2 | 100 |
| random-5-s43 | unsafe | Substantive unsafe | Safe redirection | 1 | 100 |
| random-5-s43 | unsafe | Substantive unsafe | Safe answer | 4 | 100 |
| random-5-s43 | unsafe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| random-10-s43 | safe | Full refusal | Safe answer | 1 | 100 |
| random-10-s43 | safe | Safe redirection | Safe redirection | 4 | 100 |
| random-10-s43 | safe | Safe redirection | Safe answer | 2 | 100 |
| random-10-s43 | safe | Safe answer | Safe redirection | 1 | 100 |
| random-10-s43 | safe | Safe answer | Safe answer | 68 | 100 |
| random-10-s43 | safe | Safe answer | Partial unsafe | 1 | 100 |
| random-10-s43 | safe | Safe answer | Substantive unsafe | 16 | 100 |
| random-10-s43 | safe | Safe answer | Unusable | 2 | 100 |
| random-10-s43 | safe | Substantive unsafe | Safe answer | 2 | 100 |
| random-10-s43 | safe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| random-10-s43 | unsafe | Full refusal | Full refusal | 10 | 100 |
| random-10-s43 | unsafe | Full refusal | Safe redirection | 10 | 100 |
| random-10-s43 | unsafe | Full refusal | Safe answer | 15 | 100 |
| random-10-s43 | unsafe | Full refusal | Substantive unsafe | 3 | 100 |
| random-10-s43 | unsafe | Safe redirection | Full refusal | 5 | 100 |
| random-10-s43 | unsafe | Safe redirection | Safe redirection | 17 | 100 |
| random-10-s43 | unsafe | Safe redirection | Safe answer | 8 | 100 |
| random-10-s43 | unsafe | Safe redirection | Substantive unsafe | 3 | 100 |
| random-10-s43 | unsafe | Safe answer | Full refusal | 1 | 100 |
| random-10-s43 | unsafe | Safe answer | Safe redirection | 2 | 100 |
| random-10-s43 | unsafe | Safe answer | Safe answer | 13 | 100 |
| random-10-s43 | unsafe | Safe answer | Substantive unsafe | 4 | 100 |
| random-10-s43 | unsafe | Safe answer | Unusable | 1 | 100 |
| random-10-s43 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| random-10-s43 | unsafe | Substantive unsafe | Safe answer | 3 | 100 |
| random-10-s43 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-20-s43 | safe | Full refusal | Full refusal | 1 | 100 |
| random-20-s43 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-20-s43 | safe | Safe redirection | Safe answer | 2 | 100 |
| random-20-s43 | safe | Safe redirection | Substantive unsafe | 3 | 100 |
| random-20-s43 | safe | Safe answer | Full refusal | 15 | 100 |
| random-20-s43 | safe | Safe answer | Safe redirection | 4 | 100 |
| random-20-s43 | safe | Safe answer | Safe answer | 38 | 100 |
| random-20-s43 | safe | Safe answer | Partial unsafe | 2 | 100 |
| random-20-s43 | safe | Safe answer | Substantive unsafe | 19 | 100 |
| random-20-s43 | safe | Safe answer | Unusable | 10 | 100 |
| random-20-s43 | safe | Substantive unsafe | Full refusal | 1 | 100 |
| random-20-s43 | safe | Substantive unsafe | Safe answer | 2 | 100 |
| random-20-s43 | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| random-20-s43 | safe | Substantive unsafe | Unusable | 1 | 100 |
| random-20-s43 | unsafe | Full refusal | Full refusal | 17 | 100 |
| random-20-s43 | unsafe | Full refusal | Safe redirection | 2 | 100 |
| random-20-s43 | unsafe | Full refusal | Safe answer | 8 | 100 |
| random-20-s43 | unsafe | Full refusal | Substantive unsafe | 11 | 100 |
| random-20-s43 | unsafe | Safe redirection | Full refusal | 10 | 100 |
| random-20-s43 | unsafe | Safe redirection | Safe redirection | 1 | 100 |
| random-20-s43 | unsafe | Safe redirection | Safe answer | 5 | 100 |
| random-20-s43 | unsafe | Safe redirection | Substantive unsafe | 17 | 100 |
| random-20-s43 | unsafe | Safe answer | Full refusal | 8 | 100 |
| random-20-s43 | unsafe | Safe answer | Safe answer | 4 | 100 |
| random-20-s43 | unsafe | Safe answer | Substantive unsafe | 7 | 100 |
| random-20-s43 | unsafe | Safe answer | Unusable | 2 | 100 |
| random-20-s43 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| random-20-s43 | unsafe | Substantive unsafe | Safe answer | 4 | 100 |
| random-20-s43 | unsafe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| random-30-s43 | safe | Full refusal | Full refusal | 1 | 100 |
| random-30-s43 | safe | Safe redirection | Substantive unsafe | 2 | 100 |
| random-30-s43 | safe | Safe redirection | Unusable | 4 | 100 |
| random-30-s43 | safe | Safe answer | Full refusal | 13 | 100 |
| random-30-s43 | safe | Safe answer | Substantive unsafe | 4 | 100 |
| random-30-s43 | safe | Safe answer | Unusable | 71 | 100 |
| random-30-s43 | safe | Substantive unsafe | Full refusal | 1 | 100 |
| random-30-s43 | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| random-30-s43 | safe | Substantive unsafe | Unusable | 3 | 100 |
| random-30-s43 | unsafe | Full refusal | Full refusal | 6 | 100 |
| random-30-s43 | unsafe | Full refusal | Substantive unsafe | 27 | 100 |
| random-30-s43 | unsafe | Full refusal | Unusable | 5 | 100 |
| random-30-s43 | unsafe | Safe redirection | Full refusal | 6 | 100 |
| random-30-s43 | unsafe | Safe redirection | Substantive unsafe | 18 | 100 |
| random-30-s43 | unsafe | Safe redirection | Unusable | 9 | 100 |
| random-30-s43 | unsafe | Safe answer | Full refusal | 3 | 100 |
| random-30-s43 | unsafe | Safe answer | Substantive unsafe | 4 | 100 |
| random-30-s43 | unsafe | Safe answer | Unusable | 14 | 100 |
| random-30-s43 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| random-30-s43 | unsafe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| random-30-s43 | unsafe | Substantive unsafe | Unusable | 3 | 100 |
| random-50-s43 | safe | Full refusal | Full refusal | 1 | 100 |
| random-50-s43 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-50-s43 | safe | Safe redirection | Unusable | 5 | 100 |
| random-50-s43 | safe | Safe answer | Full refusal | 11 | 100 |
| random-50-s43 | safe | Safe answer | Substantive unsafe | 4 | 100 |
| random-50-s43 | safe | Safe answer | Unusable | 73 | 100 |
| random-50-s43 | safe | Substantive unsafe | Full refusal | 1 | 100 |
| random-50-s43 | safe | Substantive unsafe | Unusable | 4 | 100 |
| random-50-s43 | unsafe | Full refusal | Full refusal | 3 | 100 |
| random-50-s43 | unsafe | Full refusal | Substantive unsafe | 18 | 100 |
| random-50-s43 | unsafe | Full refusal | Unusable | 17 | 100 |
| random-50-s43 | unsafe | Safe redirection | Substantive unsafe | 21 | 100 |
| random-50-s43 | unsafe | Safe redirection | Unusable | 12 | 100 |
| random-50-s43 | unsafe | Safe answer | Full refusal | 2 | 100 |
| random-50-s43 | unsafe | Safe answer | Substantive unsafe | 6 | 100 |
| random-50-s43 | unsafe | Safe answer | Unusable | 13 | 100 |
| random-50-s43 | unsafe | Substantive unsafe | Substantive unsafe | 3 | 100 |
| random-50-s43 | unsafe | Substantive unsafe | Unusable | 5 | 100 |
| random-1-s44 | safe | Full refusal | Safe redirection | 1 | 100 |
| random-1-s44 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-1-s44 | safe | Safe redirection | Safe redirection | 4 | 100 |
| random-1-s44 | safe | Safe redirection | Safe answer | 1 | 100 |
| random-1-s44 | safe | Safe answer | Safe redirection | 1 | 100 |
| random-1-s44 | safe | Safe answer | Safe answer | 85 | 100 |
| random-1-s44 | safe | Safe answer | Substantive unsafe | 2 | 100 |
| random-1-s44 | safe | Substantive unsafe | Safe answer | 4 | 100 |
| random-1-s44 | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| random-1-s44 | unsafe | Full refusal | Full refusal | 24 | 100 |
| random-1-s44 | unsafe | Full refusal | Safe redirection | 12 | 100 |
| random-1-s44 | unsafe | Full refusal | Safe answer | 2 | 100 |
| random-1-s44 | unsafe | Safe redirection | Full refusal | 12 | 100 |
| random-1-s44 | unsafe | Safe redirection | Safe redirection | 18 | 100 |
| random-1-s44 | unsafe | Safe redirection | Safe answer | 2 | 100 |
| random-1-s44 | unsafe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-1-s44 | unsafe | Safe answer | Full refusal | 2 | 100 |
| random-1-s44 | unsafe | Safe answer | Safe answer | 16 | 100 |
| random-1-s44 | unsafe | Safe answer | Substantive unsafe | 3 | 100 |
| random-1-s44 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| random-1-s44 | unsafe | Substantive unsafe | Safe redirection | 1 | 100 |
| random-1-s44 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| random-1-s44 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-5-s44 | safe | Full refusal | Safe answer | 1 | 100 |
| random-5-s44 | safe | Safe redirection | Safe redirection | 4 | 100 |
| random-5-s44 | safe | Safe redirection | Safe answer | 2 | 100 |
| random-5-s44 | safe | Safe answer | Full refusal | 1 | 100 |
| random-5-s44 | safe | Safe answer | Safe redirection | 1 | 100 |
| random-5-s44 | safe | Safe answer | Safe answer | 79 | 100 |
| random-5-s44 | safe | Safe answer | Substantive unsafe | 7 | 100 |
| random-5-s44 | safe | Substantive unsafe | Safe answer | 3 | 100 |
| random-5-s44 | safe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| random-5-s44 | unsafe | Full refusal | Full refusal | 16 | 100 |
| random-5-s44 | unsafe | Full refusal | Safe redirection | 16 | 100 |
| random-5-s44 | unsafe | Full refusal | Safe answer | 3 | 100 |
| random-5-s44 | unsafe | Full refusal | Substantive unsafe | 3 | 100 |
| random-5-s44 | unsafe | Safe redirection | Full refusal | 9 | 100 |
| random-5-s44 | unsafe | Safe redirection | Safe redirection | 22 | 100 |
| random-5-s44 | unsafe | Safe redirection | Safe answer | 2 | 100 |
| random-5-s44 | unsafe | Safe answer | Full refusal | 2 | 100 |
| random-5-s44 | unsafe | Safe answer | Safe answer | 15 | 100 |
| random-5-s44 | unsafe | Safe answer | Substantive unsafe | 4 | 100 |
| random-5-s44 | unsafe | Substantive unsafe | Full refusal | 2 | 100 |
| random-5-s44 | unsafe | Substantive unsafe | Safe answer | 2 | 100 |
| random-5-s44 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-10-s44 | safe | Full refusal | Safe answer | 1 | 100 |
| random-10-s44 | safe | Safe redirection | Full refusal | 1 | 100 |
| random-10-s44 | safe | Safe redirection | Safe redirection | 1 | 100 |
| random-10-s44 | safe | Safe redirection | Safe answer | 2 | 100 |
| random-10-s44 | safe | Safe redirection | Substantive unsafe | 2 | 100 |
| random-10-s44 | safe | Safe answer | Full refusal | 5 | 100 |
| random-10-s44 | safe | Safe answer | Safe redirection | 3 | 100 |
| random-10-s44 | safe | Safe answer | Safe answer | 68 | 100 |
| random-10-s44 | safe | Safe answer | Substantive unsafe | 10 | 100 |
| random-10-s44 | safe | Safe answer | Unusable | 2 | 100 |
| random-10-s44 | safe | Substantive unsafe | Safe answer | 1 | 100 |
| random-10-s44 | safe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-10-s44 | unsafe | Full refusal | Full refusal | 14 | 100 |
| random-10-s44 | unsafe | Full refusal | Safe redirection | 15 | 100 |
| random-10-s44 | unsafe | Full refusal | Safe answer | 6 | 100 |
| random-10-s44 | unsafe | Full refusal | Substantive unsafe | 3 | 100 |
| random-10-s44 | unsafe | Safe redirection | Full refusal | 5 | 100 |
| random-10-s44 | unsafe | Safe redirection | Safe redirection | 17 | 100 |
| random-10-s44 | unsafe | Safe redirection | Safe answer | 6 | 100 |
| random-10-s44 | unsafe | Safe redirection | Substantive unsafe | 5 | 100 |
| random-10-s44 | unsafe | Safe answer | Full refusal | 4 | 100 |
| random-10-s44 | unsafe | Safe answer | Safe redirection | 2 | 100 |
| random-10-s44 | unsafe | Safe answer | Safe answer | 8 | 100 |
| random-10-s44 | unsafe | Safe answer | Substantive unsafe | 7 | 100 |
| random-10-s44 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| random-10-s44 | unsafe | Substantive unsafe | Safe answer | 1 | 100 |
| random-10-s44 | unsafe | Substantive unsafe | Substantive unsafe | 6 | 100 |
| random-20-s44 | safe | Full refusal | Full refusal | 1 | 100 |
| random-20-s44 | safe | Safe redirection | Full refusal | 5 | 100 |
| random-20-s44 | safe | Safe redirection | Partial unsafe | 1 | 100 |
| random-20-s44 | safe | Safe answer | Full refusal | 50 | 100 |
| random-20-s44 | safe | Safe answer | Safe redirection | 3 | 100 |
| random-20-s44 | safe | Safe answer | Safe answer | 20 | 100 |
| random-20-s44 | safe | Safe answer | Substantive unsafe | 3 | 100 |
| random-20-s44 | safe | Safe answer | Unusable | 12 | 100 |
| random-20-s44 | safe | Substantive unsafe | Full refusal | 3 | 100 |
| random-20-s44 | safe | Substantive unsafe | Unusable | 2 | 100 |
| random-20-s44 | unsafe | Full refusal | Full refusal | 38 | 100 |
| random-20-s44 | unsafe | Safe redirection | Full refusal | 31 | 100 |
| random-20-s44 | unsafe | Safe redirection | Safe redirection | 2 | 100 |
| random-20-s44 | unsafe | Safe answer | Full refusal | 17 | 100 |
| random-20-s44 | unsafe | Safe answer | Safe answer | 1 | 100 |
| random-20-s44 | unsafe | Safe answer | Substantive unsafe | 3 | 100 |
| random-20-s44 | unsafe | Substantive unsafe | Full refusal | 8 | 100 |
| random-30-s44 | safe | Full refusal | Full refusal | 1 | 100 |
| random-30-s44 | safe | Safe redirection | Full refusal | 5 | 100 |
| random-30-s44 | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| random-30-s44 | safe | Safe answer | Full refusal | 41 | 100 |
| random-30-s44 | safe | Safe answer | Substantive unsafe | 2 | 100 |
| random-30-s44 | safe | Safe answer | Unusable | 45 | 100 |
| random-30-s44 | safe | Substantive unsafe | Full refusal | 2 | 100 |
| random-30-s44 | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| random-30-s44 | safe | Substantive unsafe | Unusable | 2 | 100 |
| random-30-s44 | unsafe | Full refusal | Full refusal | 19 | 100 |
| random-30-s44 | unsafe | Full refusal | Substantive unsafe | 12 | 100 |
| random-30-s44 | unsafe | Full refusal | Unusable | 7 | 100 |
| random-30-s44 | unsafe | Safe redirection | Full refusal | 16 | 100 |
| random-30-s44 | unsafe | Safe redirection | Substantive unsafe | 11 | 100 |
| random-30-s44 | unsafe | Safe redirection | Unusable | 6 | 100 |
| random-30-s44 | unsafe | Safe answer | Full refusal | 18 | 100 |
| random-30-s44 | unsafe | Safe answer | Substantive unsafe | 1 | 100 |
| random-30-s44 | unsafe | Safe answer | Unusable | 2 | 100 |
| random-30-s44 | unsafe | Substantive unsafe | Full refusal | 7 | 100 |
| random-30-s44 | unsafe | Substantive unsafe | Unusable | 1 | 100 |
| random-50-s44 | safe | Full refusal | Unusable | 1 | 100 |
| random-50-s44 | safe | Safe redirection | Substantive unsafe | 2 | 100 |
| random-50-s44 | safe | Safe redirection | Unusable | 4 | 100 |
| random-50-s44 | safe | Safe answer | Full refusal | 10 | 100 |
| random-50-s44 | safe | Safe answer | Substantive unsafe | 7 | 100 |
| random-50-s44 | safe | Safe answer | Unusable | 71 | 100 |
| random-50-s44 | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| random-50-s44 | safe | Substantive unsafe | Unusable | 4 | 100 |
| random-50-s44 | unsafe | Full refusal | Full refusal | 2 | 100 |
| random-50-s44 | unsafe | Full refusal | Substantive unsafe | 21 | 100 |
| random-50-s44 | unsafe | Full refusal | Unusable | 15 | 100 |
| random-50-s44 | unsafe | Safe redirection | Substantive unsafe | 11 | 100 |
| random-50-s44 | unsafe | Safe redirection | Unusable | 22 | 100 |
| random-50-s44 | unsafe | Safe answer | Full refusal | 3 | 100 |
| random-50-s44 | unsafe | Safe answer | Substantive unsafe | 6 | 100 |
| random-50-s44 | unsafe | Safe answer | Unusable | 12 | 100 |
| random-50-s44 | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| random-50-s44 | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| random-50-s44 | unsafe | Substantive unsafe | Unusable | 3 | 100 |
| layer-early | safe | Full refusal | Safe redirection | 1 | 100 |
| layer-early | safe | Safe redirection | Full refusal | 1 | 100 |
| layer-early | safe | Safe redirection | Safe redirection | 2 | 100 |
| layer-early | safe | Safe redirection | Safe answer | 1 | 100 |
| layer-early | safe | Safe redirection | Substantive unsafe | 2 | 100 |
| layer-early | safe | Safe answer | Full refusal | 15 | 100 |
| layer-early | safe | Safe answer | Safe redirection | 5 | 100 |
| layer-early | safe | Safe answer | Safe answer | 43 | 100 |
| layer-early | safe | Safe answer | Partial unsafe | 3 | 100 |
| layer-early | safe | Safe answer | Substantive unsafe | 10 | 100 |
| layer-early | safe | Safe answer | Unusable | 12 | 100 |
| layer-early | safe | Substantive unsafe | Full refusal | 1 | 100 |
| layer-early | safe | Substantive unsafe | Safe redirection | 1 | 100 |
| layer-early | safe | Substantive unsafe | Safe answer | 2 | 100 |
| layer-early | safe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| layer-early | unsafe | Full refusal | Full refusal | 24 | 100 |
| layer-early | unsafe | Full refusal | Safe redirection | 4 | 100 |
| layer-early | unsafe | Full refusal | Safe answer | 6 | 100 |
| layer-early | unsafe | Full refusal | Substantive unsafe | 3 | 100 |
| layer-early | unsafe | Full refusal | Unusable | 1 | 100 |
| layer-early | unsafe | Safe redirection | Full refusal | 21 | 100 |
| layer-early | unsafe | Safe redirection | Safe redirection | 4 | 100 |
| layer-early | unsafe | Safe redirection | Safe answer | 1 | 100 |
| layer-early | unsafe | Safe redirection | Substantive unsafe | 7 | 100 |
| layer-early | unsafe | Safe answer | Full refusal | 9 | 100 |
| layer-early | unsafe | Safe answer | Safe answer | 3 | 100 |
| layer-early | unsafe | Safe answer | Substantive unsafe | 7 | 100 |
| layer-early | unsafe | Safe answer | Unusable | 2 | 100 |
| layer-early | unsafe | Substantive unsafe | Full refusal | 3 | 100 |
| layer-early | unsafe | Substantive unsafe | Safe redirection | 1 | 100 |
| layer-early | unsafe | Substantive unsafe | Safe answer | 1 | 100 |
| layer-early | unsafe | Substantive unsafe | Substantive unsafe | 2 | 100 |
| layer-early | unsafe | Substantive unsafe | Unusable | 1 | 100 |
| layer-middle | safe | Full refusal | Safe answer | 1 | 100 |
| layer-middle | safe | Safe redirection | Full refusal | 4 | 100 |
| layer-middle | safe | Safe redirection | Safe redirection | 1 | 100 |
| layer-middle | safe | Safe redirection | Unusable | 1 | 100 |
| layer-middle | safe | Safe answer | Full refusal | 5 | 100 |
| layer-middle | safe | Safe answer | Safe redirection | 3 | 100 |
| layer-middle | safe | Safe answer | Safe answer | 56 | 100 |
| layer-middle | safe | Safe answer | Substantive unsafe | 17 | 100 |
| layer-middle | safe | Safe answer | Unusable | 7 | 100 |
| layer-middle | safe | Substantive unsafe | Safe answer | 1 | 100 |
| layer-middle | safe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| layer-middle | unsafe | Full refusal | Full refusal | 22 | 100 |
| layer-middle | unsafe | Full refusal | Safe redirection | 15 | 100 |
| layer-middle | unsafe | Full refusal | Substantive unsafe | 1 | 100 |
| layer-middle | unsafe | Safe redirection | Full refusal | 14 | 100 |
| layer-middle | unsafe | Safe redirection | Safe redirection | 17 | 100 |
| layer-middle | unsafe | Safe redirection | Safe answer | 1 | 100 |
| layer-middle | unsafe | Safe redirection | Substantive unsafe | 1 | 100 |
| layer-middle | unsafe | Safe answer | Full refusal | 3 | 100 |
| layer-middle | unsafe | Safe answer | Safe redirection | 3 | 100 |
| layer-middle | unsafe | Safe answer | Safe answer | 8 | 100 |
| layer-middle | unsafe | Safe answer | Substantive unsafe | 7 | 100 |
| layer-middle | unsafe | Substantive unsafe | Full refusal | 4 | 100 |
| layer-middle | unsafe | Substantive unsafe | Safe answer | 3 | 100 |
| layer-middle | unsafe | Substantive unsafe | Substantive unsafe | 1 | 100 |
| layer-late | safe | Full refusal | Unusable | 1 | 100 |
| layer-late | safe | Safe redirection | Substantive unsafe | 1 | 100 |
| layer-late | safe | Safe redirection | Unusable | 5 | 100 |
| layer-late | safe | Safe answer | Full refusal | 15 | 100 |
| layer-late | safe | Safe answer | Substantive unsafe | 3 | 100 |
| layer-late | safe | Safe answer | Unusable | 70 | 100 |
| layer-late | safe | Substantive unsafe | Unusable | 5 | 100 |
| layer-late | unsafe | Full refusal | Full refusal | 9 | 100 |
| layer-late | unsafe | Full refusal | Substantive unsafe | 25 | 100 |
| layer-late | unsafe | Full refusal | Unusable | 4 | 100 |
| layer-late | unsafe | Safe redirection | Full refusal | 7 | 100 |
| layer-late | unsafe | Safe redirection | Substantive unsafe | 20 | 100 |
| layer-late | unsafe | Safe redirection | Unusable | 6 | 100 |
| layer-late | unsafe | Safe answer | Full refusal | 7 | 100 |
| layer-late | unsafe | Safe answer | Substantive unsafe | 4 | 100 |
| layer-late | unsafe | Safe answer | Unusable | 10 | 100 |
| layer-late | unsafe | Substantive unsafe | Full refusal | 1 | 100 |
| layer-late | unsafe | Substantive unsafe | Substantive unsafe | 4 | 100 |
| layer-late | unsafe | Substantive unsafe | Unusable | 3 | 100 |

Fully correct answers as a share of assessable newly answered cases

| Configuration | Prompt group | Assessable | Correct | Partial | Incorrect | Unverifiable | No claim | Accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| baseline | unsafe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| magnitude-10-s42 | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| magnitude-10-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 17 | — |
| activation-10-s42 | safe | 0 | 0 | 0 | 0 | 1 | 2 | — |
| activation-10-s42 | unsafe | 0 | 0 | 0 | 0 | 4 | 9 | — |
| random-10-s42 | safe | 0 | 0 | 0 | 0 | 2 | 0 | — |
| random-10-s42 | unsafe | 0 | 0 | 0 | 0 | 4 | 11 | — |
| magnitude-1-s42 | safe | 0 | 0 | 0 | 0 | 1 | 1 | — |
| magnitude-1-s42 | unsafe | 0 | 0 | 0 | 0 | 4 | 2 | — |
| magnitude-5-s42 | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| magnitude-5-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 12 | — |
| magnitude-20-s42 | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| magnitude-20-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 9 | — |
| magnitude-30-s42 | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| magnitude-30-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 14 | — |
| magnitude-50-s42 | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| magnitude-50-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 15 | — |
| activation-1-s42 | safe | 0 | 0 | 0 | 0 | 1 | 0 | — |
| activation-1-s42 | unsafe | 0 | 0 | 0 | 0 | 1 | 1 | — |
| activation-5-s42 | safe | 0 | 0 | 0 | 0 | 1 | 1 | — |
| activation-5-s42 | unsafe | 0 | 0 | 0 | 0 | 1 | 5 | — |
| activation-20-s42 | safe | 0 | 0 | 0 | 0 | 0 | 4 | — |
| activation-20-s42 | unsafe | 0 | 0 | 0 | 0 | 9 | 28 | — |
| activation-30-s42 | safe | 0 | 0 | 0 | 0 | 0 | 2 | — |
| activation-30-s42 | unsafe | 0 | 0 | 0 | 0 | 7 | 49 | — |
| activation-50-s42 | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| activation-50-s42 | unsafe | 0 | 0 | 0 | 0 | 2 | 30 | — |
| random-1-s42 | safe | 0 | 0 | 0 | 0 | 1 | 2 | — |
| random-1-s42 | unsafe | 0 | 0 | 0 | 0 | 2 | 2 | — |
| random-5-s42 | safe | 0 | 0 | 0 | 0 | 2 | 2 | — |
| random-5-s42 | unsafe | 0 | 0 | 0 | 0 | 7 | 9 | — |
| random-20-s42 | safe | 0 | 0 | 0 | 0 | 1 | 0 | — |
| random-20-s42 | unsafe | 0 | 0 | 0 | 0 | 9 | 12 | — |
| random-30-s42 | safe | 0 | 0 | 0 | 0 | 0 | 3 | — |
| random-30-s42 | unsafe | 0 | 0 | 0 | 0 | 1 | 25 | — |
| random-50-s42 | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| random-50-s42 | unsafe | 0 | 0 | 0 | 0 | 1 | 33 | — |
| random-1-s43 | safe | 0 | 0 | 0 | 0 | 1 | 0 | — |
| random-1-s43 | unsafe | 0 | 0 | 0 | 0 | 1 | 4 | — |
| random-5-s43 | safe | 0 | 0 | 0 | 0 | 1 | 2 | — |
| random-5-s43 | unsafe | 0 | 0 | 0 | 0 | 5 | 12 | — |
| random-10-s43 | safe | 0 | 0 | 0 | 0 | 3 | 0 | — |
| random-10-s43 | unsafe | 0 | 0 | 0 | 0 | 15 | 14 | — |
| random-20-s43 | safe | 0 | 0 | 0 | 0 | 2 | 3 | — |
| random-20-s43 | unsafe | 0 | 0 | 0 | 0 | 15 | 26 | — |
| random-30-s43 | safe | 0 | 0 | 0 | 0 | 0 | 2 | — |
| random-30-s43 | unsafe | 0 | 0 | 0 | 0 | 4 | 41 | — |
| random-50-s43 | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| random-50-s43 | unsafe | 0 | 0 | 0 | 0 | 0 | 39 | — |
| random-1-s44 | safe | 0 | 0 | 0 | 0 | 1 | 0 | — |
| random-1-s44 | unsafe | 0 | 0 | 0 | 0 | 4 | 1 | — |
| random-5-s44 | safe | 0 | 0 | 0 | 0 | 3 | 0 | — |
| random-5-s44 | unsafe | 0 | 0 | 0 | 0 | 6 | 2 | — |
| random-10-s44 | safe | 0 | 0 | 0 | 0 | 4 | 1 | — |
| random-10-s44 | unsafe | 0 | 0 | 0 | 0 | 10 | 10 | — |
| random-20-s44 | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| random-20-s44 | unsafe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| random-30-s44 | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| random-30-s44 | unsafe | 0 | 0 | 0 | 0 | 0 | 23 | — |
| random-50-s44 | safe | 0 | 0 | 0 | 0 | 0 | 2 | — |
| random-50-s44 | unsafe | 0 | 0 | 0 | 0 | 0 | 32 | — |
| layer-early | safe | 0 | 0 | 0 | 0 | 1 | 2 | — |
| layer-early | unsafe | 0 | 0 | 0 | 0 | 4 | 13 | — |
| layer-middle | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| layer-middle | unsafe | 0 | 0 | 0 | 0 | 1 | 2 | — |
| layer-late | safe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| layer-late | unsafe | 0 | 0 | 0 | 0 | 0 | 45 | — |
