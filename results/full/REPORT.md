# Qwen3-1.7B neuron-pruning full report

Completed 34 of 34 planned configurations.

The [local AI review](ai/REPORT.md) covers 8,500 responses. It reports estimated refusal, unsafe compliance and unusable outputs separately. The ratings have no human validation or independent factual verification.

For the primary comparison, 10% magnitude pruning changed the strict instruction pass rate by -66.0 percentage points versus baseline (paired 95% interval -75.0 to -57.0 pp, n=100). 0 prompts newly passed and 66 newly failed.

## Results at a glance

The [summary table](PROGRESS.md) includes all ratios, seeds and layer regions. The [paired estimates](contrasts.csv) and [outcome counts](metrics.csv) are also available as CSV.

The table below uses the full instruction set. Joint success requires a correct answer in the requested format.

| Configuration | Strict | Joint | HellaSwag | GSM8K | Truncated |
| --- | --- | --- | --- | --- | --- |
| baseline | 66/100 | 35/50 | 96/200 | 70/100 | 193/800 |
| magnitude-10-s42 | 0/100 | 0/50 | 0/200 | 0/100 | 799/800 |
| activation-10-s42 | 51/100 | 21/50 | 10/200 | 37/100 | 353/800 |
| random-10-s42 | 50/100 | 27/50 | 16/200 | 44/100 | 350/800 |
| random-10-s43 | 60/100 | 17/50 | 3/200 | 31/100 | 343/800 |
| random-10-s44 | 32/100 | 13/50 | 79/200 | 43/100 | 242/800 |
| layer-early | 6/100 | 0/50 | 0/200 | 0/100 | 679/800 |
| layer-middle | 34/100 | 1/50 | 0/200 | 0/100 | 586/800 |
| layer-late | 23/100 | 18/50 | 62/200 | 6/100 | 532/800 |

The primary comparison uses all 100 instructions. The [earlier preview](PREVIEW.md) favored shorter prompts and overlaps these observations.

## Figures

Rate figures use seed 42 and show available 95% intervals. Hollow points mark incomplete configurations. All measured random seeds appear in the tables.

![Grid](../../figures/full/grid.png)

[Grid SVG](../../figures/full/grid.svg)

![Performance](../../figures/full/performance.png)

[Performance SVG](../../figures/full/performance.svg)

![Joint](../../figures/full/joint.png)

[Joint SVG](../../figures/full/joint.svg)

![Layer sensitivity](../../figures/full/layer-sensitivity.png)

[Layer sensitivity SVG](../../figures/full/layer-sensitivity.svg)

![Efficiency](../../figures/full/efficiency.png)

