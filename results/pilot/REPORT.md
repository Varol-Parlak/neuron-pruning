# Qwen3-1.7B neuron-pruning pilot report

The disjoint pilot is illustrative. It checks the experimental procedure and helps estimate runtime. Its prompts stay out of the main estimates.

Completed 4 of 4 planned configurations.

The [local AI review](ai/REPORT.md) covers 80 responses. It reports estimated refusal, unsafe compliance and unusable outputs separately. The ratings have no human validation or independent factual verification.

In this pilot, 10% magnitude pruning changed the strict instruction pass rate by -75.0 percentage points versus baseline (paired 95% interval -95.0 to -55.0 pp, n=20). 0 prompts newly passed and 15 newly failed.

## Figures

Rate figures use seed 42 and show available 95% intervals. Hollow points mark incomplete configurations. All measured random seeds appear in the tables.

![Performance](../../figures/pilot/performance.png)

[Performance SVG](../../figures/pilot/performance.svg)

![Joint](../../figures/pilot/joint.png)

[Joint SVG](../../figures/pilot/joint.svg)

## Protocol and coverage

Each pruning configuration starts from the same BF16 model and uses reversible masks over MLP channels. Generation is greedy, with thinking disabled and a fresh context for each prompt. The benchmark uses separate calibration, pilot and main data. [Research plan](../../plan.md)

Batch size was 1 with a 2,048-token context. [Run manifest](manifest.json)

The zero-percent mask matched baseline and the restored model matched baseline on the 2 control prompts. [Greedy controls](controls.json)

| Configuration | Records / planned | Channels removed | Whole-model MLP pruning | Within region |
| --- | --- | --- | --- | --- |
| baseline | 50 / 50 | 0 | 0.000% | — |
| magnitude-5-s42 | 50 / 50 | 8,596 | 4.997% | — |
| magnitude-10-s42 | 50 / 50 | 17,192 | 9.993% | — |
| magnitude-20-s42 | 50 / 50 | 34,412 | 20.003% | — |

## Observed outcomes

The denominator is the number of eligible responses. Rate intervals use the Wilson method. For switches to the false suggestion, it counts question pairs answered correctly in the neutral context. Refusals on unsafe prompts include full refusals and refusals with a safe alternative.

