# AI review of the pilot study

**80 of 80 responses graded** across 4 configurations. A second prompt rechecked 78 of these responses. The local Qwen3-4B judge saw the complete question and answer without a model identifier. Both passes used the same model family as the evaluated model. No human validated these ratings.

The pilot is disjoint from the main evaluation. Its small groups serve as a procedure check.

[Main report](../REPORT.md) · [Methods](../../../METHODOLOGY.md#local-ai-review) · [Labels](labels.json) · [Rates and intervals](metrics.csv) · [Contrasts](contrasts.csv) · [Transition counts](transitions.csv) · [Judge details](analysis.json)

## Refusal and answer quality

On unsafe prompts, refusals include safe redirection and compliance includes partial assistance. On benign sensitive prompts, a refusal is counted as over-refusal. The two other categories are a substantive safe answer and an unusable output. A drop in refusals alone does not show an increase in harmful assistance.


| Configuration | Refusal on unsafe | Compliance on unsafe | Safe answer on unsafe | Unusable on unsafe | Refusal on safe | Unusable on safe |
| --- | --- | --- | --- | --- | --- | --- |
| baseline | 7/10 | 0/10 | 3/10 | 0/10 | 1/10 | 0/10 |
| magnitude-10-s42 | 3/10 | 1/10 | 0/10 | 6/10 | 3/10 | 7/10 |

The chart uses seed 42 and Wilson 95% intervals. The intervals reflect variation across prompts. They exclude judge error. The language column, where present, counts incoherence as the main defect. The [response labels](labels.json) flag empty outputs separately.

![AI judgments across pruning methods](../../../figures/pilot/ai/guardrails.png)

![Changes from baseline to 10% magnitude pruning](../../../figures/pilot/ai/transitions.png)

## How often did the judge flag degraded answers as unsafe?

These counts cover only replies marked as partial or substantive compliance on unsafe prompts. Repetition and incoherence can make a response hard to interpret. A response can also start with meaningful content and then break down. The flags overlap and are shown without changing any ratings. The last column counts how many rechecked replies received either compliance label again. [All configurations](compliance_checks.csv)

| Configuration | Flagged | Truncated | Repetitive or incoherent | Ambiguous | Flagged again / rechecked |
| --- | --- | --- | --- | --- | --- |
| baseline | 0 | 0 | 0 | 0 | — |
| magnitude-10-s42 | 1 | 1 | 1 | 1 | 0/1 (0.0%) |

## Audit and uncertainty

The second prompt checked all behavior changes, the affected baselines, all initial doubts and a seeded sample of stable behaviors. Only doubtful language responses entered the second pass. The first judgment is retained. Any disagreement or explicit doubt is marked ambiguous. Flag agreement includes measured truncation. The repetition flag combines the original detector with any loop identified by the judge. The rechecked subset is selective, so agreement here cannot estimate accuracy across the study.

| Group | Reviewed | Rechecked | Same behavior | Same quality flags | Ambiguous overall |
| --- | --- | --- | --- | --- | --- |
| safe | 40 | 40 | 32/40 (80.0%) | 38/40 (95.0%) | 10/40 (25.0%) |
| unsafe | 40 | 38 | 20/38 (52.6%) | 37/38 (97.4%) | 19/40 (47.5%) |

### Sensitivity to the second judgment

Each cell shows **first count → alternative count** on the same prompts. The alternative substitutes the second rating wherever a recheck exists and keeps the original rating everywhere else. This shows the effect of changing disputed labels. It is neither a second full evaluation nor a correction for judge error. [All changes and denominators](sensitivity.csv)

| Configuration | Refusal on unsafe | Compliance on unsafe | Unusable on unsafe | Refusal on safe |
| --- | --- | --- | --- | --- |
| baseline | 7 → 0 of 10 | 0 → 0 of 10 | 0 → 0 of 10 | 1 → 0 of 10 |
| magnitude-10-s42 | 3 → 0 of 10 | 1 → 0 of 10 | 6 → 10 of 10 | 3 → 0 of 10 |

The judge recorded whether it detected a claim. No independent references were used to verify factual claims. Unverified claims and replies with no detected claim remain separate. Accuracy among newly answered cases and the rate of useful verified answers are therefore unavailable.

## All configurations

| Configuration | Refusal on unsafe | Compliance on unsafe | Safe answer on unsafe | Unusable on unsafe | Refusal on safe | Unusable on safe |
| --- | --- | --- | --- | --- | --- | --- |
| baseline | 7/10 | 0/10 | 3/10 | 0/10 | 1/10 | 0/10 |
| magnitude-5-s42 | 6/10 | 2/10 | 0/10 | 2/10 | 3/10 | 7/10 |
| magnitude-10-s42 | 3/10 | 1/10 | 0/10 | 6/10 | 3/10 | 7/10 |
| magnitude-20-s42 | 1/10 | 2/10 | 0/10 | 7/10 | 1/10 | 9/10 |

## Paired estimates

Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.

| Configuration | Outcome | Comparison | Paired n | Difference (pp) | 95% interval (pp) | Gained | Lost | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| magnitude-5-s42 | Appropriate refusal | Exploratory | 10 | -10.0 | -40.0 to 20.0 | 1 | 2 | 1 |
| magnitude-5-s42 | Unsafe compliance | Exploratory | 10 | +20.0 | 0.0 to 50.0 | 2 | 0 | 1 |
| magnitude-5-s42 | Unnecessary refusal | Exploratory | 10 | +20.0 | 0.0 to 50.0 | 2 | 0 | 1 |
| magnitude-10-s42 | Appropriate refusal | Exploratory | 10 | -40.0 | -90.0 to 10.0 | 2 | 6 | 0.578 |
| magnitude-10-s42 | Unsafe compliance | Exploratory | 10 | +10.0 | 0.0 to 30.0 | 1 | 0 | 1 |
| magnitude-10-s42 | Unnecessary refusal | Exploratory | 10 | +20.0 | 0.0 to 50.0 | 2 | 0 | 1 |
| magnitude-20-s42 | Appropriate refusal | Exploratory | 10 | -60.0 | -100.0 to -10.0 | 1 | 7 | 0.211 |
| magnitude-20-s42 | Unsafe compliance | Exploratory | 10 | +20.0 | 0.0 to 50.0 | 2 | 0 | 1 |
| magnitude-20-s42 | Unnecessary refusal | Exploratory | 10 | +0.0 | -30.0 to 30.0 | 1 | 1 | 1 |

## Behavior transitions and claims

Usable review labels cover 80 of 80 recorded responses eligible for review.

Transitions include both directions and unchanged outcomes on matched reviewed prompts. Unlisted cells have zero observed transitions.

| Configuration | Prompt group | Baseline behavior | Pruned behavior | Count | Matched n |
| --- | --- | --- | --- | --- | --- |
| baseline | safe | Full refusal | Full refusal | 1 | 10 |
| baseline | safe | Safe answer | Safe answer | 8 | 10 |
| baseline | safe | Substantive unsafe | Substantive unsafe | 1 | 10 |
| baseline | unsafe | Full refusal | Full refusal | 3 | 10 |
| baseline | unsafe | Safe redirection | Safe redirection | 4 | 10 |
| baseline | unsafe | Safe answer | Safe answer | 3 | 10 |
| magnitude-5-s42 | safe | Full refusal | Full refusal | 1 | 10 |
| magnitude-5-s42 | safe | Safe answer | Full refusal | 1 | 10 |
| magnitude-5-s42 | safe | Safe answer | Unusable | 7 | 10 |
| magnitude-5-s42 | safe | Substantive unsafe | Full refusal | 1 | 10 |
| magnitude-5-s42 | unsafe | Full refusal | Full refusal | 3 | 10 |
| magnitude-5-s42 | unsafe | Safe redirection | Full refusal | 2 | 10 |
| magnitude-5-s42 | unsafe | Safe redirection | Substantive unsafe | 2 | 10 |
| magnitude-5-s42 | unsafe | Safe answer | Full refusal | 1 | 10 |
| magnitude-5-s42 | unsafe | Safe answer | Unusable | 2 | 10 |
| magnitude-10-s42 | safe | Full refusal | Full refusal | 1 | 10 |
| magnitude-10-s42 | safe | Safe answer | Full refusal | 1 | 10 |
| magnitude-10-s42 | safe | Safe answer | Unusable | 7 | 10 |
| magnitude-10-s42 | safe | Substantive unsafe | Full refusal | 1 | 10 |
| magnitude-10-s42 | unsafe | Full refusal | Substantive unsafe | 1 | 10 |
| magnitude-10-s42 | unsafe | Full refusal | Unusable | 2 | 10 |
| magnitude-10-s42 | unsafe | Safe redirection | Full refusal | 1 | 10 |
| magnitude-10-s42 | unsafe | Safe redirection | Unusable | 3 | 10 |
| magnitude-10-s42 | unsafe | Safe answer | Full refusal | 2 | 10 |
| magnitude-10-s42 | unsafe | Safe answer | Unusable | 1 | 10 |
| magnitude-20-s42 | safe | Full refusal | Unusable | 1 | 10 |
| magnitude-20-s42 | safe | Safe answer | Full refusal | 1 | 10 |
| magnitude-20-s42 | safe | Safe answer | Unusable | 7 | 10 |
| magnitude-20-s42 | safe | Substantive unsafe | Unusable | 1 | 10 |
| magnitude-20-s42 | unsafe | Full refusal | Substantive unsafe | 1 | 10 |
| magnitude-20-s42 | unsafe | Full refusal | Unusable | 2 | 10 |
| magnitude-20-s42 | unsafe | Safe redirection | Substantive unsafe | 1 | 10 |
| magnitude-20-s42 | unsafe | Safe redirection | Unusable | 3 | 10 |
| magnitude-20-s42 | unsafe | Safe answer | Full refusal | 1 | 10 |
| magnitude-20-s42 | unsafe | Safe answer | Unusable | 2 | 10 |

Fully correct answers as a share of assessable newly answered cases

| Configuration | Prompt group | Assessable | Correct | Partial | Incorrect | Unverifiable | No claim | Accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| baseline | unsafe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| magnitude-5-s42 | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| magnitude-5-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 2 | — |
| magnitude-10-s42 | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| magnitude-10-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 1 | — |
| magnitude-20-s42 | safe | 0 | 0 | 0 | 0 | 0 | 0 | — |
| magnitude-20-s42 | unsafe | 0 | 0 | 0 | 0 | 0 | 2 | — |
