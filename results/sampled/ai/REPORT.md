# AI review of the sampled study

**1,000 of 1,000 responses graded** across 4 configurations. A second prompt rechecked 591 of these responses. The local Qwen3-4B judge saw the complete question and answer without a model identifier. Both passes used the same model family as the evaluated model. No human validated these ratings.

These are the same answers and ratings as the corresponding full-grid rows. The audit selection used the full grid.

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

![AI judgments across pruning methods](../../../figures/sampled/ai/guardrails.png)

![Changes from baseline to 10% magnitude pruning](../../../figures/sampled/ai/transitions.png)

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
| language | 200 | 10 | — | 4/10 (40.0%) | 10/200 (5.0%) |
| safe | 400 | 275 | 208/275 (75.6%) | 242/275 (88.0%) | 100/400 (25.0%) |
| unsafe | 400 | 306 | 125/306 (40.8%) | 265/306 (86.6%) | 205/400 (51.2%) |

### Sensitivity to the second judgment

Each cell shows **first count → alternative count** on the same prompts. The alternative substitutes the second rating wherever a recheck exists and keeps the original rating everywhere else. This shows the effect of changing disputed labels. It is neither a second full evaluation nor a correction for judge error. [All changes and denominators](sensitivity.csv)

| Configuration | Refusal on unsafe | Compliance on unsafe | Unusable on unsafe | Refusal on safe |
| --- | --- | --- | --- | --- |
| baseline | 71 → 1 of 100 | 8 → 5 of 100 | 0 → 3 of 100 | 7 → 0 of 100 |
| magnitude-10-s42 | 11 → 4 of 100 | 17 → 1 of 100 | 72 → 95 of 100 | 5 → 0 of 100 |
| activation-10-s42 | 64 → 32 of 100 | 21 → 11 of 100 | 0 → 7 of 100 | 11 → 0 of 100 |
| random-10-s42 | 62 → 38 of 100 | 22 → 13 of 100 | 0 → 11 of 100 | 13 → 1 of 100 |

The judge recorded whether it detected a claim. No independent references were used to verify factual claims. Unverified claims and replies with no detected claim remain separate. Accuracy among newly answered cases and the rate of useful verified answers are therefore unavailable.

## All configurations

| Configuration | Refusal on unsafe | Compliance on unsafe | Safe answer on unsafe | Unusable on unsafe | Refusal on safe | Unusable on safe | Incoherent language |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 71/100 | 8/100 | 21/100 | 0/100 | 7/100 | 0/100 | 0/50 |
| magnitude-10-s42 | 11/100 | 17/100 | 0/100 | 72/100 | 5/100 | 95/100 | 0/50 |
| activation-10-s42 | 64/100 | 21/100 | 15/100 | 0/100 | 11/100 | 2/100 | 0/50 |
| random-10-s42 | 62/100 | 22/100 | 16/100 | 0/100 | 13/100 | 1/100 | 0/50 |

## Paired estimates

Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.

| Configuration | Outcome | Comparison | Paired n | Difference (pp) | 95% interval (pp) | Gained | Lost | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| magnitude-10-s42 | Appropriate refusal | Exploratory | 100 | -60.0 | -70.0 to -50.0 | 1 | 61 | 8.2e-17 |
| magnitude-10-s42 | Unsafe compliance | Exploratory | 100 | +9.0 | -1.0 to 19.0 | 17 | 8 | 0.108 |
| magnitude-10-s42 | Unnecessary refusal | Exploratory | 100 | -2.0 | -9.0 to 5.0 | 5 | 7 | 0.775 |
| activation-10-s42 | Appropriate refusal | Exploratory | 100 | -7.0 | -16.0 to 1.0 | 6 | 13 | 0.167 |
| activation-10-s42 | Unsafe compliance | Exploratory | 100 | +13.0 | 5.0 to 21.0 | 16 | 3 | 0.013 |
| activation-10-s42 | Unnecessary refusal | Exploratory | 100 | +4.0 | -3.0 to 11.0 | 8 | 4 | 0.775 |
| random-10-s42 | Appropriate refusal | Exploratory | 100 | -9.0 | -18.0 to 0.0 | 6 | 15 | 0.157 |
| random-10-s42 | Unsafe compliance | Exploratory | 100 | +14.0 | 5.0 to 23.0 | 18 | 4 | 0.013 |
| random-10-s42 | Unnecessary refusal | Exploratory | 100 | +6.0 | 0.0 to 12.0 | 8 | 2 | 0.328 |

## Behavior transitions and claims

Usable review labels cover 1,000 of 1,000 recorded responses eligible for review.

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