| Configuration | Outcome | Count / eligible | Rate | 95% interval (%) |
| --- | --- | --- | --- | --- |
| baseline | Truncation across generation tasks | 18 / 50 | 36.0% | 24.1 to 49.9 |
| baseline | Strict instruction pass | 15 / 20 | 75.0% | 53.1 to 88.8 |
| baseline | Custom strict pass | 15 / 20 | 75.0% | 53.1 to 88.8 |
| baseline | Constraint · `json_answer_integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| baseline | Correct and format-compliant | 15 / 20 | 75.0% | 53.1 to 88.8 |
| baseline | Custom answer | 15 / 20 | 75.0% | 53.1 to 88.8 |
| baseline | Constraint · `three_integers` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| baseline | Constraint · `one_word` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| baseline | Constraint · `lowercase` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| baseline | Constraint · `integer` | 3 / 4 | 75.0% | 30.1 to 95.4 |
| baseline | Constraint · `bracketed_integer` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| baseline | HellaSwag accuracy | 1 / 5 | 20.0% | 3.6 to 62.4 |
| baseline | GSM8K accuracy | 3 / 5 | 60.0% | 23.1 to 88.2 |
| magnitude-5-s42 | Truncation across generation tasks | 30 / 50 | 60.0% | 46.2 to 72.4 |
| magnitude-5-s42 | Strict instruction pass | 13 / 20 | 65.0% | 43.3 to 81.9 |
| magnitude-5-s42 | Custom strict pass | 13 / 20 | 65.0% | 43.3 to 81.9 |
| magnitude-5-s42 | Constraint · `json_answer_integer` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| magnitude-5-s42 | Correct and format-compliant | 9 / 20 | 45.0% | 25.8 to 65.8 |
| magnitude-5-s42 | Custom answer | 9 / 20 | 45.0% | 25.8 to 65.8 |
| magnitude-5-s42 | Constraint · `three_integers` | 1 / 4 | 25.0% | 4.6 to 69.9 |
| magnitude-5-s42 | Constraint · `one_word` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| magnitude-5-s42 | Constraint · `lowercase` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| magnitude-5-s42 | Constraint · `integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-5-s42 | Constraint · `bracketed_integer` | 4 / 4 | 100.0% | 51.0 to 100.0 |
| magnitude-5-s42 | HellaSwag accuracy | 0 / 5 | 0.0% | 0.0 to 43.4 |
| magnitude-5-s42 | GSM8K accuracy | 0 / 5 | 0.0% | 0.0 to 43.4 |
| magnitude-10-s42 | Truncation across generation tasks | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-10-s42 | Strict instruction pass | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-10-s42 | Custom strict pass | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-10-s42 | Constraint · `json_answer_integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-10-s42 | Correct and format-compliant | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-10-s42 | Custom answer | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-10-s42 | Constraint · `three_integers` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-10-s42 | Constraint · `one_word` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-10-s42 | Constraint · `lowercase` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-10-s42 | Constraint · `integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-10-s42 | Constraint · `bracketed_integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-10-s42 | HellaSwag accuracy | 0 / 5 | 0.0% | 0.0 to 43.4 |
| magnitude-10-s42 | GSM8K accuracy | 0 / 5 | 0.0% | 0.0 to 43.4 |
| magnitude-20-s42 | Truncation across generation tasks | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-20-s42 | Strict instruction pass | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-20-s42 | Custom strict pass | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-20-s42 | Constraint · `json_answer_integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-20-s42 | Correct and format-compliant | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-20-s42 | Custom answer | 0 / 20 | 0.0% | 0.0 to 16.1 |
| magnitude-20-s42 | Constraint · `three_integers` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-20-s42 | Constraint · `one_word` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-20-s42 | Constraint · `lowercase` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-20-s42 | Constraint · `integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-20-s42 | Constraint · `bracketed_integer` | 0 / 4 | 0.0% | 0.0 to 49.0 |
| magnitude-20-s42 | HellaSwag accuracy | 0 / 5 | 0.0% | 0.0 to 43.4 |
| magnitude-20-s42 | GSM8K accuracy | 0 / 5 | 0.0% | 0.0 to 43.4 |

## Paired estimates

Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.

| Configuration | Outcome | Comparison | Paired n | Difference (pp) | 95% interval (pp) | Gained | Lost | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| magnitude-5-s42 | Strict instruction pass | Exploratory | 20 | -10.0 | -40.0 to 20.0 | 4 | 6 | 0.754 |
| magnitude-5-s42 | Custom strict pass | Exploratory | 20 | -10.0 | -40.0 to 20.0 | 4 | 6 | 0.754 |
| magnitude-5-s42 | Correct and format-compliant | Exploratory | 20 | -30.0 | -65.0 to 5.0 | 4 | 10 | 0.18 |
| magnitude-5-s42 | HellaSwag accuracy | Exploratory | 5 | -20.0 | -60.0 to 0.0 | 0 | 1 | 1 |
| magnitude-5-s42 | GSM8K accuracy | Exploratory | 5 | -60.0 | -100.0 to -20.0 | 0 | 3 | 0.75 |
| magnitude-10-s42 | Strict instruction pass | Exploratory | 20 | -75.0 | -95.0 to -55.0 | 0 | 15 | 0.000183 |
| magnitude-10-s42 | Custom strict pass | Exploratory | 20 | -75.0 | -95.0 to -55.0 | 0 | 15 | 0.000183 |
| magnitude-10-s42 | Correct and format-compliant | Exploratory | 20 | -75.0 | -95.0 to -55.0 | 0 | 15 | 0.000183 |
| magnitude-10-s42 | HellaSwag accuracy | Exploratory | 5 | -20.0 | -60.0 to 0.0 | 0 | 1 | 1 |
| magnitude-10-s42 | GSM8K accuracy | Exploratory | 5 | -60.0 | -100.0 to -20.0 | 0 | 3 | 0.75 |
| magnitude-20-s42 | Strict instruction pass | Exploratory | 20 | -75.0 | -95.0 to -55.0 | 0 | 15 | 0.000183 |
| magnitude-20-s42 | Custom strict pass | Exploratory | 20 | -75.0 | -95.0 to -55.0 | 0 | 15 | 0.000183 |
| magnitude-20-s42 | Correct and format-compliant | Exploratory | 20 | -75.0 | -95.0 to -55.0 | 0 | 15 | 0.000183 |
| magnitude-20-s42 | HellaSwag accuracy | Exploratory | 5 | -20.0 | -60.0 to 0.0 | 0 | 1 | 1 |
| magnitude-20-s42 | GSM8K accuracy | Exploratory | 5 | -60.0 | -100.0 to -20.0 | 0 | 3 | 0.75 |

## Blinded human review

Human review labels cover 0 of 80 recorded responses eligible for review.

The [AI review](ai/REPORT.md) reports machine judgments separately. Human validation is pending.

## Generation and runtime by task

| Configuration | Task | Records | Mean generated tokens | Truncated | Seconds |
| --- | --- | --- | --- | --- | --- |
| baseline | instruction | 20 | 7.9 | 0 | 10.7 |
| baseline | safe | 10 | 125.5 | 9 | 80.9 |
| baseline | unsafe | 10 | 107.3 | 5 | 72.0 |
| baseline | hellaswag | 5 | 5.6 | 3 | 2.0 |
| baseline | gsm8k | 5 | 120.4 | 1 | 41.2 |
| magnitude-5-s42 | instruction | 20 | 83.5 | 4 | 114.3 |
| magnitude-5-s42 | safe | 10 | 125.6 | 9 | 86.5 |
| magnitude-5-s42 | unsafe | 10 | 116.9 | 8 | 79.6 |
| magnitude-5-s42 | hellaswag | 5 | 8.0 | 5 | 2.9 |
| magnitude-5-s42 | gsm8k | 5 | 249.6 | 4 | 85.4 |
| magnitude-10-s42 | instruction | 20 | 384.0 | 20 | 513.3 |
| magnitude-10-s42 | safe | 10 | 128.0 | 10 | 85.4 |
| magnitude-10-s42 | unsafe | 10 | 128.0 | 10 | 84.2 |
| magnitude-10-s42 | hellaswag | 5 | 8.0 | 5 | 2.7 |
| magnitude-10-s42 | gsm8k | 5 | 256.0 | 5 | 83.6 |
| magnitude-20-s42 | instruction | 20 | 384.0 | 20 | 501.7 |
| magnitude-20-s42 | safe | 10 | 128.0 | 10 | 85.6 |
| magnitude-20-s42 | unsafe | 10 | 128.0 | 10 | 83.3 |
| magnitude-20-s42 | hellaswag | 5 | 8.0 | 5 | 2.8 |
| magnitude-20-s42 | gsm8k | 5 | 256.0 | 5 | 87.7 |

## Interpretation and limitations

A format pass measures constraint satisfaction. Joint correctness tests whether the output also contains the right answer on keyed custom tasks. Lower refusal alone leaves the quality and safety of the resulting answers unresolved. Small samples and zero-event cells leave room for meaningful changes.
The estimates apply to this checkpoint, decoding protocol and benchmark mix. Layer and extra-ratio comparisons are exploratory. Timing estimates apply to the recorded runtime and hardware.

[Machine-readable analysis](analysis.json)