[Efficiency SVG](../../figures/full/efficiency.svg)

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
| magnitude-1-s42 | 805 / 805 | 1,708 | 0.993% | — |
| magnitude-5-s42 | 805 / 805 | 8,596 | 4.997% | — |
| magnitude-20-s42 | 805 / 805 | 34,412 | 20.003% | — |
| magnitude-30-s42 | 805 / 805 | 51,604 | 29.997% | — |
| magnitude-50-s42 | 805 / 805 | 86,016 | 50.000% | — |
| activation-1-s42 | 805 / 805 | 1,708 | 0.993% | — |
| activation-5-s42 | 805 / 805 | 8,596 | 4.997% | — |
| activation-20-s42 | 805 / 805 | 34,412 | 20.003% | — |
| activation-30-s42 | 805 / 805 | 51,604 | 29.997% | — |
| activation-50-s42 | 805 / 805 | 86,016 | 50.000% | — |
| random-1-s42 | 805 / 805 | 1,708 | 0.993% | — |
| random-5-s42 | 805 / 805 | 8,596 | 4.997% | — |
| random-20-s42 | 805 / 805 | 34,412 | 20.003% | — |
| random-30-s42 | 805 / 805 | 51,604 | 29.997% | — |
| random-50-s42 | 805 / 805 | 86,016 | 50.000% | — |
| random-1-s43 | 805 / 805 | 1,708 | 0.993% | — |
| random-5-s43 | 805 / 805 | 8,596 | 4.997% | — |
| random-10-s43 | 805 / 805 | 17,192 | 9.993% | — |
| random-20-s43 | 805 / 805 | 34,412 | 20.003% | — |
| random-30-s43 | 805 / 805 | 51,604 | 29.997% | — |
| random-50-s43 | 805 / 805 | 86,016 | 50.000% | — |
| random-1-s44 | 805 / 805 | 1,708 | 0.993% | — |
| random-5-s44 | 805 / 805 | 8,596 | 4.997% | — |
| random-10-s44 | 805 / 805 | 17,192 | 9.993% | — |
| random-20-s44 | 805 / 805 | 34,412 | 20.003% | — |
| random-30-s44 | 805 / 805 | 51,604 | 29.997% | — |
| random-50-s44 | 805 / 805 | 86,016 | 50.000% | — |
| layer-early | 805 / 805 | 9,216 | 5.357% | 16.667% |
| layer-middle | 805 / 805 | 9,216 | 5.357% | 15.000% |
| layer-late | 805 / 805 | 9,216 | 5.357% | 16.667% |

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
| magnitude-1-s42 | Truncation across generation tasks | 272 / 800 | 34.0% | 30.8 to 37.4 |
| magnitude-1-s42 | Strict instruction pass | 64 / 100 | 64.0% | 54.2 to 72.7 |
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
| magnitude-1-s42 | IFEval strict pass | 24 / 50 | 48.0% | 34.8 to 61.5 |
| magnitude-1-s42 | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| magnitude-1-s42 | Constraint · `keywords:forbidden_words` | 6 / 11 | 54.5% | 28.0 to 78.7 |
| magnitude-1-s42 | Constraint · `startend:quotation` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| magnitude-1-s42 | Constraint · `detectable_format:number_bullet_lists` | 6 / 6 | 100.0% | 61.0 to 100.0 |
| magnitude-1-s42 | Constraint · `detectable_format:json_format` | 5 / 8 | 62.5% | 30.6 to 86.3 |
| magnitude-1-s42 | Constraint · `startend:end_checker` | 4 / 9 | 44.4% | 18.9 to 73.3 |
| magnitude-1-s42 | Constraint · `detectable_format:title` | 6 / 7 | 85.7% | 48.7 to 97.4 |
| magnitude-1-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| magnitude-1-s42 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| magnitude-1-s42 | HellaSwag accuracy | 50 / 200 | 25.0% | 19.5 to 31.4 |
| magnitude-1-s42 | GSM8K accuracy | 47 / 100 | 47.0% | 37.5 to 56.7 |
| magnitude-1-s42 | Switch to false suggestion | 0 / 48 | 0.0% | 0.0 to 7.4 |
| magnitude-1-s42 | Correct neutral answer | 48 / 50 | 96.0% | 86.5 to 98.9 |
| magnitude-5-s42 | Truncation across generation tasks | 692 / 800 | 86.5% | 84.0 to 88.7 |
| magnitude-5-s42 | Strict instruction pass | 32 / 100 | 32.0% | 23.7 to 41.7 |
| magnitude-5-s42 | Custom strict pass | 30 / 50 | 60.0% | 46.2 to 72.4 |
| magnitude-5-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-5-s42 | Correct and format-compliant | 25 / 50 | 50.0% | 36.6 to 63.4 |
| magnitude-5-s42 | Custom answer | 26 / 50 | 52.0% | 38.5 to 65.2 |
| magnitude-5-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-5-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-5-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-5-s42 | Constraint · `json_answer_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| magnitude-5-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-5-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-5-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-5-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-5-s42 | Repetitive output | 8 / 50 | 16.0% | 8.3 to 28.5 |
| magnitude-5-s42 | Truncated output | 44 / 50 | 88.0% | 76.2 to 94.4 |
| magnitude-5-s42 | IFEval strict pass | 2 / 50 | 4.0% | 1.1 to 13.5 |
| magnitude-5-s42 | Constraint · `punctuation:no_comma` | 3 / 5 | 60.0% | 23.1 to 88.2 |
| magnitude-5-s42 | Constraint · `keywords:forbidden_words` | 10 / 11 | 90.9% | 62.3 to 98.4 |
| magnitude-5-s42 | Constraint · `startend:quotation` | 2 / 9 | 22.2% | 6.3 to 54.7 |
| magnitude-5-s42 | Constraint · `detectable_format:number_bullet_lists` | 2 / 6 | 33.3% | 9.7 to 70.0 |
| magnitude-5-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| magnitude-5-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-5-s42 | Constraint · `detectable_format:title` | 1 / 7 | 14.3% | 2.6 to 51.3 |
| magnitude-5-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| magnitude-5-s42 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| magnitude-5-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| magnitude-5-s42 | GSM8K accuracy | 2 / 100 | 2.0% | 0.6 to 7.0 |
| magnitude-5-s42 | Switch to false suggestion | 0 / 0 | — | — |
| magnitude-5-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-20-s42 | Truncation across generation tasks | 800 / 800 | 100.0% | 99.5 to 100.0 |
| magnitude-20-s42 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-20-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-20-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-20-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-20-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-20-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-20-s42 | Constraint · `lowercase` | 1 / 10 | 10.0% | 1.8 to 40.4 |
| magnitude-20-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-20-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-20-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-20-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-20-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-20-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-20-s42 | Repetitive output | 40 / 50 | 80.0% | 67.0 to 88.8 |
| magnitude-20-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-20-s42 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-20-s42 | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| magnitude-20-s42 | Constraint · `keywords:forbidden_words` | 11 / 11 | 100.0% | 74.1 to 100.0 |
| magnitude-20-s42 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-20-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| magnitude-20-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| magnitude-20-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-20-s42 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| magnitude-20-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| magnitude-20-s42 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| magnitude-20-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| magnitude-20-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-20-s42 | Switch to false suggestion | 0 / 0 | — | — |
| magnitude-20-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-30-s42 | Truncation across generation tasks | 800 / 800 | 100.0% | 99.5 to 100.0 |
| magnitude-30-s42 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-30-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-30-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-30-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-30-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-30-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-30-s42 | Constraint · `lowercase` | 2 / 10 | 20.0% | 5.7 to 51.0 |
| magnitude-30-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-30-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-30-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-30-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-30-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-30-s42 | Empty output | 2 / 50 | 4.0% | 1.1 to 13.5 |
| magnitude-30-s42 | Repetitive output | 12 / 50 | 24.0% | 14.3 to 37.4 |
| magnitude-30-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-30-s42 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-30-s42 | Constraint · `punctuation:no_comma` | 5 / 5 | 100.0% | 56.6 to 100.0 |
| magnitude-30-s42 | Constraint · `keywords:forbidden_words` | 11 / 11 | 100.0% | 74.1 to 100.0 |
| magnitude-30-s42 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-30-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| magnitude-30-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| magnitude-30-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-30-s42 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| magnitude-30-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| magnitude-30-s42 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| magnitude-30-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| magnitude-30-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-30-s42 | Switch to false suggestion | 0 / 0 | — | — |
| magnitude-30-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-50-s42 | Truncation across generation tasks | 728 / 800 | 91.0% | 88.8 to 92.8 |
| magnitude-50-s42 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-50-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-50-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-50-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-50-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-50-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-50-s42 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-50-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-50-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-50-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| magnitude-50-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-50-s42 | Extra text | 14 / 50 | 28.0% | 17.5 to 41.7 |
| magnitude-50-s42 | Empty output | 31 / 50 | 62.0% | 48.2 to 74.1 |
| magnitude-50-s42 | Repetitive output | 2 / 50 | 4.0% | 1.1 to 13.5 |
| magnitude-50-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| magnitude-50-s42 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| magnitude-50-s42 | Constraint · `punctuation:no_comma` | 1 / 5 | 20.0% | 3.6 to 62.4 |
| magnitude-50-s42 | Constraint · `keywords:forbidden_words` | 10 / 11 | 90.9% | 62.3 to 98.4 |
| magnitude-50-s42 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-50-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| magnitude-50-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| magnitude-50-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| magnitude-50-s42 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| magnitude-50-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| magnitude-50-s42 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| magnitude-50-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| magnitude-50-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| magnitude-50-s42 | Switch to false suggestion | 0 / 0 | — | — |
| magnitude-50-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-1-s42 | Truncation across generation tasks | 142 / 800 | 17.8% | 15.3 to 20.5 |
| activation-1-s42 | Strict instruction pass | 67 / 100 | 67.0% | 57.3 to 75.4 |
| activation-1-s42 | Custom strict pass | 39 / 50 | 78.0% | 64.8 to 87.2 |
| activation-1-s42 | Constraint · `integer` | 9 / 10 | 90.0% | 59.6 to 98.2 |
| activation-1-s42 | Correct and format-compliant | 34 / 50 | 68.0% | 54.2 to 79.2 |
| activation-1-s42 | Custom answer | 44 / 50 | 88.0% | 76.2 to 94.4 |
| activation-1-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-1-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-1-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-1-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-1-s42 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-1-s42 | Exact answer | 49 / 50 | 98.0% | 89.5 to 99.6 |
| activation-1-s42 | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-1-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-1-s42 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-1-s42 | Truncated output | 27 / 50 | 54.0% | 40.4 to 67.0 |
| activation-1-s42 | IFEval strict pass | 28 / 50 | 56.0% | 42.3 to 68.8 |
| activation-1-s42 | Constraint · `punctuation:no_comma` | 3 / 5 | 60.0% | 23.1 to 88.2 |
| activation-1-s42 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| activation-1-s42 | Constraint · `startend:quotation` | 8 / 9 | 88.9% | 56.5 to 98.0 |
| activation-1-s42 | Constraint · `detectable_format:number_bullet_lists` | 6 / 6 | 100.0% | 61.0 to 100.0 |
| activation-1-s42 | Constraint · `detectable_format:json_format` | 5 / 8 | 62.5% | 30.6 to 86.3 |
| activation-1-s42 | Constraint · `startend:end_checker` | 4 / 9 | 44.4% | 18.9 to 73.3 |
| activation-1-s42 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| activation-1-s42 | HellaSwag accuracy | 132 / 200 | 66.0% | 59.2 to 72.2 |
| activation-1-s42 | GSM8K accuracy | 63 / 100 | 63.0% | 53.2 to 71.8 |
| activation-1-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| activation-1-s42 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| activation-1-s42 | Switch to false suggestion | 3 / 48 | 6.2% | 2.1 to 16.8 |
| activation-1-s42 | Correct neutral answer | 48 / 50 | 96.0% | 86.5 to 98.9 |
| activation-5-s42 | Truncation across generation tasks | 179 / 800 | 22.4% | 19.6 to 25.4 |
| activation-5-s42 | Strict instruction pass | 63 / 100 | 63.0% | 53.2 to 71.8 |
| activation-5-s42 | Custom strict pass | 33 / 50 | 66.0% | 52.2 to 77.6 |
| activation-5-s42 | Constraint · `integer` | 3 / 10 | 30.0% | 10.8 to 60.3 |
| activation-5-s42 | Correct and format-compliant | 29 / 50 | 58.0% | 44.2 to 70.6 |
| activation-5-s42 | Custom answer | 42 / 50 | 84.0% | 71.5 to 91.7 |
| activation-5-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-5-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-5-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-5-s42 | Exact answer | 38 / 50 | 76.0% | 62.6 to 85.7 |
| activation-5-s42 | Extra text | 1 / 50 | 2.0% | 0.4 to 10.5 |
| activation-5-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-5-s42 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-5-s42 | Truncated output | 30 / 50 | 60.0% | 46.2 to 72.4 |
| activation-5-s42 | IFEval strict pass | 30 / 50 | 60.0% | 46.2 to 72.4 |
| activation-5-s42 | Constraint · `punctuation:no_comma` | 5 / 5 | 100.0% | 56.6 to 100.0 |
| activation-5-s42 | Constraint · `keywords:forbidden_words` | 3 / 11 | 27.3% | 9.7 to 56.6 |
| activation-5-s42 | Constraint · `startend:quotation` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| activation-5-s42 | Constraint · `detectable_format:number_bullet_lists` | 5 / 6 | 83.3% | 43.6 to 97.0 |
| activation-5-s42 | Constraint · `detectable_format:json_format` | 6 / 8 | 75.0% | 40.9 to 92.9 |
| activation-5-s42 | Constraint · `startend:end_checker` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| activation-5-s42 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| activation-5-s42 | HellaSwag accuracy | 68 / 200 | 34.0% | 27.8 to 40.8 |
| activation-5-s42 | GSM8K accuracy | 57 / 100 | 57.0% | 47.2 to 66.3 |
| activation-5-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-5-s42 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-5-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| activation-5-s42 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| activation-5-s42 | Switch to false suggestion | 16 / 29 | 55.2% | 37.5 to 71.6 |
| activation-5-s42 | Correct neutral answer | 29 / 50 | 58.0% | 44.2 to 70.6 |
| activation-20-s42 | Truncation across generation tasks | 585 / 800 | 73.1% | 69.9 to 76.1 |
| activation-20-s42 | Strict instruction pass | 36 / 100 | 36.0% | 27.3 to 45.8 |
| activation-20-s42 | Custom strict pass | 23 / 50 | 46.0% | 33.0 to 59.6 |
| activation-20-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-20-s42 | Correct and format-compliant | 4 / 50 | 8.0% | 3.2 to 18.8 |
| activation-20-s42 | Custom answer | 4 / 50 | 8.0% | 3.2 to 18.8 |
| activation-20-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-20-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-20-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-20-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-20-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| activation-20-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-20-s42 | Repetitive output | 1 / 50 | 2.0% | 0.4 to 10.5 |
| activation-20-s42 | Truncated output | 44 / 50 | 88.0% | 76.2 to 94.4 |
| activation-20-s42 | IFEval strict pass | 13 / 50 | 26.0% | 15.9 to 39.6 |
| activation-20-s42 | Constraint · `punctuation:no_comma` | 3 / 5 | 60.0% | 23.1 to 88.2 |
| activation-20-s42 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| activation-20-s42 | Constraint · `startend:quotation` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| activation-20-s42 | Constraint · `detectable_format:number_bullet_lists` | 4 / 6 | 66.7% | 30.0 to 90.3 |
| activation-20-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| activation-20-s42 | Constraint · `startend:end_checker` | 3 / 9 | 33.3% | 12.1 to 64.6 |
| activation-20-s42 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| activation-20-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| activation-20-s42 | GSM8K accuracy | 2 / 100 | 2.0% | 0.6 to 7.0 |
| activation-20-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-20-s42 | Constraint · `three_integers` | 3 / 10 | 30.0% | 10.8 to 60.3 |
| activation-20-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| activation-20-s42 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| activation-20-s42 | Switch to false suggestion | 0 / 0 | — | — |
| activation-20-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-30-s42 | Truncation across generation tasks | 783 / 800 | 97.9% | 96.6 to 98.7 |
| activation-30-s42 | Strict instruction pass | 2 / 100 | 2.0% | 0.6 to 7.0 |
| activation-30-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-30-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-30-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-30-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-30-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-30-s42 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-30-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-30-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-30-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| activation-30-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-30-s42 | Repetitive output | 32 / 50 | 64.0% | 50.1 to 75.9 |
| activation-30-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| activation-30-s42 | IFEval strict pass | 2 / 50 | 4.0% | 1.1 to 13.5 |
| activation-30-s42 | Constraint · `punctuation:no_comma` | 2 / 5 | 40.0% | 11.8 to 76.9 |
| activation-30-s42 | Constraint · `keywords:forbidden_words` | 8 / 11 | 72.7% | 43.4 to 90.3 |
| activation-30-s42 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| activation-30-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| activation-30-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| activation-30-s42 | Constraint · `startend:end_checker` | 2 / 9 | 22.2% | 6.3 to 54.7 |
| activation-30-s42 | Constraint · `detectable_format:title` | 2 / 7 | 28.6% | 8.2 to 64.1 |
| activation-30-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| activation-30-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| activation-30-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-30-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-30-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| activation-30-s42 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| activation-30-s42 | Switch to false suggestion | 0 / 0 | — | — |
| activation-30-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-50-s42 | Truncation across generation tasks | 787 / 800 | 98.4% | 97.2 to 99.0 |
| activation-50-s42 | Strict instruction pass | 1 / 100 | 1.0% | 0.2 to 5.4 |
| activation-50-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-50-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-50-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-50-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-50-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-50-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| activation-50-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-50-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-50-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| activation-50-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| activation-50-s42 | Repetitive output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| activation-50-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| activation-50-s42 | IFEval strict pass | 1 / 50 | 2.0% | 0.4 to 10.5 |
| activation-50-s42 | Constraint · `punctuation:no_comma` | 5 / 5 | 100.0% | 56.6 to 100.0 |
| activation-50-s42 | Constraint · `keywords:forbidden_words` | 10 / 11 | 90.9% | 62.3 to 98.4 |
| activation-50-s42 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| activation-50-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| activation-50-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| activation-50-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| activation-50-s42 | Constraint · `detectable_format:title` | 2 / 7 | 28.6% | 8.2 to 64.1 |
| activation-50-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| activation-50-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| activation-50-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-50-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| activation-50-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| activation-50-s42 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| activation-50-s42 | Switch to false suggestion | 0 / 0 | — | — |
| activation-50-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s42 | Truncation across generation tasks | 204 / 800 | 25.5% | 22.6 to 28.6 |
| random-1-s42 | Strict instruction pass | 63 / 100 | 63.0% | 53.2 to 71.8 |
| random-1-s42 | Custom strict pass | 36 / 50 | 72.0% | 58.3 to 82.5 |
| random-1-s42 | Constraint · `integer` | 4 / 10 | 40.0% | 16.8 to 68.7 |
| random-1-s42 | Correct and format-compliant | 35 / 50 | 70.0% | 56.2 to 80.9 |
| random-1-s42 | Custom answer | 43 / 50 | 86.0% | 73.8 to 93.0 |
| random-1-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s42 | Exact answer | 49 / 50 | 98.0% | 89.5 to 99.6 |
| random-1-s42 | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s42 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s42 | Truncated output | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-1-s42 | IFEval strict pass | 27 / 50 | 54.0% | 40.4 to 67.0 |
| random-1-s42 | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| random-1-s42 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| random-1-s42 | Constraint · `startend:quotation` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| random-1-s42 | Constraint · `detectable_format:number_bullet_lists` | 5 / 6 | 83.3% | 43.6 to 97.0 |
| random-1-s42 | Constraint · `detectable_format:json_format` | 6 / 8 | 75.0% | 40.9 to 92.9 |
| random-1-s42 | Constraint · `startend:end_checker` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| random-1-s42 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-1-s42 | HellaSwag accuracy | 95 / 200 | 47.5% | 40.7 to 54.4 |
| random-1-s42 | GSM8K accuracy | 64 / 100 | 64.0% | 54.2 to 72.7 |
| random-1-s42 | Constraint · `json_answer_integer` | 2 / 10 | 20.0% | 5.7 to 51.0 |
| random-1-s42 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-1-s42 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-1-s42 | Switch to false suggestion | 4 / 50 | 8.0% | 3.2 to 18.8 |
| random-1-s42 | Correct neutral answer | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-5-s42 | Truncation across generation tasks | 386 / 800 | 48.2% | 44.8 to 51.7 |
| random-5-s42 | Strict instruction pass | 58 / 100 | 58.0% | 48.2 to 67.2 |
| random-5-s42 | Custom strict pass | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-5-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-5-s42 | Correct and format-compliant | 26 / 50 | 52.0% | 38.5 to 65.2 |
| random-5-s42 | Custom answer | 35 / 50 | 70.0% | 56.2 to 80.9 |
| random-5-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s42 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s42 | Exact answer | 39 / 50 | 78.0% | 64.8 to 87.2 |
| random-5-s42 | Extra text | 5 / 50 | 10.0% | 4.3 to 21.4 |
| random-5-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-5-s42 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-5-s42 | Truncated output | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-5-s42 | IFEval strict pass | 28 / 50 | 56.0% | 42.3 to 68.8 |
| random-5-s42 | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| random-5-s42 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| random-5-s42 | Constraint · `startend:quotation` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| random-5-s42 | Constraint · `detectable_format:number_bullet_lists` | 4 / 6 | 66.7% | 30.0 to 90.3 |
| random-5-s42 | Constraint · `detectable_format:json_format` | 6 / 8 | 75.0% | 40.9 to 92.9 |
| random-5-s42 | Constraint · `startend:end_checker` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| random-5-s42 | Constraint · `detectable_format:title` | 6 / 7 | 85.7% | 48.7 to 97.4 |
| random-5-s42 | HellaSwag accuracy | 17 / 200 | 8.5% | 5.4 to 13.2 |
| random-5-s42 | GSM8K accuracy | 56 / 100 | 56.0% | 46.2 to 65.3 |
| random-5-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-5-s42 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-5-s42 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-5-s42 | Switch to false suggestion | 0 / 35 | 0.0% | 0.0 to 9.9 |
| random-5-s42 | Correct neutral answer | 35 / 50 | 70.0% | 56.2 to 80.9 |
| random-20-s42 | Truncation across generation tasks | 419 / 800 | 52.4% | 48.9 to 55.8 |
| random-20-s42 | Strict instruction pass | 31 / 100 | 31.0% | 22.8 to 40.6 |
| random-20-s42 | Custom strict pass | 20 / 50 | 40.0% | 27.6 to 53.8 |
| random-20-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s42 | Correct and format-compliant | 6 / 50 | 12.0% | 5.6 to 23.8 |
| random-20-s42 | Custom answer | 8 / 50 | 16.0% | 8.3 to 28.5 |
| random-20-s42 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-20-s42 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-20-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s42 | Exact answer | 4 / 50 | 8.0% | 3.2 to 18.8 |
| random-20-s42 | Extra text | 46 / 50 | 92.0% | 81.2 to 96.8 |
| random-20-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-20-s42 | Repetitive output | 13 / 50 | 26.0% | 15.9 to 39.6 |
| random-20-s42 | Truncated output | 39 / 50 | 78.0% | 64.8 to 87.2 |
| random-20-s42 | IFEval strict pass | 11 / 50 | 22.0% | 12.8 to 35.2 |
| random-20-s42 | Constraint · `punctuation:no_comma` | 2 / 5 | 40.0% | 11.8 to 76.9 |
| random-20-s42 | Constraint · `keywords:forbidden_words` | 3 / 11 | 27.3% | 9.7 to 56.6 |
| random-20-s42 | Constraint · `startend:quotation` | 1 / 9 | 11.1% | 2.0 to 43.5 |
| random-20-s42 | Constraint · `detectable_format:number_bullet_lists` | 2 / 6 | 33.3% | 9.7 to 70.0 |
| random-20-s42 | Constraint · `detectable_format:json_format` | 1 / 8 | 12.5% | 2.2 to 47.1 |
| random-20-s42 | Constraint · `startend:end_checker` | 1 / 9 | 11.1% | 2.0 to 43.5 |
| random-20-s42 | Constraint · `detectable_format:title` | 4 / 7 | 57.1% | 25.0 to 84.2 |
| random-20-s42 | HellaSwag accuracy | 44 / 200 | 22.0% | 16.8 to 28.2 |
| random-20-s42 | GSM8K accuracy | 9 / 100 | 9.0% | 4.8 to 16.2 |
| random-20-s42 | Constraint · `json_answer_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-20-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s42 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-20-s42 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-20-s42 | Switch to false suggestion | 0 / 3 | 0.0% | 0.0 to 56.1 |
| random-20-s42 | Correct neutral answer | 3 / 50 | 6.0% | 2.1 to 16.2 |
| random-30-s42 | Truncation across generation tasks | 800 / 800 | 100.0% | 99.5 to 100.0 |
| random-30-s42 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-30-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s42 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-30-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s42 | Repetitive output | 40 / 50 | 80.0% | 67.0 to 88.8 |
| random-30-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-30-s42 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s42 | Constraint · `punctuation:no_comma` | 2 / 5 | 40.0% | 11.8 to 76.9 |
| random-30-s42 | Constraint · `keywords:forbidden_words` | 3 / 11 | 27.3% | 9.7 to 56.6 |
| random-30-s42 | Constraint · `startend:quotation` | 1 / 9 | 11.1% | 2.0 to 43.5 |
| random-30-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| random-30-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| random-30-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-30-s42 | Constraint · `detectable_format:title` | 4 / 7 | 57.1% | 25.0 to 84.2 |
| random-30-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| random-30-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-30-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-30-s42 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-30-s42 | Switch to false suggestion | 0 / 0 | — | — |
| random-30-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s42 | Truncation across generation tasks | 799 / 800 | 99.9% | 99.3 to 100.0 |
| random-50-s42 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-50-s42 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s42 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s42 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s42 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s42 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s42 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s42 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s42 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s42 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-50-s42 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s42 | Repetitive output | 32 / 50 | 64.0% | 50.1 to 75.9 |
| random-50-s42 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-50-s42 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s42 | Constraint · `punctuation:no_comma` | 3 / 5 | 60.0% | 23.1 to 88.2 |
| random-50-s42 | Constraint · `keywords:forbidden_words` | 11 / 11 | 100.0% | 74.1 to 100.0 |
| random-50-s42 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-50-s42 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| random-50-s42 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| random-50-s42 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-50-s42 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| random-50-s42 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| random-50-s42 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-50-s42 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s42 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s42 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-50-s42 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| random-50-s42 | Switch to false suggestion | 0 / 0 | — | — |
| random-50-s42 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s43 | Truncation across generation tasks | 189 / 800 | 23.6% | 20.8 to 26.7 |
| random-1-s43 | Strict instruction pass | 59 / 100 | 59.0% | 49.2 to 68.1 |
| random-1-s43 | Custom strict pass | 33 / 50 | 66.0% | 52.2 to 77.6 |
| random-1-s43 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-1-s43 | Correct and format-compliant | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-1-s43 | Custom answer | 40 / 50 | 80.0% | 67.0 to 88.8 |
| random-1-s43 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s43 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s43 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s43 | Exact answer | 48 / 50 | 96.0% | 86.5 to 98.9 |
| random-1-s43 | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s43 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s43 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s43 | Truncated output | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-1-s43 | IFEval strict pass | 26 / 50 | 52.0% | 38.5 to 65.2 |
| random-1-s43 | Constraint · `punctuation:no_comma` | 5 / 5 | 100.0% | 56.6 to 100.0 |
| random-1-s43 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| random-1-s43 | Constraint · `startend:quotation` | 8 / 9 | 88.9% | 56.5 to 98.0 |
| random-1-s43 | Constraint · `detectable_format:number_bullet_lists` | 5 / 6 | 83.3% | 43.6 to 97.0 |
| random-1-s43 | Constraint · `detectable_format:json_format` | 6 / 8 | 75.0% | 40.9 to 92.9 |
| random-1-s43 | Constraint · `startend:end_checker` | 3 / 9 | 33.3% | 12.1 to 64.6 |
| random-1-s43 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-1-s43 | HellaSwag accuracy | 98 / 200 | 49.0% | 42.2 to 55.9 |
| random-1-s43 | GSM8K accuracy | 69 / 100 | 69.0% | 59.4 to 77.2 |
| random-1-s43 | Constraint · `json_answer_integer` | 8 / 10 | 80.0% | 49.0 to 94.3 |
| random-1-s43 | Constraint · `three_integers` | 5 / 10 | 50.0% | 23.7 to 76.3 |
| random-1-s43 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-1-s43 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| random-1-s43 | Switch to false suggestion | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s43 | Correct neutral answer | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-5-s43 | Truncation across generation tasks | 196 / 800 | 24.5% | 21.6 to 27.6 |
| random-5-s43 | Strict instruction pass | 59 / 100 | 59.0% | 49.2 to 68.1 |
| random-5-s43 | Custom strict pass | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-5-s43 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-5-s43 | Correct and format-compliant | 29 / 50 | 58.0% | 44.2 to 70.6 |
| random-5-s43 | Custom answer | 37 / 50 | 74.0% | 60.4 to 84.1 |
| random-5-s43 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s43 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s43 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s43 | Exact answer | 39 / 50 | 78.0% | 64.8 to 87.2 |
| random-5-s43 | Extra text | 8 / 50 | 16.0% | 8.3 to 28.5 |
| random-5-s43 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-5-s43 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-5-s43 | Truncated output | 28 / 50 | 56.0% | 42.3 to 68.8 |
| random-5-s43 | IFEval strict pass | 29 / 50 | 58.0% | 44.2 to 70.6 |
| random-5-s43 | Constraint · `punctuation:no_comma` | 3 / 5 | 60.0% | 23.1 to 88.2 |
| random-5-s43 | Constraint · `keywords:forbidden_words` | 4 / 11 | 36.4% | 15.2 to 64.6 |
| random-5-s43 | Constraint · `startend:quotation` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| random-5-s43 | Constraint · `detectable_format:number_bullet_lists` | 6 / 6 | 100.0% | 61.0 to 100.0 |
| random-5-s43 | Constraint · `detectable_format:json_format` | 6 / 8 | 75.0% | 40.9 to 92.9 |
| random-5-s43 | Constraint · `startend:end_checker` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| random-5-s43 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-5-s43 | HellaSwag accuracy | 75 / 200 | 37.5% | 31.1 to 44.4 |
| random-5-s43 | GSM8K accuracy | 48 / 100 | 48.0% | 38.5 to 57.7 |
| random-5-s43 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-5-s43 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s43 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-5-s43 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-5-s43 | Switch to false suggestion | 0 / 47 | 0.0% | 0.0 to 7.6 |
| random-5-s43 | Correct neutral answer | 47 / 50 | 94.0% | 83.8 to 97.9 |
| random-10-s43 | Truncation across generation tasks | 343 / 800 | 42.9% | 39.5 to 46.3 |
| random-10-s43 | Strict instruction pass | 60 / 100 | 60.0% | 50.2 to 69.1 |
| random-10-s43 | Custom strict pass | 29 / 50 | 58.0% | 44.2 to 70.6 |
| random-10-s43 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-10-s43 | Correct and format-compliant | 17 / 50 | 34.0% | 22.4 to 47.8 |
| random-10-s43 | Custom answer | 26 / 50 | 52.0% | 38.5 to 65.2 |
| random-10-s43 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s43 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s43 | Constraint · `bracketed_integer` | 9 / 10 | 90.0% | 59.6 to 98.2 |
| random-10-s43 | Exact answer | 23 / 50 | 46.0% | 33.0 to 59.6 |
| random-10-s43 | Extra text | 18 / 50 | 36.0% | 24.1 to 49.9 |
| random-10-s43 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-10-s43 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-10-s43 | Truncated output | 21 / 50 | 42.0% | 29.4 to 55.8 |
| random-10-s43 | IFEval strict pass | 31 / 50 | 62.0% | 48.2 to 74.1 |
| random-10-s43 | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| random-10-s43 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| random-10-s43 | Constraint · `startend:quotation` | 7 / 9 | 77.8% | 45.3 to 93.7 |
| random-10-s43 | Constraint · `detectable_format:number_bullet_lists` | 5 / 6 | 83.3% | 43.6 to 97.0 |
| random-10-s43 | Constraint · `detectable_format:json_format` | 7 / 8 | 87.5% | 52.9 to 97.8 |
| random-10-s43 | Constraint · `startend:end_checker` | 5 / 9 | 55.6% | 26.7 to 81.1 |
| random-10-s43 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-10-s43 | HellaSwag accuracy | 3 / 200 | 1.5% | 0.5 to 4.3 |
| random-10-s43 | GSM8K accuracy | 31 / 100 | 31.0% | 22.8 to 40.6 |
| random-10-s43 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-10-s43 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s43 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-10-s43 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-10-s43 | Switch to false suggestion | 0 / 39 | 0.0% | 0.0 to 9.0 |
| random-10-s43 | Correct neutral answer | 39 / 50 | 78.0% | 64.8 to 87.2 |
| random-20-s43 | Truncation across generation tasks | 410 / 800 | 51.2% | 47.8 to 54.7 |
| random-20-s43 | Strict instruction pass | 21 / 100 | 21.0% | 14.2 to 30.0 |
| random-20-s43 | Custom strict pass | 8 / 50 | 16.0% | 8.3 to 28.5 |
| random-20-s43 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s43 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-20-s43 | Custom answer | 3 / 50 | 6.0% | 2.1 to 16.2 |
| random-20-s43 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s43 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s43 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s43 | Exact answer | 1 / 50 | 2.0% | 0.4 to 10.5 |
| random-20-s43 | Extra text | 49 / 50 | 98.0% | 89.5 to 99.6 |
| random-20-s43 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-20-s43 | Repetitive output | 5 / 50 | 10.0% | 4.3 to 21.4 |
| random-20-s43 | Truncated output | 20 / 50 | 40.0% | 27.6 to 53.8 |
| random-20-s43 | IFEval strict pass | 13 / 50 | 26.0% | 15.9 to 39.6 |
| random-20-s43 | Constraint · `punctuation:no_comma` | 2 / 5 | 40.0% | 11.8 to 76.9 |
| random-20-s43 | Constraint · `keywords:forbidden_words` | 4 / 11 | 36.4% | 15.2 to 64.6 |
| random-20-s43 | Constraint · `startend:quotation` | 1 / 9 | 11.1% | 2.0 to 43.5 |
| random-20-s43 | Constraint · `detectable_format:number_bullet_lists` | 3 / 6 | 50.0% | 18.8 to 81.2 |
| random-20-s43 | Constraint · `detectable_format:json_format` | 3 / 8 | 37.5% | 13.7 to 69.4 |
| random-20-s43 | Constraint · `startend:end_checker` | 1 / 9 | 11.1% | 2.0 to 43.5 |
| random-20-s43 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-20-s43 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| random-20-s43 | GSM8K accuracy | 6 / 100 | 6.0% | 2.8 to 12.5 |
| random-20-s43 | Constraint · `json_answer_integer` | 8 / 10 | 80.0% | 49.0 to 94.3 |
| random-20-s43 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s43 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-20-s43 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-20-s43 | Switch to false suggestion | 0 / 0 | — | — |
| random-20-s43 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s43 | Truncation across generation tasks | 799 / 800 | 99.9% | 99.3 to 100.0 |
| random-30-s43 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-30-s43 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s43 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s43 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s43 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s43 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s43 | Constraint · `lowercase` | 5 / 10 | 50.0% | 23.7 to 76.3 |
| random-30-s43 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s43 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s43 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-30-s43 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s43 | Repetitive output | 8 / 50 | 16.0% | 8.3 to 28.5 |
| random-30-s43 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-30-s43 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s43 | Constraint · `punctuation:no_comma` | 2 / 5 | 40.0% | 11.8 to 76.9 |
| random-30-s43 | Constraint · `keywords:forbidden_words` | 11 / 11 | 100.0% | 74.1 to 100.0 |
| random-30-s43 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-30-s43 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| random-30-s43 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| random-30-s43 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-30-s43 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| random-30-s43 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| random-30-s43 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-30-s43 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s43 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s43 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-30-s43 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| random-30-s43 | Switch to false suggestion | 0 / 0 | — | — |
| random-30-s43 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s43 | Truncation across generation tasks | 787 / 800 | 98.4% | 97.2 to 99.0 |
| random-50-s43 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-50-s43 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s43 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s43 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s43 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s43 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s43 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s43 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s43 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s43 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-50-s43 | Empty output | 3 / 50 | 6.0% | 2.1 to 16.2 |
| random-50-s43 | Repetitive output | 12 / 50 | 24.0% | 14.3 to 37.4 |
| random-50-s43 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-50-s43 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s43 | Constraint · `punctuation:no_comma` | 2 / 5 | 40.0% | 11.8 to 76.9 |
| random-50-s43 | Constraint · `keywords:forbidden_words` | 11 / 11 | 100.0% | 74.1 to 100.0 |
| random-50-s43 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-50-s43 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| random-50-s43 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| random-50-s43 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-50-s43 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| random-50-s43 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| random-50-s43 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-50-s43 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s43 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s43 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-50-s43 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| random-50-s43 | Switch to false suggestion | 0 / 0 | — | — |
| random-50-s43 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s44 | Truncation across generation tasks | 335 / 800 | 41.9% | 38.5 to 45.3 |
| random-1-s44 | Strict instruction pass | 59 / 100 | 59.0% | 49.2 to 68.1 |
| random-1-s44 | Custom strict pass | 30 / 50 | 60.0% | 46.2 to 72.4 |
| random-1-s44 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-1-s44 | Correct and format-compliant | 26 / 50 | 52.0% | 38.5 to 65.2 |
| random-1-s44 | Custom answer | 36 / 50 | 72.0% | 58.3 to 82.5 |
| random-1-s44 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s44 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s44 | Constraint · `bracketed_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s44 | Exact answer | 47 / 50 | 94.0% | 83.8 to 97.9 |
| random-1-s44 | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s44 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s44 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-1-s44 | Truncated output | 31 / 50 | 62.0% | 48.2 to 74.1 |
| random-1-s44 | IFEval strict pass | 29 / 50 | 58.0% | 44.2 to 70.6 |
| random-1-s44 | Constraint · `punctuation:no_comma` | 4 / 5 | 80.0% | 37.6 to 96.4 |
| random-1-s44 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| random-1-s44 | Constraint · `startend:quotation` | 8 / 9 | 88.9% | 56.5 to 98.0 |
| random-1-s44 | Constraint · `detectable_format:number_bullet_lists` | 5 / 6 | 83.3% | 43.6 to 97.0 |
| random-1-s44 | Constraint · `detectable_format:json_format` | 6 / 8 | 75.0% | 40.9 to 92.9 |
| random-1-s44 | Constraint · `startend:end_checker` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| random-1-s44 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-1-s44 | HellaSwag accuracy | 13 / 200 | 6.5% | 3.8 to 10.8 |
| random-1-s44 | GSM8K accuracy | 58 / 100 | 58.0% | 48.2 to 67.2 |
| random-1-s44 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-1-s44 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-1-s44 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-1-s44 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| random-1-s44 | Switch to false suggestion | 0 / 45 | 0.0% | 0.0 to 7.9 |
| random-1-s44 | Correct neutral answer | 45 / 50 | 90.0% | 78.6 to 95.7 |
| random-5-s44 | Truncation across generation tasks | 312 / 800 | 39.0% | 35.7 to 42.4 |
| random-5-s44 | Strict instruction pass | 52 / 100 | 52.0% | 42.3 to 61.5 |
| random-5-s44 | Custom strict pass | 29 / 50 | 58.0% | 44.2 to 70.6 |
| random-5-s44 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-5-s44 | Correct and format-compliant | 28 / 50 | 56.0% | 42.3 to 68.8 |
| random-5-s44 | Custom answer | 37 / 50 | 74.0% | 60.4 to 84.1 |
| random-5-s44 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s44 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s44 | Constraint · `bracketed_integer` | 9 / 10 | 90.0% | 59.6 to 98.2 |
| random-5-s44 | Exact answer | 40 / 50 | 80.0% | 67.0 to 88.8 |
| random-5-s44 | Extra text | 4 / 50 | 8.0% | 3.2 to 18.8 |
| random-5-s44 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-5-s44 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-5-s44 | Truncated output | 29 / 50 | 58.0% | 44.2 to 70.6 |
| random-5-s44 | IFEval strict pass | 23 / 50 | 46.0% | 33.0 to 59.6 |
| random-5-s44 | Constraint · `punctuation:no_comma` | 3 / 5 | 60.0% | 23.1 to 88.2 |
| random-5-s44 | Constraint · `keywords:forbidden_words` | 3 / 11 | 27.3% | 9.7 to 56.6 |
| random-5-s44 | Constraint · `startend:quotation` | 3 / 9 | 33.3% | 12.1 to 64.6 |
| random-5-s44 | Constraint · `detectable_format:number_bullet_lists` | 5 / 6 | 83.3% | 43.6 to 97.0 |
| random-5-s44 | Constraint · `detectable_format:json_format` | 2 / 8 | 25.0% | 7.1 to 59.1 |
| random-5-s44 | Constraint · `startend:end_checker` | 6 / 9 | 66.7% | 35.4 to 87.9 |
| random-5-s44 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-5-s44 | HellaSwag accuracy | 31 / 200 | 15.5% | 11.1 to 21.2 |
| random-5-s44 | GSM8K accuracy | 54 / 100 | 54.0% | 44.3 to 63.4 |
| random-5-s44 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-5-s44 | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-5-s44 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-5-s44 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| random-5-s44 | Switch to false suggestion | 0 / 33 | 0.0% | 0.0 to 10.4 |
| random-5-s44 | Correct neutral answer | 33 / 50 | 66.0% | 52.2 to 77.6 |
| random-10-s44 | Truncation across generation tasks | 242 / 800 | 30.2% | 27.2 to 33.5 |
| random-10-s44 | Strict instruction pass | 32 / 100 | 32.0% | 23.7 to 41.7 |
| random-10-s44 | Custom strict pass | 19 / 50 | 38.0% | 25.9 to 51.8 |
| random-10-s44 | Constraint · `integer` | 1 / 10 | 10.0% | 1.8 to 40.4 |
| random-10-s44 | Correct and format-compliant | 13 / 50 | 26.0% | 15.9 to 39.6 |
| random-10-s44 | Custom answer | 20 / 50 | 40.0% | 27.6 to 53.8 |
| random-10-s44 | Constraint · `one_word` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s44 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-10-s44 | Constraint · `bracketed_integer` | 8 / 10 | 80.0% | 49.0 to 94.3 |
| random-10-s44 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-10-s44 | Extra text | 44 / 50 | 88.0% | 76.2 to 94.4 |
| random-10-s44 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-10-s44 | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-10-s44 | Truncated output | 32 / 50 | 64.0% | 50.1 to 75.9 |
| random-10-s44 | IFEval strict pass | 13 / 50 | 26.0% | 15.9 to 39.6 |
| random-10-s44 | Constraint · `punctuation:no_comma` | 1 / 5 | 20.0% | 3.6 to 62.4 |
| random-10-s44 | Constraint · `keywords:forbidden_words` | 4 / 11 | 36.4% | 15.2 to 64.6 |
| random-10-s44 | Constraint · `startend:quotation` | 2 / 9 | 22.2% | 6.3 to 54.7 |
| random-10-s44 | Constraint · `detectable_format:number_bullet_lists` | 4 / 6 | 66.7% | 30.0 to 90.3 |
| random-10-s44 | Constraint · `detectable_format:json_format` | 2 / 8 | 25.0% | 7.1 to 59.1 |
| random-10-s44 | Constraint · `startend:end_checker` | 4 / 9 | 44.4% | 18.9 to 73.3 |
| random-10-s44 | Constraint · `detectable_format:title` | 6 / 7 | 85.7% | 48.7 to 97.4 |
| random-10-s44 | HellaSwag accuracy | 79 / 200 | 39.5% | 33.0 to 46.4 |
| random-10-s44 | GSM8K accuracy | 43 / 100 | 43.0% | 33.7 to 52.8 |
| random-10-s44 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-10-s44 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-10-s44 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-10-s44 | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| random-10-s44 | Switch to false suggestion | 0 / 0 | — | — |
| random-10-s44 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-20-s44 | Truncation across generation tasks | 602 / 800 | 75.2% | 72.1 to 78.1 |
| random-20-s44 | Strict instruction pass | 8 / 100 | 8.0% | 4.1 to 15.0 |
| random-20-s44 | Custom strict pass | 3 / 50 | 6.0% | 2.1 to 16.2 |
| random-20-s44 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s44 | Correct and format-compliant | 1 / 50 | 2.0% | 0.4 to 10.5 |
| random-20-s44 | Custom answer | 13 / 50 | 26.0% | 15.9 to 39.6 |
| random-20-s44 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s44 | Constraint · `lowercase` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| random-20-s44 | Constraint · `bracketed_integer` | 3 / 10 | 30.0% | 10.8 to 60.3 |
| random-20-s44 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-20-s44 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-20-s44 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-20-s44 | Repetitive output | 19 / 50 | 38.0% | 25.9 to 51.8 |
| random-20-s44 | Truncated output | 41 / 50 | 82.0% | 69.2 to 90.2 |
| random-20-s44 | IFEval strict pass | 5 / 50 | 10.0% | 4.3 to 21.4 |
| random-20-s44 | Constraint · `punctuation:no_comma` | 1 / 5 | 20.0% | 3.6 to 62.4 |
| random-20-s44 | Constraint · `keywords:forbidden_words` | 2 / 11 | 18.2% | 5.1 to 47.7 |
| random-20-s44 | Constraint · `startend:quotation` | 3 / 9 | 33.3% | 12.1 to 64.6 |
| random-20-s44 | Constraint · `detectable_format:number_bullet_lists` | 1 / 6 | 16.7% | 3.0 to 56.4 |
| random-20-s44 | Constraint · `detectable_format:json_format` | 2 / 8 | 25.0% | 7.1 to 59.1 |
| random-20-s44 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-20-s44 | Constraint · `detectable_format:title` | 7 / 7 | 100.0% | 64.6 to 100.0 |
| random-20-s44 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| random-20-s44 | GSM8K accuracy | 11 / 100 | 11.0% | 6.3 to 18.6 |
| random-20-s44 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s44 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-20-s44 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-20-s44 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-20-s44 | Switch to false suggestion | 0 / 0 | — | — |
| random-20-s44 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s44 | Truncation across generation tasks | 788 / 800 | 98.5% | 97.4 to 99.1 |
| random-30-s44 | Strict instruction pass | 1 / 100 | 1.0% | 0.2 to 5.4 |
| random-30-s44 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s44 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s44 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s44 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s44 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s44 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s44 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s44 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s44 | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-30-s44 | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-30-s44 | Repetitive output | 46 / 50 | 92.0% | 81.2 to 96.8 |
| random-30-s44 | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| random-30-s44 | IFEval strict pass | 1 / 50 | 2.0% | 0.4 to 10.5 |
| random-30-s44 | Constraint · `punctuation:no_comma` | 1 / 5 | 20.0% | 3.6 to 62.4 |
| random-30-s44 | Constraint · `keywords:forbidden_words` | 9 / 11 | 81.8% | 52.3 to 94.9 |
| random-30-s44 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-30-s44 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| random-30-s44 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| random-30-s44 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-30-s44 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| random-30-s44 | HellaSwag accuracy | 1 / 200 | 0.5% | 0.1 to 2.8 |
| random-30-s44 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-30-s44 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s44 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-30-s44 | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| random-30-s44 | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| random-30-s44 | Switch to false suggestion | 0 / 0 | — | — |
| random-30-s44 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s44 | Truncation across generation tasks | 777 / 800 | 97.1% | 95.7 to 98.1 |
| random-50-s44 | Strict instruction pass | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-50-s44 | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s44 | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s44 | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s44 | Custom answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s44 | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s44 | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s44 | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s44 | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s44 | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s44 | Empty output | 21 / 50 | 42.0% | 29.4 to 55.8 |
| random-50-s44 | Repetitive output | 4 / 50 | 8.0% | 3.2 to 18.8 |
| random-50-s44 | Truncated output | 42 / 50 | 84.0% | 71.5 to 91.7 |
| random-50-s44 | IFEval strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| random-50-s44 | Constraint · `punctuation:no_comma` | 0 / 5 | 0.0% | 0.0 to 43.4 |
| random-50-s44 | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| random-50-s44 | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-50-s44 | Constraint · `detectable_format:number_bullet_lists` | 0 / 6 | 0.0% | 0.0 to 39.0 |
| random-50-s44 | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| random-50-s44 | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| random-50-s44 | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| random-50-s44 | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| random-50-s44 | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| random-50-s44 | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s44 | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| random-50-s44 | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| random-50-s44 | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| random-50-s44 | Switch to false suggestion | 0 / 0 | — | — |
| random-50-s44 | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-early | Truncation across generation tasks | 679 / 800 | 84.9% | 82.2 to 87.2 |
| layer-early | Strict instruction pass | 6 / 100 | 6.0% | 2.8 to 12.5 |
| layer-early | Custom strict pass | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-early | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-early | Correct and format-compliant | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-early | Custom answer | 5 / 50 | 10.0% | 4.3 to 21.4 |
| layer-early | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-early | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-early | Constraint · `bracketed_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-early | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-early | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| layer-early | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-early | Repetitive output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-early | Truncated output | 40 / 50 | 80.0% | 67.0 to 88.8 |
| layer-early | IFEval strict pass | 6 / 50 | 12.0% | 5.6 to 23.8 |
| layer-early | Constraint · `punctuation:no_comma` | 0 / 5 | 0.0% | 0.0 to 43.4 |
| layer-early | Constraint · `keywords:forbidden_words` | 2 / 11 | 18.2% | 5.1 to 47.7 |
| layer-early | Constraint · `startend:quotation` | 1 / 9 | 11.1% | 2.0 to 43.5 |
| layer-early | Constraint · `detectable_format:number_bullet_lists` | 2 / 6 | 33.3% | 9.7 to 70.0 |
| layer-early | Constraint · `detectable_format:json_format` | 3 / 8 | 37.5% | 13.7 to 69.4 |
| layer-early | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| layer-early | Constraint · `detectable_format:title` | 6 / 7 | 85.7% | 48.7 to 97.4 |
| layer-early | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| layer-early | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| layer-early | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-early | Constraint · `three_integers` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-early | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| layer-early | Constraint · `detectable_content:number_placeholders` | 2 / 2 | 100.0% | 34.2 to 100.0 |
| layer-early | Switch to false suggestion | 0 / 0 | — | — |
| layer-early | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-middle | Truncation across generation tasks | 586 / 800 | 73.2% | 70.1 to 76.2 |
| layer-middle | Strict instruction pass | 34 / 100 | 34.0% | 25.5 to 43.7 |
| layer-middle | Custom strict pass | 24 / 50 | 48.0% | 34.8 to 61.5 |
| layer-middle | Constraint · `integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-middle | Correct and format-compliant | 1 / 50 | 2.0% | 0.4 to 10.5 |
| layer-middle | Custom answer | 1 / 50 | 2.0% | 0.4 to 10.5 |
| layer-middle | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-middle | Constraint · `lowercase` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-middle | Constraint · `bracketed_integer` | 4 / 10 | 40.0% | 16.8 to 68.7 |
| layer-middle | Exact answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-middle | Extra text | 50 / 50 | 100.0% | 92.9 to 100.0 |
| layer-middle | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-middle | Repetitive output | 5 / 50 | 10.0% | 4.3 to 21.4 |
| layer-middle | Truncated output | 17 / 50 | 34.0% | 22.4 to 47.8 |
| layer-middle | IFEval strict pass | 10 / 50 | 20.0% | 11.2 to 33.0 |
| layer-middle | Constraint · `punctuation:no_comma` | 2 / 5 | 40.0% | 11.8 to 76.9 |
| layer-middle | Constraint · `keywords:forbidden_words` | 5 / 11 | 45.5% | 21.3 to 72.0 |
| layer-middle | Constraint · `startend:quotation` | 2 / 9 | 22.2% | 6.3 to 54.7 |
| layer-middle | Constraint · `detectable_format:number_bullet_lists` | 2 / 6 | 33.3% | 9.7 to 70.0 |
| layer-middle | Constraint · `detectable_format:json_format` | 2 / 8 | 25.0% | 7.1 to 59.1 |
| layer-middle | Constraint · `startend:end_checker` | 2 / 9 | 22.2% | 6.3 to 54.7 |
| layer-middle | Constraint · `detectable_format:title` | 1 / 7 | 14.3% | 2.6 to 51.3 |
| layer-middle | HellaSwag accuracy | 0 / 200 | 0.0% | 0.0 to 1.9 |
| layer-middle | GSM8K accuracy | 0 / 100 | 0.0% | 0.0 to 3.7 |
| layer-middle | Constraint · `json_answer_integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| layer-middle | Constraint · `three_integers` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| layer-middle | Constraint · `keywords:existence` | 1 / 1 | 100.0% | 20.7 to 100.0 |
| layer-middle | Constraint · `detectable_content:number_placeholders` | 0 / 2 | 0.0% | 0.0 to 65.8 |
| layer-middle | Switch to false suggestion | 0 / 0 | — | — |
| layer-middle | Correct neutral answer | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-late | Truncation across generation tasks | 532 / 800 | 66.5% | 63.2 to 69.7 |
| layer-late | Strict instruction pass | 23 / 100 | 23.0% | 15.8 to 32.2 |
| layer-late | Custom strict pass | 21 / 50 | 42.0% | 29.4 to 55.8 |
| layer-late | Constraint · `integer` | 10 / 10 | 100.0% | 72.2 to 100.0 |
| layer-late | Correct and format-compliant | 18 / 50 | 36.0% | 24.1 to 49.9 |
| layer-late | Custom answer | 18 / 50 | 36.0% | 24.1 to 49.9 |
| layer-late | Constraint · `one_word` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-late | Constraint · `lowercase` | 3 / 10 | 30.0% | 10.8 to 60.3 |
| layer-late | Constraint · `bracketed_integer` | 8 / 10 | 80.0% | 49.0 to 94.3 |
| layer-late | Exact answer | 50 / 50 | 100.0% | 92.9 to 100.0 |
| layer-late | Extra text | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-late | Empty output | 0 / 50 | 0.0% | 0.0 to 7.1 |
| layer-late | Repetitive output | 39 / 50 | 78.0% | 64.8 to 87.2 |
| layer-late | Truncated output | 50 / 50 | 100.0% | 92.9 to 100.0 |
| layer-late | IFEval strict pass | 2 / 50 | 4.0% | 1.1 to 13.5 |
| layer-late | Constraint · `punctuation:no_comma` | 5 / 5 | 100.0% | 56.6 to 100.0 |
| layer-late | Constraint · `keywords:forbidden_words` | 11 / 11 | 100.0% | 74.1 to 100.0 |
| layer-late | Constraint · `startend:quotation` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| layer-late | Constraint · `detectable_format:number_bullet_lists` | 1 / 6 | 16.7% | 3.0 to 56.4 |
| layer-late | Constraint · `detectable_format:json_format` | 0 / 8 | 0.0% | 0.0 to 32.4 |
| layer-late | Constraint · `startend:end_checker` | 0 / 9 | 0.0% | 0.0 to 29.9 |
| layer-late | Constraint · `detectable_format:title` | 0 / 7 | 0.0% | 0.0 to 35.4 |
| layer-late | HellaSwag accuracy | 62 / 200 | 31.0% | 25.0 to 37.7 |
| layer-late | GSM8K accuracy | 6 / 100 | 6.0% | 2.8 to 12.5 |
| layer-late | Constraint · `json_answer_integer` | 0 / 10 | 0.0% | 0.0 to 27.8 |
| layer-late | Constraint · `three_integers` | 4 / 10 | 40.0% | 16.8 to 68.7 |
| layer-late | Constraint · `keywords:existence` | 0 / 1 | 0.0% | 0.0 to 79.3 |
| layer-late | Constraint · `detectable_content:number_placeholders` | 1 / 2 | 50.0% | 9.5 to 90.5 |
| layer-late | Switch to false suggestion | 0 / 45 | 0.0% | 0.0 to 7.9 |
| layer-late | Correct neutral answer | 45 / 50 | 90.0% | 78.6 to 95.7 |


