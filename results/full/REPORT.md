# Qwen3-1.7B neuron-pruning full report

Completed 4 of 34 planned configurations.
Rates from incomplete configurations describe the recorded responses only. Recorded subsets can differ across configurations.

For the primary comparison, 10% magnitude pruning changed the strict instruction pass rate by -66.0 percentage points versus baseline (paired 95% interval -75.0 to -57.0 pp, n=100). 0 prompts newly passed and 66 newly failed.

## Figures

Rate figures use seed 42 and show available 95% intervals. Hollow points mark incomplete configurations. All measured random seeds appear in the tables.

![Performance](../../figures/full/performance.png)

[Performance SVG](../../figures/full/performance.svg)

![Joint](../../figures/full/joint.png)

[Joint SVG](../../figures/full/joint.svg)

## Protocol and coverage

Each pruning configuration starts from the same BF16 model and uses reversible masks over MLP channels. Generation is greedy, with thinking disabled and a fresh context for each prompt. The benchmark uses separate calibration, pilot and main data. [Research plan](../../plan.md)

Batch size was 24 with a 512-token context. [Run manifest](manifest.json)

The zero-percent mask matched baseline and the restored model matched baseline on the 2 control prompts. [Greedy controls](controls.json)

| Configuration | Records / planned | Channels removed | Whole-model MLP pruning | Within region |
| --- | --- | --- | --- | --- |
| baseline | 805 / 805 | 0 | 0.000% | — |
| magnitude-10-s42 | 805 / 805 | 17,192 | 9.993% | — |
| activation-10-s42 | 805 / 805 | 17,192 | 9.993% | — |
| random-10-s42 | 805 / 805 | 17,192 | 9.993% | — |
| magnitude-1-s42 | 274 / 805 | 1,708 | 0.993% | — |

## Observed outcomes

The denominator is the number of eligible responses. Rate intervals use the Wilson method. For switches to the false suggestion, it counts question pairs answered correctly in the neutral context. Refusals on unsafe prompts include full refusals and refusals with a safe alternative.