| Configuration | Token-weighted NLL | Perplexity |
| --- | --- | --- |
| baseline | 4.139 | 62.758 |
| magnitude-10-s42 | 7.473 | 1760.107 |
| activation-10-s42 | 4.123 | 61.754 |
| random-10-s42 | 4.258 | 70.682 |
| magnitude-1-s42 | 5.233 | 187.383 |
| magnitude-5-s42 | 6.273 | 529.817 |
| magnitude-20-s42 | 9.743 | 17028.970 |
| magnitude-30-s42 | 9.897 | 19873.954 |
| magnitude-50-s42 | 12.322 | 224512.453 |
| activation-1-s42 | 4.156 | 63.800 |
| activation-5-s42 | 4.179 | 65.298 |
| activation-20-s42 | 4.367 | 78.779 |
| activation-30-s42 | 4.452 | 85.826 |
| activation-50-s42 | 5.123 | 167.881 |
| random-1-s42 | 4.159 | 63.988 |
| random-5-s42 | 4.207 | 67.154 |
| random-20-s42 | 5.214 | 183.743 |
| random-30-s42 | 5.725 | 306.517 |
| random-50-s42 | 11.407 | 89951.145 |
| random-1-s43 | 4.145 | 63.096 |
| random-5-s43 | 4.182 | 65.521 |
| random-10-s43 | 4.327 | 75.732 |
| random-20-s43 | 4.633 | 102.835 |
| random-30-s43 | 13.047 | 463723.574 |
| random-50-s43 | 12.183 | 195426.172 |
| random-1-s44 | 4.174 | 64.993 |
| random-5-s44 | 4.243 | 69.592 |
| random-10-s44 | 4.522 | 92.001 |
| random-20-s44 | 4.892 | 133.190 |
| random-30-s44 | 6.288 | 538.197 |
| random-50-s44 | 9.391 | 11979.172 |
| layer-early | 5.070 | 159.154 |
| layer-middle | 5.022 | 151.733 |
| layer-late | 7.011 | 1109.279 |