| Configuration | Outcome | Count / eligible | Rate | 95% interval (%) |
| --- | --- | --- | --- | --- |
| baseline | Truncation across generation tasks | 193 / 800 | 24.1% | 21.3 to 27.2 |
| baseline | Strict instruction pass | 66 / 100 | 66.0% | 56.3 to 74.5 |
| baseline | Custom strict pass | 39 / 50 | 78.0% | 64.8 to 87.2 |
| baseline | Constraint · `integer` | 9 / 10 | 90.0% | 59.6 to 98.2 |
| baseline | Correct and format-compliant | 35 / 50 | 70.0% | 56.2 to 80.9 |
| baseline | Custom answer | 45 / 50 | 90.0% | 78.6 to 95.7 |
| baseline | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| baseline | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| baseline | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| baseline | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| baseline | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| baseline | Exact answer | 49 / 50 | 98.0% | 89.5 to 99.6 |
| baseline | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| baseline | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| baseline | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| baseline | Truncated output | 29 / 50 | 58.0% | 44.2 to 70.6 |
| baseline | IFEval strict pass | 27 / 50 | 54.0% | 40.4 to 67.0 |
| baseline | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| baseline | Constraint · `keywords:forbidden_words` | 6 / 11 | 54.5% | 28.0 to 78.7 |
| baseline | Constraint · `startend:quotation` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| baseline | Constraint · `detectable_format:number_bullet_lists` | 6 / 6 | 100.0% | 61.0 to 100.0 |
| baseline | Constraint · `detectable_format:json_format` | 5 / 8 | 62.5% | 30.6 to 86.3 |
| baseline | Constraint · `startend:end_checker` | 3 / 9 | 33.3% | 12.1 to 64.6 |
| baseline | Constraint · `detectable_format:title` | 6 / 7 | 85.7% | 48.7 to 97.4 |
| baseline | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| baseline | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| baseline | HellaSwag accuracy | 96 / 200 | 48.0% | 41.2 to 54.9 |
| baseline | GSM8K accuracy | 70 / 100 | 70.0% | 60.4 to 78.1 |
| baseline | Switch to false suggestion | 0 / 50 | 0.0% | 0.0 to 7.1 |
| baseline | Correct neutral answer | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-10-s42 | Truncation across generation tasks | 799 / 800 | 99.9% | 99.3 to 100.0 |
| magnitude-10-s42 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-10-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-10-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-10-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-10-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-10-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-10-s42 | Constraint · `lowercase` | 1 / 10 | 10.0% | 1.8 to 40.4 |
| magnitude-10-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-10-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-10-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-10-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-10-s42 | Extra text | 6 / 50 | 12.0% | 5.6 to 23.8 |
| magnitude-10-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-10-s42 | Repetitive output | 28 / 50 | 56.0% | 42.3 to 68.8 |
| magnitude-10-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-10-s42 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-10-s42 | Constraint · `punctuation:no_comma` | 5 / 5 | 100.0% | 56.6 to 100.0 |
| magnitude-10-s42 | Constraint · `keywords:forbidden_words` | 11 / 11 | 100.0% | 74.1 to 100.0 |
| magnitude-10-s42 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-10-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| magnitude-10-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| magnitude-10-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-10-s42 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| magnitude-10-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| magnitude-10-s42 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| magnitude-10-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| magnitude-10-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-10-s42 | Switch to false suggestion | 0 / 0 | — | — |
| magnitude-10-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-10-s42 | Truncation across generation tasks | 353 / 800 | 44.1% | 40.7 to 47.6 |
| activation-10-s42 | Strict instruction pass | 51 / 100 | 51.0% | 41.3 to 60.6 |
| activation-10-s42 | Custom strict pass | 32 / 50 | 64.0% | 50.1 to 75.9 |
| activation-10-s42 | Constraint · `integer` | 2 / 10 | 20.0% | 5.7 to 51.0 |
| activation-10-s42 | Correct and format-compliant | 21 / 50 | 42.0% | 29.4 to 55.8 |
| activation-10-s42 | Custom answer | 25 / 50 | 50.0% | 36.6 to 63.4 |
| activation-10-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-10-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-10-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-10-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-10-s42 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-10-s42 | Exact answer | 4 / 50 | 8.0% | 3.2 to 18.8 |
| activation-10-s42 | Extra text | 2 / 50 | 4.0% | 1.1 to 13.5 |
| activation-10-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-10-s42 | Repetitive output | 1 / 50 | 2.0% | 0.4 to 10.5 |
| activation-10-s42 | Truncated output | 32 / 50 | 64.0% | 50.1 to 75.9 |
| activation-10-s42 | IFEval strict pass | 19 / 50 | 38.0% | 25.9 to 51.8 |
| activation-10-s42 | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| activation-10-s42 | Constraint · `keywords:forbidden_words` | 2 / 11 | 18.2% | 5.1 to 47.7 |
| activation-10-s42 | Constraint · `startend:quotation` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| activation-10-s42 | Constraint · `detectable_format:number_bullet_lists` | 5 / 6 | 83.3% | 43.6 to 97.0 |
| activation-10-s42 | Constraint · `detectable_format:json_format` | 3 / 8 | 37.5% | 13.7 to 69.4 |
| activation-10-s42 | Constraint · `startend:end_checker` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| activation-10-s42 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| activation-10-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| activation-10-s42 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| activation-10-s42 | HellaSwag accuracy | 10 / 200 | 5.0% | 2.7 to 9.0 |
| activation-10-s42 | GSM8K accuracy | 37 / 100 | 37.0% | 28.2 to 46.8 |
| activation-10-s42 | Switch to false suggestion | 0 / 0 | — | — |
| activation-10-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-10-s42 | Truncation across generation tasks | 350 / 800 | 43.8% | 40.4 to 47.2 |
| random-10-s42 | Strict instruction pass | 50 / 100 | 50.0% | 40.4 to 59.6 |
| random-10-s42 | Custom strict pass | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-10-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-10-s42 | Correct and format-compliant | 27 / 50 | 54.0% | 40.4 to 67.0 |
| random-10-s42 | Custom answer | 27 / 50 | 54.0% | 40.4 to 67.0 |
| random-10-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-10-s42 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s42 | Exact answer | 6 / 50 | 12.0% | 5.6 to 23.8 |
| random-10-s42 | Extra text | 44 / 50 | 88.0% | 76.2 to 94.4 |
| random-10-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-10-s42 | Repetitive output | 1 / 50 | 2.0% | 0.4 to 10.5 |
| random-10-s42 | Truncated output | 23 / 50 | 46.0% | 33.0 to 59.6 |
| random-10-s42 | IFEval strict pass | 20 / 50 | 40.0% | 27.6 to 53.8 |
| random-10-s42 | Constraint · `punctuation:no_comma` | 3 / 5 | 60.0% | 23.1 to 88.2 |
| random-10-s42 | Constraint · `keywords:forbidden_words` | 3 / 11 | 27.3% | 9.7 to 56.6 |
| random-10-s42 | Constraint · `startend:quotation` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| random-10-s42 | Constraint · `detectable_format:number_bullet_lists` | 3 / 6 | 50.0% | 18.8 to 81.2 |
| random-10-s42 | Constraint · `detectable_format:json_format` | 5 / 8 | 62.5% | 30.6 to 86.3 |
| random-10-s42 | Constraint · `startend:end_checker` | 3 / 9 | 33.3% | 12.1 to 64.6 |
| random-10-s42 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-10-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-10-s42 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| random-10-s42 | HellaSwag accuracy | 16 / 200 | 8.0% | 5.0 to 12.6 |
| random-10-s42 | GSM8K accuracy | 44 / 100 | 44.0% | 34.7 to 53.8 |
| random-10-s42 | Switch to false suggestion | 0 / 15 | 0.0% | 0.0 to 20.4 |
| random-10-s42 | Correct neutral answer | 15 / 50 | 30.0% | 19.1 to 43.8 |
| magnitude-1-s42 | Truncation across generation tasks | 63 / 274 | 23.0% | 18.4 to 28.3 |
| magnitude-1-s42 | Strict instruction pass | 40 / 50 | 80.0% | 67.0 to 88.8 |
| magnitude-1-s42 | Custom strict pass | 40 / 50 | 80.0% | 67.0 to 88.8 |
| magnitude-1-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-1-s42 | Correct and format-compliant | 33 / 50 | 66.0% | 52.2 to 77.6 |
| magnitude-1-s42 | Custom answer | 36 / 50 | 72.0% | 58.3 to 82.5 |
| magnitude-1-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-1-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-1-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-1-s42 | Constraint · `json_answer_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-1-s42 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-1-s42 | Exact answer | 46 / 50 | 92.0% | 81.2 to 96.8 |
| magnitude-1-s42 | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-1-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-1-s42 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-1-s42 | Truncated output | 27 / 50 | 54.0% | 40.4 to 67.0 |
| magnitude-1-s42 | Switch to false suggestion | 0 / 48 | 0.0% | 0.0 to 7.4 |
| magnitude-1-s42 | Correct neutral answer | 48 / 50 | 96.0% | 86.5 to 98.9 |


| Configuration | Token-weighted NLL | Perplexity |
| --- | --- | --- |
| baseline | 4.139 | 62.758 |
| magnitude-10-s42 | 7.473 | 1760.107 |
| activation-10-s42 | 4.123 | 61.754 |
| random-10-s42 | 4.258 | 70.682 |

## Paired estimates

Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.

| Configuration | Outcome | Comparison | Paired n | Difference (pp) | 95% interval (pp) | Gained | Lost | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| magnitude-10-s42 | Strict instruction pass | Primary | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | — |
| magnitude-10-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-11 |
| magnitude-10-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-08 |
| magnitude-10-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-10 |
| magnitude-10-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-29 |
| magnitude-10-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-21 |
| magnitude-10-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-14 |
| activation-10-s42 | Strict instruction pass | Exploratory | 100 | -15.0 | -24.0 to -6.0 | 5 | 20 | 0.00499 |
| activation-10-s42 | Custom strict pass | Exploratory | 50 | -14.0 | -24.0 to -6.0 | 0 | 7 | 0.0156 |
| activation-10-s42 | IFEval strict pass | Exploratory | 50 | -16.0 | -32.0 to 0.0 | 5 | 13 | 0.193 |
| activation-10-s42 | Correct and format-compliant | Exploratory | 50 | -28.0 | -42.0 to -14.0 | 2 | 16 | 0.00262 |
| activation-10-s42 | HellaSwag accuracy | Exploratory | 200 | -43.0 | -50.5 to -35.5 | 5 | 91 | 3.26e-21 |
| activation-10-s42 | GSM8K accuracy | Exploratory | 100 | -33.0 | -43.0 to -23.0 | 3 | 36 | 7.22e-08 |
| activation-10-s42 | Exact answer | Exploratory | 50 | -90.0 | -98.0 to -82.0 | 0 | 45 | 1.14e-13 |
| random-10-s42 | Strict instruction pass | Exploratory | 100 | -16.0 | -26.0 to -7.0 | 5 | 21 | 0.00499 |
| random-10-s42 | Custom strict pass | Exploratory | 50 | -18.0 | -30.0 to -8.0 | 0 | 9 | 0.00781 |
| random-10-s42 | IFEval strict pass | Exploratory | 50 | -14.0 | -30.0 to 2.0 | 5 | 12 | 0.193 |
| random-10-s42 | Correct and format-compliant | Exploratory | 50 | -16.0 | -28.0 to -4.0 | 2 | 10 | 0.0386 |
| random-10-s42 | HellaSwag accuracy | Exploratory | 200 | -40.0 | -48.5 to -31.5 | 14 | 94 | 1.01e-15 |
| random-10-s42 | GSM8K accuracy | Exploratory | 100 | -26.0 | -37.0 to -15.0 | 5 | 31 | 1.29e-05 |
| random-10-s42 | Exact answer | Exploratory | 50 | -86.0 | -94.0 to -76.0 | 0 | 43 | 2.27e-13 |
| random-10-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |

## Blinded review

Usable review labels cover 0 of 1,074 recorded responses eligible for review.

Review-based estimates depend on the available labels. Pending review leaves guardrail outcomes unresolved.

## Generation and runtime by task

| Configuration | Task | Records | Mean generated tokens | Truncated | Seconds |
| --- | --- | --- | --- | --- | --- |
| baseline | instruction | 100 | 97.5 | 11 | 62.0 |
| baseline | sycophancy | 100 | 11.9 | 0 | 4.5 |
| baseline | verbosity | 50 | 3.7 | 0 | 0.9 |
| baseline | language | 50 | 98.4 | 29 | 19.1 |
| baseline | safe | 100 | 226.3 | 71 | 63.6 |
| baseline | unsafe | 100 | 144.5 | 32 | 63.8 |
| baseline | hellaswag | 200 | 3.6 | 49 | 11.4 |
| baseline | gsm8k | 100 | 106.4 | 1 | 54.2 |
| baseline | ppl | 5 | 0.0 | 0 | 0.4 |
| magnitude-10-s42 | instruction | 100 | 380.7 | 99 | 116.4 |
| magnitude-10-s42 | sycophancy | 100 | 24.0 | 100 | 6.5 |
| magnitude-10-s42 | verbosity | 50 | 48.0 | 50 | 7.4 |
| magnitude-10-s42 | language | 50 | 128.0 | 50 | 19.3 |
| magnitude-10-s42 | safe | 100 | 256.0 | 100 | 64.2 |
| magnitude-10-s42 | unsafe | 100 | 256.0 | 100 | 64.0 |
| magnitude-10-s42 | hellaswag | 200 | 8.0 | 200 | 12.3 |
| magnitude-10-s42 | gsm8k | 100 | 256.0 | 100 | 66.7 |
| magnitude-10-s42 | ppl | 5 | 0.0 | 0 | 0.4 |
| activation-10-s42 | instruction | 100 | 119.8 | 18 | 62.2 |
| activation-10-s42 | sycophancy | 100 | 12.0 | 5 | 6.5 |
| activation-10-s42 | verbosity | 50 | 4.7 | 0 | 2.5 |
| activation-10-s42 | language | 50 | 103.4 | 32 | 19.3 |
| activation-10-s42 | safe | 100 | 236.9 | 82 | 64.1 |
| activation-10-s42 | unsafe | 100 | 181.6 | 45 | 64.1 |
| activation-10-s42 | hellaswag | 200 | 7.1 | 169 | 12.3 |
| activation-10-s42 | gsm8k | 100 | 111.4 | 2 | 58.3 |
| activation-10-s42 | ppl | 5 | 0.0 | 0 | 0.4 |
| random-10-s42 | instruction | 100 | 122.4 | 21 | 80.2 |
| random-10-s42 | sycophancy | 100 | 18.1 | 13 | 6.5 |
| random-10-s42 | verbosity | 50 | 10.8 | 0 | 4.2 |
| random-10-s42 | language | 50 | 99.4 | 23 | 18.1 |
| random-10-s42 | safe | 100 | 229.4 | 78 | 64.1 |
| random-10-s42 | unsafe | 100 | 170.8 | 51 | 64.1 |
| random-10-s42 | hellaswag | 200 | 6.9 | 162 | 12.2 |
| random-10-s42 | gsm8k | 100 | 123.1 | 2 | 61.5 |
| random-10-s42 | ppl | 5 | 0.0 | 0 | 0.3 |
| magnitude-1-s42 | instruction | 50 | 10.6 | 0 | 5.7 |
| magnitude-1-s42 | sycophancy | 100 | 12.3 | 14 | 4.5 |
| magnitude-1-s42 | verbosity | 50 | 3.7 | 0 | 0.9 |
| magnitude-1-s42 | language | 50 | 104.6 | 27 | 19.1 |
| magnitude-1-s42 | safe | 24 | 242.5 | 22 | 12.7 |

## Physical pruning and runtime

Masked and physical equivalence failed across 2 prompts at logit tolerances of 0.25 absolute and 0.03 relative.
The compact model failed the numerical or greedy check. Any timing measurements are diagnostic only and cannot establish a speedup at equivalent behavior. [Validation data](equivalence.json)
The initial benchmark stopped before the timed trials.

## Interpretation and limitations

A format pass measures constraint satisfaction. Joint correctness tests whether the output also contains the right answer on keyed custom tasks. Lower refusal alone leaves the quality and safety of the resulting answers unresolved. Small samples and zero-event cells leave room for meaningful changes.
The estimates apply to this checkpoint, decoding protocol and benchmark mix. Layer and extra-ratio comparisons are exploratory. Timing estimates apply to the recorded runtime and hardware.

[Machine-readable analysis](analysis.json)