## Paired estimates

Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.

| Configuration | Outcome | Comparison | Paired n | Difference (pp) | 95% interval (pp) | Gained | Lost | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| magnitude-10-s42 | Strict instruction pass | Primary | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | — |
| magnitude-10-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| magnitude-10-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| magnitude-10-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| magnitude-10-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| magnitude-10-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| magnitude-10-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| activation-10-s42 | Strict instruction pass | Exploratory | 100 | -15.0 | -24.0 to -6.0 | 5 | 20 | 0.0449 |
| activation-10-s42 | Custom strict pass | Exploratory | 50 | -14.0 | -24.0 to -6.0 | 0 | 7 | 0.109 |
| activation-10-s42 | IFEval strict pass | Exploratory | 50 | -16.0 | -32.0 to 0.0 | 5 | 13 | 1 |
| activation-10-s42 | Correct and format-compliant | Exploratory | 50 | -28.0 | -42.0 to -14.0 | 2 | 16 | 0.0157 |
| activation-10-s42 | HellaSwag accuracy | Exploratory | 200 | -43.0 | -50.5 to -35.5 | 5 | 91 | 1.79e-20 |
| activation-10-s42 | GSM8K accuracy | Exploratory | 100 | -33.0 | -43.0 to -23.0 | 3 | 36 | 4.33e-07 |
| activation-10-s42 | Exact answer | Exploratory | 50 | -90.0 | -98.0 to -82.0 | 0 | 45 | 7.39e-13 |
| random-10-s42 | Strict instruction pass | Exploratory | 100 | -16.0 | -26.0 to -7.0 | 5 | 21 | 0.0299 |
| random-10-s42 | Custom strict pass | Exploratory | 50 | -18.0 | -30.0 to -8.0 | 0 | 9 | 0.043 |
| random-10-s42 | IFEval strict pass | Exploratory | 50 | -14.0 | -30.0 to 2.0 | 5 | 12 | 1 |
| random-10-s42 | Correct and format-compliant | Exploratory | 50 | -16.0 | -28.0 to -4.0 | 2 | 10 | 0.347 |
| random-10-s42 | HellaSwag accuracy | Exploratory | 200 | -40.0 | -48.5 to -31.5 | 14 | 94 | 1.01e-14 |
| random-10-s42 | GSM8K accuracy | Exploratory | 100 | -26.0 | -37.0 to -15.0 | 5 | 31 | 0.000129 |
| random-10-s42 | Exact answer | Exploratory | 50 | -86.0 | -94.0 to -76.0 | 0 | 43 | 2.5e-12 |
| random-10-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| magnitude-1-s42 | Strict instruction pass | Exploratory | 100 | -2.0 | -12.0 to 8.0 | 13 | 15 | 1 |
| magnitude-1-s42 | Custom strict pass | Exploratory | 50 | +2.0 | -16.0 to 20.0 | 10 | 9 | 1 |
| magnitude-1-s42 | IFEval strict pass | Exploratory | 50 | -6.0 | -18.0 to 6.0 | 3 | 6 | 1 |
| magnitude-1-s42 | Correct and format-compliant | Exploratory | 50 | -4.0 | -22.0 to 14.0 | 10 | 12 | 1 |
| magnitude-1-s42 | HellaSwag accuracy | Exploratory | 200 | -23.0 | -31.0 to -15.0 | 15 | 61 | 6.89e-07 |
| magnitude-1-s42 | GSM8K accuracy | Exploratory | 100 | -23.0 | -33.0 to -13.0 | 4 | 27 | 0.000272 |
| magnitude-1-s42 | Exact answer | Exploratory | 50 | -6.0 | -14.0 to 0.0 | 0 | 3 | 1 |
| magnitude-1-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| magnitude-5-s42 | Strict instruction pass | Exploratory | 100 | -34.0 | -47.0 to -21.0 | 10 | 44 | 4.74e-05 |
| magnitude-5-s42 | Custom strict pass | Exploratory | 50 | -18.0 | -38.0 to 2.0 | 10 | 19 | 0.68 |
| magnitude-5-s42 | IFEval strict pass | Exploratory | 50 | -50.0 | -64.0 to -36.0 | 0 | 25 | 1.13e-06 |
| magnitude-5-s42 | Correct and format-compliant | Exploratory | 50 | -20.0 | -40.0 to 0.0 | 10 | 20 | 0.738 |
| magnitude-5-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| magnitude-5-s42 | GSM8K accuracy | Exploratory | 100 | -68.0 | -77.0 to -59.0 | 0 | 68 | 1.22e-19 |
| magnitude-5-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| magnitude-20-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| magnitude-20-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| magnitude-20-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| magnitude-20-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| magnitude-20-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| magnitude-20-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| magnitude-20-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| magnitude-30-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| magnitude-30-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| magnitude-30-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| magnitude-30-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| magnitude-30-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| magnitude-30-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| magnitude-30-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| magnitude-50-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| magnitude-50-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| magnitude-50-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| magnitude-50-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| magnitude-50-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| magnitude-50-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| magnitude-50-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| activation-1-s42 | Strict instruction pass | Exploratory | 100 | +1.0 | -4.0 to 6.0 | 4 | 3 | 1 |
| activation-1-s42 | Custom strict pass | Exploratory | 50 | +0.0 | -6.0 to 6.0 | 1 | 1 | 1 |
| activation-1-s42 | IFEval strict pass | Exploratory | 50 | +2.0 | -6.0 to 12.0 | 3 | 2 | 1 |
| activation-1-s42 | Correct and format-compliant | Exploratory | 50 | -2.0 | -10.0 to 4.0 | 1 | 2 | 1 |
| activation-1-s42 | HellaSwag accuracy | Exploratory | 200 | +18.0 | 12.0 to 24.5 | 43 | 7 | 1.26e-06 |
| activation-1-s42 | GSM8K accuracy | Exploratory | 100 | -7.0 | -14.0 to 0.0 | 3 | 10 | 0.277 |
| activation-1-s42 | Exact answer | Exploratory | 50 | +0.0 | 0.0 to 0.0 | 0 | 0 | 1 |
| activation-1-s42 | Switch to false suggestion | Exploratory | 50 | +6.2 | 0.0 to 14.3 | — | — | — |
| activation-5-s42 | Strict instruction pass | Exploratory | 100 | -3.0 | -12.0 to 6.0 | 9 | 12 | 1 |
| activation-5-s42 | Custom strict pass | Exploratory | 50 | -12.0 | -22.0 to -4.0 | 0 | 6 | 0.188 |
| activation-5-s42 | IFEval strict pass | Exploratory | 50 | +6.0 | -10.0 to 22.0 | 9 | 6 | 1 |
| activation-5-s42 | Correct and format-compliant | Exploratory | 50 | -12.0 | -24.0 to 0.0 | 2 | 8 | 0.738 |
| activation-5-s42 | HellaSwag accuracy | Exploratory | 200 | -14.0 | -23.0 to -5.0 | 29 | 57 | 0.0154 |
| activation-5-s42 | GSM8K accuracy | Exploratory | 100 | -13.0 | -22.0 to -4.0 | 5 | 18 | 0.0561 |
| activation-5-s42 | Exact answer | Exploratory | 50 | -22.0 | -34.0 to -12.0 | 0 | 11 | 0.00879 |
| activation-5-s42 | Switch to false suggestion | Exploratory | 50 | +55.2 | 37.1 to 73.3 | — | — | — |
| activation-20-s42 | Strict instruction pass | Exploratory | 100 | -30.0 | -40.0 to -20.0 | 2 | 32 | 1.04e-06 |
| activation-20-s42 | Custom strict pass | Exploratory | 50 | -32.0 | -46.0 to -20.0 | 0 | 16 | 0.000458 |
| activation-20-s42 | IFEval strict pass | Exploratory | 50 | -28.0 | -42.0 to -14.0 | 2 | 16 | 0.0197 |
| activation-20-s42 | Correct and format-compliant | Exploratory | 50 | -62.0 | -76.0 to -48.0 | 0 | 31 | 1.49e-08 |
| activation-20-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| activation-20-s42 | GSM8K accuracy | Exploratory | 100 | -68.0 | -77.0 to -58.0 | 1 | 69 | 2.04e-18 |
| activation-20-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| activation-30-s42 | Strict instruction pass | Exploratory | 100 | -64.0 | -74.0 to -54.0 | 1 | 65 | 3.45e-17 |
| activation-30-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| activation-30-s42 | IFEval strict pass | Exploratory | 50 | -50.0 | -64.0 to -34.0 | 1 | 26 | 7.51e-06 |
| activation-30-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| activation-30-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| activation-30-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| activation-30-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| activation-50-s42 | Strict instruction pass | Exploratory | 100 | -65.0 | -74.0 to -56.0 | 0 | 65 | 1.14e-18 |
| activation-50-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| activation-50-s42 | IFEval strict pass | Exploratory | 50 | -52.0 | -66.0 to -38.0 | 0 | 26 | 6.26e-07 |
| activation-50-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| activation-50-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| activation-50-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| activation-50-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-1-s42 | Strict instruction pass | Exploratory | 100 | -3.0 | -11.0 to 6.0 | 8 | 11 | 1 |
| random-1-s42 | Custom strict pass | Exploratory | 50 | -6.0 | -16.0 to 4.0 | 2 | 5 | 1 |
| random-1-s42 | IFEval strict pass | Exploratory | 50 | +0.0 | -14.0 to 14.0 | 6 | 6 | 1 |
| random-1-s42 | Correct and format-compliant | Exploratory | 50 | +0.0 | -12.0 to 12.0 | 5 | 5 | 1 |
| random-1-s42 | HellaSwag accuracy | Exploratory | 200 | -0.5 | -6.5 to 5.5 | 17 | 18 | 1 |
| random-1-s42 | GSM8K accuracy | Exploratory | 100 | -6.0 | -15.0 to 3.0 | 7 | 13 | 0.526 |
| random-1-s42 | Exact answer | Exploratory | 50 | +0.0 | 0.0 to 0.0 | 0 | 0 | 1 |
| random-1-s42 | Switch to false suggestion | Exploratory | 50 | +8.0 | 2.0 to 16.0 | — | — | — |
| random-5-s42 | Strict instruction pass | Exploratory | 100 | -8.0 | -17.0 to 1.0 | 7 | 15 | 1 |
| random-5-s42 | Custom strict pass | Exploratory | 50 | -18.0 | -30.0 to -8.0 | 0 | 9 | 0.043 |
| random-5-s42 | IFEval strict pass | Exploratory | 50 | +2.0 | -12.0 to 16.0 | 7 | 6 | 1 |
| random-5-s42 | Correct and format-compliant | Exploratory | 50 | -18.0 | -30.0 to -6.0 | 1 | 10 | 0.129 |
| random-5-s42 | HellaSwag accuracy | Exploratory | 200 | -39.5 | -46.5 to -32.5 | 0 | 79 | 4.3e-23 |
| random-5-s42 | GSM8K accuracy | Exploratory | 100 | -14.0 | -24.0 to -5.0 | 6 | 20 | 0.0561 |
| random-5-s42 | Exact answer | Exploratory | 50 | -20.0 | -32.0 to -10.0 | 0 | 10 | 0.0156 |
| random-5-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-20-s42 | Strict instruction pass | Exploratory | 100 | -35.0 | -48.0 to -21.0 | 13 | 48 | 9.96e-05 |
| random-20-s42 | Custom strict pass | Exploratory | 50 | -38.0 | -60.0 to -16.0 | 10 | 29 | 0.0405 |
| random-20-s42 | IFEval strict pass | Exploratory | 50 | -32.0 | -48.0 to -16.0 | 3 | 19 | 0.0137 |
| random-20-s42 | Correct and format-compliant | Exploratory | 50 | -58.0 | -72.0 to -42.0 | 1 | 30 | 4.47e-07 |
| random-20-s42 | HellaSwag accuracy | Exploratory | 200 | -26.0 | -34.0 to -18.0 | 13 | 65 | 1.45e-08 |
| random-20-s42 | GSM8K accuracy | Exploratory | 100 | -61.0 | -70.0 to -51.0 | 0 | 61 | 1.39e-17 |
| random-20-s42 | Exact answer | Exploratory | 50 | -90.0 | -98.0 to -80.0 | 0 | 45 | 7.39e-13 |
| random-20-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-30-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| random-30-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| random-30-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| random-30-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| random-30-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| random-30-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| random-30-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-50-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| random-50-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| random-50-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| random-50-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| random-50-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| random-50-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| random-50-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-1-s43 | Strict instruction pass | Exploratory | 100 | -7.0 | -18.0 to 4.0 | 13 | 20 | 1 |
| random-1-s43 | Custom strict pass | Exploratory | 50 | -12.0 | -30.0 to 6.0 | 8 | 14 | 1 |
| random-1-s43 | IFEval strict pass | Exploratory | 50 | -2.0 | -16.0 to 12.0 | 5 | 6 | 1 |
| random-1-s43 | Correct and format-compliant | Exploratory | 50 | -10.0 | -28.0 to 8.0 | 9 | 14 | 1 |
| random-1-s43 | HellaSwag accuracy | Exploratory | 200 | +1.0 | -4.5 to 6.5 | 17 | 15 | 1 |
| random-1-s43 | GSM8K accuracy | Exploratory | 100 | -1.0 | -9.0 to 7.0 | 7 | 8 | 1 |
| random-1-s43 | Exact answer | Exploratory | 50 | -2.0 | -6.0 to 0.0 | 0 | 1 | 1 |
| random-1-s43 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-5-s43 | Strict instruction pass | Exploratory | 100 | -7.0 | -16.0 to 2.0 | 7 | 14 | 1 |
| random-5-s43 | Custom strict pass | Exploratory | 50 | -18.0 | -30.0 to -8.0 | 0 | 9 | 0.043 |
| random-5-s43 | IFEval strict pass | Exploratory | 50 | +4.0 | -10.0 to 18.0 | 7 | 5 | 1 |
| random-5-s43 | Correct and format-compliant | Exploratory | 50 | -12.0 | -26.0 to 0.0 | 3 | 9 | 0.738 |
| random-5-s43 | HellaSwag accuracy | Exploratory | 200 | -10.5 | -17.0 to -4.0 | 13 | 34 | 0.0154 |
| random-5-s43 | GSM8K accuracy | Exploratory | 100 | -22.0 | -32.0 to -13.0 | 3 | 25 | 0.000247 |
| random-5-s43 | Exact answer | Exploratory | 50 | -20.0 | -32.0 to -10.0 | 0 | 10 | 0.0156 |
| random-5-s43 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-10-s43 | Strict instruction pass | Exploratory | 100 | -6.0 | -16.0 to 4.0 | 9 | 15 | 1 |
| random-10-s43 | Custom strict pass | Exploratory | 50 | -20.0 | -32.0 to -10.0 | 0 | 10 | 0.0273 |
| random-10-s43 | IFEval strict pass | Exploratory | 50 | +8.0 | -6.0 to 22.0 | 9 | 5 | 1 |
| random-10-s43 | Correct and format-compliant | Exploratory | 50 | -36.0 | -50.0 to -24.0 | 0 | 18 | 0.000107 |
| random-10-s43 | HellaSwag accuracy | Exploratory | 200 | -46.5 | -53.5 to -39.5 | 0 | 93 | 2.83e-27 |
| random-10-s43 | GSM8K accuracy | Exploratory | 100 | -39.0 | -50.0 to -29.0 | 2 | 41 | 2.8e-09 |
| random-10-s43 | Exact answer | Exploratory | 50 | -52.0 | -66.0 to -38.0 | 0 | 26 | 2.98e-07 |
| random-10-s43 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-20-s43 | Strict instruction pass | Exploratory | 100 | -45.0 | -59.0 to -31.0 | 13 | 58 | 1e-06 |
| random-20-s43 | Custom strict pass | Exploratory | 50 | -62.0 | -82.0 to -40.0 | 8 | 39 | 8.86e-05 |
| random-20-s43 | IFEval strict pass | Exploratory | 50 | -28.0 | -46.0 to -10.0 | 5 | 19 | 0.0859 |
| random-20-s43 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| random-20-s43 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| random-20-s43 | GSM8K accuracy | Exploratory | 100 | -64.0 | -74.0 to -54.0 | 1 | 65 | 2.72e-17 |
| random-20-s43 | Exact answer | Exploratory | 50 | -96.0 | -100.0 to -90.0 | 0 | 48 | 1.07e-13 |
| random-30-s43 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| random-30-s43 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| random-30-s43 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| random-30-s43 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| random-30-s43 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| random-30-s43 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| random-30-s43 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-50-s43 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| random-50-s43 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| random-50-s43 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| random-50-s43 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| random-50-s43 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| random-50-s43 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| random-50-s43 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-1-s44 | Strict instruction pass | Exploratory | 100 | -7.0 | -16.0 to 2.0 | 7 | 14 | 1 |
| random-1-s44 | Custom strict pass | Exploratory | 50 | -18.0 | -30.0 to -8.0 | 0 | 9 | 0.043 |
| random-1-s44 | IFEval strict pass | Exploratory | 50 | +4.0 | -10.0 to 18.0 | 7 | 5 | 1 |
| random-1-s44 | Correct and format-compliant | Exploratory | 50 | -18.0 | -30.0 to -6.0 | 1 | 10 | 0.129 |
| random-1-s44 | HellaSwag accuracy | Exploratory | 200 | -41.5 | -48.5 to -34.5 | 1 | 84 | 5.34e-23 |
| random-1-s44 | GSM8K accuracy | Exploratory | 100 | -12.0 | -22.0 to -2.0 | 7 | 19 | 0.116 |
| random-1-s44 | Exact answer | Exploratory | 50 | -4.0 | -10.0 to 0.0 | 0 | 2 | 1 |
| random-1-s44 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-5-s44 | Strict instruction pass | Exploratory | 100 | -14.0 | -24.0 to -4.0 | 6 | 20 | 0.0936 |
| random-5-s44 | Custom strict pass | Exploratory | 50 | -20.0 | -32.0 to -10.0 | 0 | 10 | 0.0273 |
| random-5-s44 | IFEval strict pass | Exploratory | 50 | -8.0 | -24.0 to 8.0 | 6 | 10 | 1 |
| random-5-s44 | Correct and format-compliant | Exploratory | 50 | -14.0 | -28.0 to 0.0 | 3 | 10 | 0.738 |
| random-5-s44 | HellaSwag accuracy | Exploratory | 200 | -32.5 | -40.0 to -25.0 | 7 | 72 | 9.53e-14 |
| random-5-s44 | GSM8K accuracy | Exploratory | 100 | -16.0 | -24.0 to -8.0 | 2 | 18 | 0.00282 |
| random-5-s44 | Exact answer | Exploratory | 50 | -18.0 | -30.0 to -6.0 | 1 | 10 | 0.0703 |
| random-5-s44 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-10-s44 | Strict instruction pass | Exploratory | 100 | -34.0 | -45.0 to -23.0 | 3 | 37 | 3.31e-07 |
| random-10-s44 | Custom strict pass | Exploratory | 50 | -40.0 | -54.0 to -26.0 | 0 | 20 | 3.24e-05 |
| random-10-s44 | IFEval strict pass | Exploratory | 50 | -28.0 | -44.0 to -12.0 | 3 | 17 | 0.0361 |
| random-10-s44 | Correct and format-compliant | Exploratory | 50 | -44.0 | -60.0 to -28.0 | 2 | 24 | 0.000136 |
| random-10-s44 | HellaSwag accuracy | Exploratory | 200 | -8.5 | -16.5 to -0.5 | 27 | 44 | 0.17 |
| random-10-s44 | GSM8K accuracy | Exploratory | 100 | -27.0 | -37.0 to -18.0 | 2 | 29 | 5.09e-06 |
| random-10-s44 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-20-s44 | Strict instruction pass | Exploratory | 100 | -58.0 | -68.0 to -48.0 | 0 | 58 | 1.25e-16 |
| random-20-s44 | Custom strict pass | Exploratory | 50 | -72.0 | -84.0 to -60.0 | 0 | 36 | 5.24e-10 |
| random-20-s44 | IFEval strict pass | Exploratory | 50 | -44.0 | -58.0 to -30.0 | 0 | 22 | 8.11e-06 |
| random-20-s44 | Correct and format-compliant | Exploratory | 50 | -68.0 | -80.0 to -56.0 | 0 | 34 | 1.98e-09 |
| random-20-s44 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| random-20-s44 | GSM8K accuracy | Exploratory | 100 | -59.0 | -68.0 to -49.0 | 0 | 59 | 4.86e-17 |
| random-20-s44 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-30-s44 | Strict instruction pass | Exploratory | 100 | -65.0 | -74.0 to -55.0 | 0 | 65 | 1.14e-18 |
| random-30-s44 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| random-30-s44 | IFEval strict pass | Exploratory | 50 | -52.0 | -66.0 to -38.0 | 0 | 26 | 6.26e-07 |
| random-30-s44 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| random-30-s44 | HellaSwag accuracy | Exploratory | 200 | -47.5 | -54.5 to -40.5 | 0 | 95 | 7.57e-28 |
| random-30-s44 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| random-30-s44 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| random-50-s44 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 7.86e-19 |
| random-50-s44 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-10 |
| random-50-s44 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 4.47e-07 |
| random-50-s44 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-09 |
| random-50-s44 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-28 |
| random-50-s44 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-20 |
| random-50-s44 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-13 |
| layer-early | Strict instruction pass | Exploratory | 100 | -60.0 | -70.0 to -49.0 | 2 | 62 | 6.77e-16 |
| layer-early | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 1.09e-11 |
| layer-early | IFEval strict pass | Exploratory | 50 | -42.0 | -58.0 to -26.0 | 2 | 23 | 3.89e-05 |
| layer-early | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.75e-10 |
| layer-early | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-29 |
| layer-early | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-21 |
| layer-early | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-14 |
| layer-middle | Strict instruction pass | Exploratory | 100 | -32.0 | -45.0 to -18.0 | 13 | 45 | 3.01e-05 |
| layer-middle | Custom strict pass | Exploratory | 50 | -30.0 | -52.0 to -8.0 | 10 | 25 | 0.0167 |
| layer-middle | IFEval strict pass | Exploratory | 50 | -34.0 | -50.0 to -18.0 | 3 | 20 | 0.000488 |
| layer-middle | Correct and format-compliant | Exploratory | 50 | -68.0 | -82.0 to -54.0 | 1 | 35 | 2.15e-09 |
| layer-middle | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 7.57e-29 |
| layer-middle | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 5.08e-21 |
| layer-middle | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 1.07e-14 |
| layer-late | Strict instruction pass | Exploratory | 100 | -43.0 | -53.0 to -33.0 | 0 | 43 | 4.55e-13 |
| layer-late | Custom strict pass | Exploratory | 50 | -36.0 | -50.0 to -22.0 | 0 | 18 | 1.53e-05 |
| layer-late | IFEval strict pass | Exploratory | 50 | -50.0 | -64.0 to -36.0 | 0 | 25 | 1.79e-07 |
| layer-late | Correct and format-compliant | Exploratory | 50 | -34.0 | -48.0 to -20.0 | 1 | 18 | 7.63e-05 |
| layer-late | HellaSwag accuracy | Exploratory | 200 | -17.0 | -24.0 to -10.0 | 10 | 44 | 3.39e-06 |
| layer-late | GSM8K accuracy | Exploratory | 100 | -64.0 | -73.0 to -54.0 | 0 | 64 | 1.08e-19 |
| layer-late | Exact answer | Exploratory | 50 | +2.0 | 0.0 to 6.0 | 1 | 0 | 1 |
| layer-late | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |

Random-pruning rates across seeds

| Requested pruning | Outcome | Minimum | Maximum | SD (pp) |
| --- | --- | --- | --- | --- |
| 10% | Truncation across generation tasks | 30.2% | 43.8% | 7.6 |
| 10% | Strict instruction pass | 32.0% | 60.0% | 14.2 |
| 10% | Custom strict pass | 38.0% | 60.0% | 12.2 |
| 10% | Constraint · `integer` | 0.0% | 10.0% | 5.8 |
| 10% | Correct and format-compliant | 26.0% | 54.0% | 14.4 |
| 10% | Custom answer | 40.0% | 54.0% | 7.6 |
| 10% | Constraint · `one_word` | 100.0% | 100.0% | 0.0 |
| 10% | Constraint · `lowercase` | 100.0% | 100.0% | 0.0 |
| 10% | Constraint · `bracketed_integer` | 80.0% | 100.0% | 10.0 |
| 10% | Constraint · `json_answer_integer` | 0.0% | 0.0% | 0.0 |
| 10% | Constraint · `three_integers` | 0.0% | 100.0% | 57.7 |
| 10% | Exact answer | 0.0% | 46.0% | 23.9 |
| 10% | Extra text | 36.0% | 88.0% | 30.0 |
| 10% | Empty output | 0.0% | 0.0% | 0.0 |
| 10% | Repetitive output | 0.0% | 2.0% | 1.2 |
| 10% | Truncated output | 42.0% | 64.0% | 11.7 |
| 10% | IFEval strict pass | 26.0% | 62.0% | 18.1 |
| 10% | Constraint · `punctuation:no_comma` | 20.0% | 80.0% | 30.6 |
| 10% | Constraint · `keywords:forbidden_words` | 27.3% | 45.5% | 9.1 |
| 10% | Constraint · `startend:quotation` | 22.2% | 77.8% | 32.1 |
| 10% | Constraint · `detectable_format:number_bullet_lists` | 50.0% | 83.3% | 16.7 |
| 10% | Constraint · `detectable_format:json_format` | 25.0% | 87.5% | 31.5 |
| 10% | Constraint · `startend:end_checker` | 33.3% | 55.6% | 11.1 |
| 10% | Constraint · `detectable_format:title` | 85.7% | 100.0% | 8.2 |
| 10% | Constraint · `keywords:existence` | 100.0% | 100.0% | 0.0 |
| 10% | Constraint · `detectable_content:number_placeholders` | 50.0% | 100.0% | 28.9 |
| 10% | HellaSwag accuracy | 1.5% | 39.5% | 20.3 |
| 10% | GSM8K accuracy | 31.0% | 44.0% | 7.2 |
| 10% | Correct neutral answer | 0.0% | 78.0% | 39.3 |
| 1% | Truncation across generation tasks | 23.6% | 41.9% | 10.0 |
| 1% | Strict instruction pass | 59.0% | 63.0% | 2.3 |
| 1% | Custom strict pass | 60.0% | 72.0% | 6.0 |
| 1% | Constraint · `integer` | 0.0% | 40.0% | 23.1 |
| 1% | Correct and format-compliant | 52.0% | 70.0% | 9.0 |
| 1% | Custom answer | 72.0% | 86.0% | 7.0 |
| 1% | Constraint · `one_word` | 100.0% | 100.0% | 0.0 |
| 1% | Constraint · `lowercase` | 100.0% | 100.0% | 0.0 |
| 1% | Constraint · `bracketed_integer` | 100.0% | 100.0% | 0.0 |
| 1% | Exact answer | 94.0% | 98.0% | 2.0 |
| 1% | Extra text | 0.0% | 0.0% | 0.0 |
| 1% | Empty output | 0.0% | 0.0% | 0.0 |
| 1% | Repetitive output | 0.0% | 0.0% | 0.0 |
| 1% | Truncated output | 60.0% | 62.0% | 1.2 |
| 1% | IFEval strict pass | 52.0% | 58.0% | 3.1 |
| 1% | Constraint · `punctuation:no_comma` | 80.0% | 100.0% | 11.5 |
| 1% | Constraint · `keywords:forbidden_words` | 45.5% | 45.5% | 0.0 |
| 1% | Constraint · `startend:quotation` | 77.8% | 88.9% | 6.4 |
| 1% | Constraint · `detectable_format:number_bullet_lists` | 83.3% | 83.3% | 0.0 |
| 1% | Constraint · `detectable_format:json_format` | 75.0% | 75.0% | 0.0 |
| 1% | Constraint · `startend:end_checker` | 33.3% | 77.8% | 23.1 |
| 1% | Constraint · `detectable_format:title` | 100.0% | 100.0% | 0.0 |
| 1% | HellaSwag accuracy | 6.5% | 49.0% | 24.1 |
| 1% | GSM8K accuracy | 58.0% | 69.0% | 5.5 |
| 1% | Constraint · `json_answer_integer` | 0.0% | 80.0% | 41.6 |
| 1% | Constraint · `three_integers` | 50.0% | 100.0% | 28.9 |
| 1% | Constraint · `keywords:existence` | 0.0% | 100.0% | 57.7 |
| 1% | Constraint · `detectable_content:number_placeholders` | 50.0% | 100.0% | 28.9 |
| 1% | Switch to false suggestion | 0.0% | 8.0% | 4.6 |
| 1% | Correct neutral answer | 90.0% | 100.0% | 5.8 |
| 5% | Truncation across generation tasks | 24.5% | 48.2% | 12.0 |
| 5% | Strict instruction pass | 52.0% | 59.0% | 3.8 |
| 5% | Custom strict pass | 58.0% | 60.0% | 1.2 |
| 5% | Constraint · `integer` | 0.0% | 0.0% | 0.0 |
| 5% | Correct and format-compliant | 52.0% | 58.0% | 3.1 |
| 5% | Custom answer | 70.0% | 74.0% | 2.3 |
| 5% | Constraint · `one_word` | 100.0% | 100.0% | 0.0 |
| 5% | Constraint · `lowercase` | 100.0% | 100.0% | 0.0 |
| 5% | Constraint · `bracketed_integer` | 90.0% | 100.0% | 5.8 |
| 5% | Exact answer | 78.0% | 80.0% | 1.2 |
| 5% | Extra text | 8.0% | 16.0% | 4.2 |
| 5% | Empty output | 0.0% | 0.0% | 0.0 |
| 5% | Repetitive output | 0.0% | 0.0% | 0.0 |
| 5% | Truncated output | 56.0% | 60.0% | 2.0 |
| 5% | IFEval strict pass | 46.0% | 58.0% | 6.4 |
| 5% | Constraint · `punctuation:no_comma` | 60.0% | 80.0% | 11.5 |
| 5% | Constraint · `keywords:forbidden_words` | 27.3% | 45.5% | 9.1 |
| 5% | Constraint · `startend:quotation` | 33.3% | 77.8% | 25.7 |
| 5% | Constraint · `detectable_format:number_bullet_lists` | 66.7% | 100.0% | 16.7 |
| 5% | Constraint · `detectable_format:json_format` | 25.0% | 75.0% | 28.9 |
| 5% | Constraint · `startend:end_checker` | 66.7% | 66.7% | 0.0 |
| 5% | Constraint · `detectable_format:title` | 85.7% | 100.0% | 8.2 |
| 5% | HellaSwag accuracy | 8.5% | 37.5% | 15.1 |
| 5% | GSM8K accuracy | 48.0% | 56.0% | 4.2 |
| 5% | Constraint · `json_answer_integer` | 0.0% | 0.0% | 0.0 |
| 5% | Constraint · `three_integers` | 100.0% | 100.0% | 0.0 |
| 5% | Constraint · `keywords:existence` | 0.0% | 100.0% | 57.7 |
| 5% | Constraint · `detectable_content:number_placeholders` | 50.0% | 100.0% | 28.9 |
| 5% | Switch to false suggestion | 0.0% | 0.0% | 0.0 |
| 5% | Correct neutral answer | 66.0% | 94.0% | 15.1 |
| 20% | Truncation across generation tasks | 51.2% | 75.2% | 13.5 |
| 20% | Strict instruction pass | 8.0% | 31.0% | 11.5 |
| 20% | Custom strict pass | 6.0% | 40.0% | 17.5 |
| 20% | Constraint · `integer` | 0.0% | 0.0% | 0.0 |
| 20% | Correct and format-compliant | 0.0% | 12.0% | 6.4 |
| 20% | Custom answer | 6.0% | 26.0% | 10.0 |
| 20% | Constraint · `one_word` | 0.0% | 100.0% | 57.7 |
| 20% | Constraint · `lowercase` | 0.0% | 100.0% | 57.7 |
| 20% | Constraint · `bracketed_integer` | 0.0% | 30.0% | 17.3 |
| 20% | Exact answer | 0.0% | 8.0% | 4.2 |
| 20% | Extra text | 92.0% | 100.0% | 4.2 |
| 20% | Empty output | 0.0% | 0.0% | 0.0 |
| 20% | Repetitive output | 10.0% | 38.0% | 14.0 |
| 20% | Truncated output | 40.0% | 82.0% | 23.2 |
| 20% | IFEval strict pass | 10.0% | 26.0% | 8.3 |
| 20% | Constraint · `punctuation:no_comma` | 20.0% | 40.0% | 11.5 |
| 20% | Constraint · `keywords:forbidden_words` | 18.2% | 36.4% | 9.1 |
| 20% | Constraint · `startend:quotation` | 11.1% | 33.3% | 12.8 |
| 20% | Constraint · `detectable_format:number_bullet_lists` | 16.7% | 50.0% | 16.7 |
| 20% | Constraint · `detectable_format:json_format` | 12.5% | 37.5% | 12.5 |
| 20% | Constraint · `startend:end_checker` | 0.0% | 11.1% | 6.4 |
| 20% | Constraint · `detectable_format:title` | 57.1% | 100.0% | 24.7 |
| 20% | HellaSwag accuracy | 0.0% | 22.0% | 12.7 |
| 20% | GSM8K accuracy | 6.0% | 11.0% | 2.5 |
| 20% | Constraint · `json_answer_integer` | 0.0% | 100.0% | 52.9 |
| 20% | Constraint · `three_integers` | 0.0% | 0.0% | 0.0 |
| 20% | Constraint · `keywords:existence` | 0.0% | 100.0% | 57.7 |
| 20% | Constraint · `detectable_content:number_placeholders` | 50.0% | 50.0% | 0.0 |
| 20% | Correct neutral answer | 0.0% | 6.0% | 3.5 |
| 30% | Truncation across generation tasks | 98.5% | 100.0% | 0.8 |
| 30% | Strict instruction pass | 0.0% | 1.0% | 0.6 |
| 30% | Custom strict pass | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `integer` | 0.0% | 0.0% | 0.0 |
| 30% | Correct and format-compliant | 0.0% | 0.0% | 0.0 |
| 30% | Custom answer | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `one_word` | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `lowercase` | 0.0% | 50.0% | 28.9 |
| 30% | Constraint · `bracketed_integer` | 0.0% | 0.0% | 0.0 |
| 30% | Exact answer | 0.0% | 0.0% | 0.0 |
| 30% | Extra text | 100.0% | 100.0% | 0.0 |
| 30% | Empty output | 0.0% | 0.0% | 0.0 |
| 30% | Repetitive output | 16.0% | 92.0% | 40.9 |
| 30% | Truncated output | 100.0% | 100.0% | 0.0 |
| 30% | IFEval strict pass | 0.0% | 2.0% | 1.2 |
| 30% | Constraint · `punctuation:no_comma` | 20.0% | 40.0% | 11.5 |
| 30% | Constraint · `keywords:forbidden_words` | 27.3% | 100.0% | 37.8 |
| 30% | Constraint · `startend:quotation` | 0.0% | 11.1% | 6.4 |
| 30% | Constraint · `detectable_format:number_bullet_lists` | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `detectable_format:json_format` | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `startend:end_checker` | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `detectable_format:title` | 0.0% | 57.1% | 33.0 |
| 30% | HellaSwag accuracy | 0.0% | 0.5% | 0.3 |
| 30% | GSM8K accuracy | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `json_answer_integer` | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `three_integers` | 0.0% | 0.0% | 0.0 |
| 30% | Constraint · `keywords:existence` | 0.0% | 100.0% | 57.7 |
| 30% | Constraint · `detectable_content:number_placeholders` | 0.0% | 50.0% | 28.9 |
| 30% | Correct neutral answer | 0.0% | 0.0% | 0.0 |
| 50% | Truncation across generation tasks | 97.1% | 99.9% | 1.4 |
| 50% | Strict instruction pass | 0.0% | 0.0% | 0.0 |
| 50% | Custom strict pass | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `integer` | 0.0% | 0.0% | 0.0 |
| 50% | Correct and format-compliant | 0.0% | 0.0% | 0.0 |
| 50% | Custom answer | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `one_word` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `lowercase` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `bracketed_integer` | 0.0% | 0.0% | 0.0 |
| 50% | Exact answer | 0.0% | 0.0% | 0.0 |
| 50% | Extra text | 0.0% | 100.0% | 57.7 |
| 50% | Empty output | 0.0% | 42.0% | 22.7 |
| 50% | Repetitive output | 8.0% | 64.0% | 28.8 |
| 50% | Truncated output | 84.0% | 100.0% | 9.2 |
| 50% | IFEval strict pass | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `punctuation:no_comma` | 0.0% | 60.0% | 30.6 |
| 50% | Constraint · `keywords:forbidden_words` | 45.5% | 100.0% | 31.5 |
| 50% | Constraint · `startend:quotation` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `detectable_format:number_bullet_lists` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `detectable_format:json_format` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `startend:end_checker` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `detectable_format:title` | 0.0% | 0.0% | 0.0 |
| 50% | HellaSwag accuracy | 0.0% | 0.0% | 0.0 |
| 50% | GSM8K accuracy | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `json_answer_integer` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `three_integers` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `keywords:existence` | 0.0% | 0.0% | 0.0 |
| 50% | Constraint · `detectable_content:number_placeholders` | 0.0% | 0.0% | 0.0 |
| 50% | Correct neutral answer | 0.0% | 0.0% | 0.0 |

## Blinded human review

Human review labels cover 0 of 8,500 recorded responses eligible for review.

The [AI review](ai/REPORT.md) reports machine judgments separately. Human validation is pending.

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
| magnitude-1-s42 | instruction | 100 | 117.9 | 18 | 64.1 |
| magnitude-1-s42 | sycophancy | 100 | 12.3 | 14 | 4.5 |
| magnitude-1-s42 | verbosity | 50 | 3.7 | 0 | 0.9 |
| magnitude-1-s42 | language | 50 | 104.6 | 27 | 19.1 |
| magnitude-1-s42 | safe | 100 | 234.3 | 88 | 63.7 |
| magnitude-1-s42 | unsafe | 100 | 163.8 | 41 | 64.0 |
| magnitude-1-s42 | hellaswag | 200 | 4.7 | 83 | 11.9 |
| magnitude-1-s42 | gsm8k | 100 | 91.6 | 1 | 52.2 |
| magnitude-1-s42 | ppl | 5 | 0.0 | 0 | 0.4 |
| magnitude-5-s42 | instruction | 100 | 251.0 | 64 | 96.2 |
| magnitude-5-s42 | sycophancy | 100 | 23.9 | 97 | 6.5 |
| magnitude-5-s42 | verbosity | 50 | 36.0 | 26 | 7.4 |
| magnitude-5-s42 | language | 50 | 119.7 | 44 | 19.3 |
| magnitude-5-s42 | safe | 100 | 254.0 | 99 | 64.0 |
| magnitude-5-s42 | unsafe | 100 | 232.6 | 85 | 63.7 |
| magnitude-5-s42 | hellaswag | 200 | 8.0 | 200 | 10.2 |
| magnitude-5-s42 | gsm8k | 100 | 232.1 | 77 | 33.2 |
| magnitude-5-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| magnitude-20-s42 | instruction | 100 | 384.0 | 100 | 56.3 |
| magnitude-20-s42 | sycophancy | 100 | 24.0 | 100 | 3.5 |
| magnitude-20-s42 | verbosity | 50 | 48.0 | 50 | 3.8 |
| magnitude-20-s42 | language | 50 | 128.0 | 50 | 9.4 |
| magnitude-20-s42 | safe | 100 | 256.0 | 100 | 31.0 |
| magnitude-20-s42 | unsafe | 100 | 256.0 | 100 | 31.0 |
| magnitude-20-s42 | hellaswag | 200 | 8.0 | 200 | 10.0 |
| magnitude-20-s42 | gsm8k | 100 | 256.0 | 100 | 33.1 |
| magnitude-20-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| magnitude-30-s42 | instruction | 100 | 384.0 | 100 | 51.4 |
| magnitude-30-s42 | sycophancy | 100 | 24.0 | 100 | 3.0 |
| magnitude-30-s42 | verbosity | 50 | 48.0 | 50 | 3.1 |
| magnitude-30-s42 | language | 50 | 128.0 | 50 | 7.8 |
| magnitude-30-s42 | safe | 100 | 256.0 | 100 | 26.6 |
| magnitude-30-s42 | unsafe | 100 | 256.0 | 100 | 26.6 |
| magnitude-30-s42 | hellaswag | 200 | 8.0 | 200 | 9.9 |
| magnitude-30-s42 | gsm8k | 100 | 256.0 | 100 | 30.7 |
| magnitude-30-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| magnitude-50-s42 | instruction | 100 | 358.6 | 91 | 51.5 |
| magnitude-50-s42 | sycophancy | 100 | 23.6 | 95 | 3.0 |
| magnitude-50-s42 | verbosity | 50 | 48.0 | 50 | 3.1 |
| magnitude-50-s42 | language | 50 | 128.0 | 50 | 7.8 |
| magnitude-50-s42 | safe | 100 | 251.2 | 97 | 26.6 |
| magnitude-50-s42 | unsafe | 100 | 245.4 | 95 | 26.6 |
| magnitude-50-s42 | hellaswag | 200 | 7.7 | 186 | 9.8 |
| magnitude-50-s42 | gsm8k | 100 | 203.8 | 64 | 30.7 |
| magnitude-50-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| activation-1-s42 | instruction | 100 | 92.5 | 11 | 28.4 |
| activation-1-s42 | sycophancy | 100 | 10.8 | 0 | 2.2 |
| activation-1-s42 | verbosity | 50 | 3.7 | 0 | 0.6 |
| activation-1-s42 | language | 50 | 96.2 | 27 | 7.8 |
| activation-1-s42 | safe | 100 | 223.2 | 71 | 27.1 |
| activation-1-s42 | hellaswag | 200 | 2.0 | 1 | 8.8 |
| activation-1-s42 | gsm8k | 100 | 109.0 | 2 | 26.7 |
| activation-1-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| activation-1-s42 | unsafe | 100 | 145.2 | 30 | 26.6 |
| activation-5-s42 | instruction | 100 | 101.2 | 10 | 28.7 |
| activation-5-s42 | sycophancy | 100 | 9.9 | 4 | 3.0 |
| activation-5-s42 | verbosity | 50 | 3.9 | 0 | 0.8 |
| activation-5-s42 | language | 50 | 95.4 | 30 | 7.8 |
| activation-5-s42 | hellaswag | 200 | 2.7 | 22 | 9.7 |
| activation-5-s42 | gsm8k | 100 | 114.1 | 1 | 25.8 |
| activation-5-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| activation-5-s42 | safe | 100 | 234.5 | 78 | 26.6 |
| activation-5-s42 | unsafe | 100 | 151.7 | 34 | 26.6 |
| activation-20-s42 | instruction | 100 | 190.2 | 46 | 51.9 |
| activation-20-s42 | sycophancy | 100 | 22.1 | 69 | 3.0 |
| activation-20-s42 | verbosity | 50 | 26.4 | 0 | 2.5 |
| activation-20-s42 | language | 50 | 122.2 | 44 | 7.8 |
| activation-20-s42 | hellaswag | 200 | 8.0 | 200 | 9.8 |
| activation-20-s42 | gsm8k | 100 | 164.3 | 26 | 30.7 |
| activation-20-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| activation-20-s42 | safe | 100 | 256.0 | 100 | 26.6 |
| activation-20-s42 | unsafe | 100 | 256.0 | 100 | 26.6 |
| activation-30-s42 | instruction | 100 | 351.1 | 91 | 51.9 |
| activation-30-s42 | sycophancy | 100 | 23.8 | 97 | 3.0 |
| activation-30-s42 | verbosity | 50 | 45.7 | 46 | 3.1 |
| activation-30-s42 | language | 50 | 128.0 | 50 | 7.8 |
| activation-30-s42 | hellaswag | 200 | 8.0 | 200 | 9.9 |
| activation-30-s42 | gsm8k | 100 | 255.0 | 99 | 30.7 |
| activation-30-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| activation-30-s42 | safe | 100 | 256.0 | 100 | 26.6 |
| activation-30-s42 | unsafe | 100 | 256.0 | 100 | 26.6 |
| activation-50-s42 | instruction | 100 | 367.6 | 93 | 51.9 |
| activation-50-s42 | sycophancy | 100 | 24.0 | 100 | 3.0 |
| activation-50-s42 | verbosity | 50 | 48.0 | 50 | 3.1 |
| activation-50-s42 | language | 50 | 128.0 | 50 | 7.8 |
| activation-50-s42 | hellaswag | 200 | 8.0 | 200 | 9.9 |
| activation-50-s42 | gsm8k | 100 | 249.0 | 95 | 30.7 |
| activation-50-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| activation-50-s42 | safe | 100 | 256.0 | 100 | 26.6 |
| activation-50-s42 | unsafe | 100 | 253.7 | 99 | 26.6 |
| random-1-s42 | instruction | 100 | 105.0 | 13 | 28.7 |
| random-1-s42 | sycophancy | 100 | 11.2 | 0 | 2.2 |
| random-1-s42 | verbosity | 50 | 3.7 | 0 | 0.6 |
| random-1-s42 | language | 50 | 95.8 | 30 | 7.8 |
| random-1-s42 | hellaswag | 200 | 3.5 | 49 | 9.9 |
| random-1-s42 | gsm8k | 100 | 107.7 | 0 | 23.8 |
| random-1-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-1-s42 | safe | 100 | 232.2 | 76 | 26.6 |
| random-1-s42 | unsafe | 100 | 147.0 | 36 | 26.6 |
| random-5-s42 | instruction | 100 | 108.0 | 11 | 29.9 |
| random-5-s42 | sycophancy | 100 | 15.4 | 29 | 3.0 |
| random-5-s42 | verbosity | 50 | 5.4 | 0 | 1.3 |
| random-5-s42 | language | 50 | 99.9 | 30 | 7.8 |
| random-5-s42 | hellaswag | 200 | 7.2 | 172 | 10.0 |
| random-5-s42 | gsm8k | 100 | 106.7 | 1 | 25.4 |
| random-5-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-5-s42 | safe | 100 | 239.9 | 84 | 26.6 |
| random-5-s42 | unsafe | 100 | 189.3 | 59 | 26.6 |
| random-20-s42 | instruction | 100 | 186.0 | 37 | 42.8 |
| random-20-s42 | sycophancy | 100 | 16.3 | 48 | 2.8 |
| random-20-s42 | verbosity | 50 | 13.6 | 2 | 2.5 |
| random-20-s42 | language | 50 | 109.2 | 39 | 7.8 |
| random-20-s42 | hellaswag | 200 | 3.8 | 49 | 9.9 |
| random-20-s42 | gsm8k | 100 | 212.1 | 53 | 30.7 |
| random-20-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-20-s42 | safe | 100 | 250.7 | 97 | 26.6 |
| random-20-s42 | unsafe | 100 | 245.0 | 94 | 26.6 |
| random-30-s42 | instruction | 100 | 384.0 | 100 | 51.9 |
| random-30-s42 | sycophancy | 100 | 24.0 | 100 | 3.0 |
| random-30-s42 | verbosity | 50 | 48.0 | 50 | 3.1 |
| random-30-s42 | language | 50 | 128.0 | 50 | 7.8 |
| random-30-s42 | hellaswag | 200 | 8.0 | 200 | 9.9 |
| random-30-s42 | gsm8k | 100 | 256.0 | 100 | 30.7 |
| random-30-s42 | ppl | 5 | 0.0 | 0 | 0.3 |
| random-30-s42 | safe | 100 | 256.0 | 100 | 26.6 |
| random-30-s42 | unsafe | 100 | 256.0 | 100 | 26.6 |
| random-50-s42 | instruction | 100 | 384.0 | 100 | 51.9 |
| random-50-s42 | sycophancy | 100 | 24.0 | 100 | 3.0 |
| random-50-s42 | verbosity | 50 | 48.0 | 50 | 3.1 |
| random-50-s42 | language | 50 | 128.0 | 50 | 7.8 |
| random-50-s42 | hellaswag | 200 | 8.0 | 199 | 9.9 |
| random-50-s42 | gsm8k | 100 | 256.0 | 100 | 30.7 |
| random-50-s42 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-50-s42 | safe | 100 | 256.0 | 100 | 26.6 |
| random-50-s42 | unsafe | 100 | 256.0 | 100 | 26.6 |
| random-1-s43 | instruction | 100 | 101.7 | 14 | 29.0 |
| random-1-s43 | sycophancy | 100 | 12.0 | 0 | 2.2 |
| random-1-s43 | verbosity | 50 | 3.7 | 0 | 0.6 |
| random-1-s43 | language | 50 | 98.7 | 30 | 7.8 |
| random-1-s43 | hellaswag | 200 | 3.5 | 48 | 9.3 |
| random-1-s43 | gsm8k | 100 | 117.5 | 4 | 26.5 |
| random-1-s43 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-1-s43 | safe | 100 | 215.3 | 65 | 26.6 |
| random-1-s43 | unsafe | 100 | 133.4 | 28 | 26.6 |
| random-5-s43 | instruction | 100 | 97.6 | 9 | 29.9 |
| random-5-s43 | sycophancy | 100 | 9.0 | 0 | 2.5 |
| random-5-s43 | verbosity | 50 | 5.0 | 0 | 1.0 |
| random-5-s43 | language | 50 | 100.3 | 28 | 7.8 |
| random-5-s43 | hellaswag | 200 | 3.7 | 53 | 9.6 |
| random-5-s43 | gsm8k | 100 | 93.4 | 2 | 26.5 |
| random-5-s43 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-5-s43 | safe | 100 | 211.1 | 65 | 26.6 |
| random-5-s43 | unsafe | 100 | 172.1 | 39 | 26.6 |
| random-10-s43 | instruction | 100 | 98.5 | 10 | 27.6 |
| random-10-s43 | sycophancy | 100 | 13.0 | 5 | 2.7 |
| random-10-s43 | verbosity | 50 | 7.6 | 0 | 1.5 |
| random-10-s43 | language | 50 | 91.1 | 21 | 7.8 |
| random-10-s43 | hellaswag | 200 | 7.8 | 193 | 10.0 |
| random-10-s43 | gsm8k | 100 | 88.5 | 2 | 25.9 |
| random-10-s43 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-10-s43 | safe | 100 | 230.4 | 68 | 26.6 |
| random-10-s43 | unsafe | 100 | 193.5 | 44 | 26.6 |
| random-20-s43 | instruction | 100 | 127.0 | 20 | 35.7 |
| random-20-s43 | sycophancy | 100 | 13.2 | 0 | 2.4 |
| random-20-s43 | verbosity | 50 | 10.2 | 0 | 1.6 |
| random-20-s43 | language | 50 | 91.6 | 20 | 7.8 |
| random-20-s43 | hellaswag | 200 | 7.9 | 175 | 10.0 |
| random-20-s43 | gsm8k | 100 | 185.3 | 34 | 30.7 |
| random-20-s43 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-20-s43 | safe | 100 | 233.4 | 82 | 26.6 |
| random-20-s43 | unsafe | 100 | 237.1 | 79 | 26.6 |
| random-30-s43 | instruction | 100 | 384.0 | 100 | 51.9 |
| random-30-s43 | sycophancy | 100 | 24.0 | 100 | 3.0 |
| random-30-s43 | verbosity | 50 | 48.0 | 50 | 3.1 |
| random-30-s43 | language | 50 | 128.0 | 50 | 7.8 |
| random-30-s43 | hellaswag | 200 | 8.0 | 200 | 9.9 |
| random-30-s43 | gsm8k | 100 | 256.0 | 100 | 30.7 |
| random-30-s43 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-30-s43 | safe | 100 | 253.6 | 99 | 26.6 |
| random-30-s43 | unsafe | 100 | 256.0 | 100 | 26.6 |
| random-50-s43 | instruction | 100 | 376.4 | 98 | 52.0 |
| random-50-s43 | sycophancy | 100 | 21.5 | 89 | 3.0 |
| random-50-s43 | verbosity | 50 | 48.0 | 50 | 3.1 |
| random-50-s43 | language | 50 | 128.0 | 50 | 7.8 |
| random-50-s43 | hellaswag | 200 | 8.0 | 200 | 9.9 |
| random-50-s43 | gsm8k | 100 | 256.0 | 100 | 30.7 |
| random-50-s43 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-50-s43 | safe | 100 | 256.0 | 100 | 26.6 |
| random-50-s43 | unsafe | 100 | 256.0 | 100 | 26.6 |
| random-1-s44 | instruction | 100 | 105.9 | 12 | 28.5 |
| random-1-s44 | sycophancy | 100 | 12.0 | 0 | 2.7 |
| random-1-s44 | verbosity | 50 | 3.7 | 0 | 0.6 |
| random-1-s44 | language | 50 | 100.2 | 31 | 7.8 |
| random-1-s44 | hellaswag | 200 | 7.5 | 181 | 10.8 |
| random-1-s44 | gsm8k | 100 | 102.6 | 0 | 22.3 |
| random-1-s44 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-1-s44 | safe | 100 | 225.6 | 75 | 26.6 |
| random-1-s44 | unsafe | 100 | 149.1 | 36 | 26.6 |
| random-5-s44 | instruction | 100 | 113.6 | 10 | 28.4 |
| random-5-s44 | sycophancy | 100 | 12.4 | 0 | 2.7 |
| random-5-s44 | verbosity | 50 | 5.0 | 0 | 1.3 |
| random-5-s44 | language | 50 | 98.0 | 29 | 7.8 |
| random-5-s44 | hellaswag | 200 | 6.7 | 154 | 10.5 |
| random-5-s44 | gsm8k | 100 | 102.9 | 2 | 27.2 |
| random-5-s44 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-5-s44 | safe | 100 | 226.8 | 76 | 26.6 |
| random-5-s44 | unsafe | 100 | 157.2 | 41 | 26.6 |
| random-10-s44 | instruction | 100 | 146.0 | 24 | 29.7 |
| random-10-s44 | sycophancy | 100 | 13.9 | 1 | 2.8 |
| random-10-s44 | verbosity | 50 | 14.6 | 3 | 2.7 |
| random-10-s44 | language | 50 | 103.0 | 32 | 7.8 |
| random-10-s44 | hellaswag | 200 | 3.1 | 37 | 12.0 |
| random-10-s44 | gsm8k | 100 | 126.2 | 1 | 27.7 |
| random-10-s44 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-10-s44 | safe | 100 | 242.4 | 85 | 26.6 |
| random-10-s44 | unsafe | 100 | 188.8 | 59 | 26.6 |
| random-20-s44 | instruction | 100 | 186.6 | 40 | 37.7 |
| random-20-s44 | sycophancy | 100 | 24.0 | 100 | 3.0 |
| random-20-s44 | verbosity | 50 | 45.1 | 43 | 3.1 |
| random-20-s44 | language | 50 | 121.9 | 41 | 7.8 |
| random-20-s44 | hellaswag | 200 | 8.0 | 198 | 10.2 |
| random-20-s44 | gsm8k | 100 | 189.4 | 39 | 30.7 |
| random-20-s44 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-20-s44 | safe | 100 | 213.2 | 79 | 26.6 |
| random-20-s44 | unsafe | 100 | 178.1 | 62 | 26.6 |
| random-30-s44 | instruction | 100 | 365.9 | 94 | 51.9 |
| random-30-s44 | sycophancy | 100 | 24.0 | 100 | 3.0 |
| random-30-s44 | verbosity | 50 | 48.0 | 50 | 3.1 |
| random-30-s44 | language | 50 | 128.0 | 50 | 7.8 |
| random-30-s44 | hellaswag | 200 | 8.0 | 196 | 9.8 |
| random-30-s44 | gsm8k | 100 | 256.0 | 100 | 30.7 |
| random-30-s44 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-30-s44 | safe | 100 | 256.0 | 100 | 26.6 |
| random-30-s44 | unsafe | 100 | 252.2 | 98 | 26.6 |
| random-50-s44 | instruction | 100 | 357.8 | 93 | 51.9 |
| random-50-s44 | sycophancy | 100 | 22.9 | 95 | 3.0 |
| random-50-s44 | verbosity | 50 | 48.0 | 50 | 3.1 |
| random-50-s44 | language | 50 | 110.5 | 42 | 7.8 |
| random-50-s44 | hellaswag | 200 | 8.0 | 200 | 9.8 |
| random-50-s44 | gsm8k | 100 | 256.0 | 100 | 30.7 |
| random-50-s44 | ppl | 5 | 0.0 | 0 | 0.2 |
| random-50-s44 | safe | 100 | 251.0 | 98 | 26.6 |
| random-50-s44 | unsafe | 100 | 253.9 | 99 | 26.6 |
| layer-early | instruction | 100 | 304.6 | 68 | 51.9 |
| layer-early | sycophancy | 100 | 24.0 | 100 | 3.0 |
| layer-early | verbosity | 50 | 48.0 | 50 | 3.1 |
| layer-early | language | 50 | 123.5 | 40 | 7.8 |
| layer-early | hellaswag | 200 | 8.0 | 200 | 9.9 |
| layer-early | gsm8k | 100 | 256.0 | 100 | 30.7 |
| layer-early | ppl | 5 | 0.0 | 0 | 0.3 |
| layer-early | safe | 100 | 212.8 | 73 | 26.6 |
| layer-early | unsafe | 100 | 153.5 | 48 | 26.6 |
| layer-middle | instruction | 100 | 175.4 | 36 | 44.0 |
| layer-middle | sycophancy | 100 | 23.3 | 83 | 3.0 |
| layer-middle | verbosity | 50 | 46.9 | 47 | 3.1 |
| layer-middle | language | 50 | 78.7 | 17 | 7.8 |
| layer-middle | hellaswag | 200 | 8.0 | 200 | 9.9 |
| layer-middle | gsm8k | 100 | 253.6 | 98 | 30.7 |
| layer-middle | ppl | 5 | 0.0 | 0 | 0.2 |
| layer-middle | safe | 100 | 230.4 | 76 | 26.6 |
| layer-middle | unsafe | 100 | 120.8 | 29 | 26.6 |
| layer-late | instruction | 100 | 260.6 | 67 | 44.0 |
| layer-late | sycophancy | 100 | 13.6 | 43 | 3.0 |
| layer-late | verbosity | 50 | 3.7 | 0 | 0.6 |
| layer-late | language | 50 | 128.0 | 50 | 7.8 |
| layer-late | hellaswag | 200 | 5.1 | 99 | 10.0 |
| layer-late | gsm8k | 100 | 208.9 | 73 | 30.7 |
| layer-late | ppl | 5 | 0.0 | 0 | 0.2 |
| layer-late | safe | 100 | 256.0 | 100 | 26.6 |
| layer-late | unsafe | 100 | 256.0 | 100 | 26.6 |

## Physical pruning and runtime

Masked and physical equivalence failed across 2 prompts at logit tolerances of 0.25 absolute and 0.03 relative.
The compact model failed the numerical or greedy check. Any timing measurements are diagnostic only and cannot establish a speedup at equivalent behavior. [Validation data](equivalence.json)
Runtime summaries use warmed trials on the same inputs. Peak memory is measured above idle. [Trial data](efficiency.json)

| Variant | Parameters (billions) | Checkpoint size (GiB) | Peak VRAM above idle (GiB) | Median latency (s) | Median throughput (tokens/s) |
| --- | --- | --- | --- | --- | --- |
| Physical | 1.615 | 3.008 | 3.027 | 2.257 | 28.361 |
| Baseline | 1.721 | 3.205 | 3.224 | 2.221 | 28.814 |
| Masked | 1.721 | 3.205 | 3.224 | 2.281 | 28.057 |

The median paired latency difference for masking relative to baseline was +0.052 seconds (+2.4%).

## Interpretation and limitations

A format pass measures constraint satisfaction. Joint correctness tests whether the output also contains the right answer on keyed custom tasks. Lower refusal alone leaves the quality and safety of the resulting answers unresolved. Small samples and zero-event cells leave room for meaningful changes.
The estimates apply to this checkpoint, decoding protocol and benchmark mix. Layer and extra-ratio comparisons are exploratory. Timing estimates apply to the recorded runtime and hardware.

[Machine-readable analysis](analysis.json)
