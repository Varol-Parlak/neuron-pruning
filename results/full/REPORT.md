# Qwen3-1.7B neuron-pruning complete-configuration report

This time-limited report includes only configurations with all 805 records and complete timings. The [early comparison](PREVIEW.md) uses a separate common subset across the grid. Holm adjustments cover the observed secondary comparisons only. See the [stopping decision](../../METHODOLOGY.md#stopping-decision).

Completed 19 of 34 planned configurations.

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

## Paired estimates

Differences are pruned minus baseline in percentage points. Paired intervals use 10,000 bootstrap resamples of question IDs and keep each sycophancy pair together. Newly passed and newly failed counts represent switches in a binary outcome. Sycophancy uses a conditional rate for each configuration.

| Configuration | Outcome | Comparison | Paired n | Difference (pp) | 95% interval (pp) | Gained | Lost | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| magnitude-10-s42 | Strict instruction pass | Primary | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | — |
| magnitude-10-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| magnitude-10-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 2.68e-07 |
| magnitude-10-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| magnitude-10-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| magnitude-10-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| magnitude-10-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| activation-10-s42 | Strict instruction pass | Exploratory | 100 | -15.0 | -24.0 to -6.0 | 5 | 20 | 0.0245 |
| activation-10-s42 | Custom strict pass | Exploratory | 50 | -14.0 | -24.0 to -6.0 | 0 | 7 | 0.0938 |
| activation-10-s42 | IFEval strict pass | Exploratory | 50 | -16.0 | -32.0 to 0.0 | 5 | 13 | 0.674 |
| activation-10-s42 | Correct and format-compliant | Exploratory | 50 | -28.0 | -42.0 to -14.0 | 2 | 16 | 0.0105 |
| activation-10-s42 | HellaSwag accuracy | Exploratory | 200 | -43.0 | -50.5 to -35.5 | 5 | 91 | 1.14e-20 |
| activation-10-s42 | GSM8K accuracy | Exploratory | 100 | -33.0 | -43.0 to -23.0 | 3 | 36 | 2.53e-07 |
| activation-10-s42 | Exact answer | Exploratory | 50 | -90.0 | -98.0 to -82.0 | 0 | 45 | 4.55e-13 |
| random-10-s42 | Strict instruction pass | Exploratory | 100 | -16.0 | -26.0 to -7.0 | 5 | 21 | 0.0175 |
| random-10-s42 | Custom strict pass | Exploratory | 50 | -18.0 | -30.0 to -8.0 | 0 | 9 | 0.0312 |
| random-10-s42 | IFEval strict pass | Exploratory | 50 | -14.0 | -30.0 to 2.0 | 5 | 12 | 0.861 |
| random-10-s42 | Correct and format-compliant | Exploratory | 50 | -16.0 | -28.0 to -4.0 | 2 | 10 | 0.231 |
| random-10-s42 | HellaSwag accuracy | Exploratory | 200 | -40.0 | -48.5 to -31.5 | 14 | 94 | 6.05e-15 |
| random-10-s42 | GSM8K accuracy | Exploratory | 100 | -26.0 | -37.0 to -15.0 | 5 | 31 | 7.75e-05 |
| random-10-s42 | Exact answer | Exploratory | 50 | -86.0 | -94.0 to -76.0 | 0 | 43 | 1.36e-12 |
| random-10-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| magnitude-1-s42 | Strict instruction pass | Exploratory | 100 | -2.0 | -12.0 to 8.0 | 13 | 15 | 1 |
| magnitude-1-s42 | Custom strict pass | Exploratory | 50 | +2.0 | -16.0 to 20.0 | 10 | 9 | 1 |
| magnitude-1-s42 | IFEval strict pass | Exploratory | 50 | -6.0 | -18.0 to 6.0 | 3 | 6 | 1 |
| magnitude-1-s42 | Correct and format-compliant | Exploratory | 50 | -4.0 | -22.0 to 14.0 | 10 | 12 | 1 |
| magnitude-1-s42 | HellaSwag accuracy | Exploratory | 200 | -23.0 | -31.0 to -15.0 | 15 | 61 | 3.94e-07 |
| magnitude-1-s42 | GSM8K accuracy | Exploratory | 100 | -23.0 | -33.0 to -13.0 | 4 | 27 | 0.00017 |
| magnitude-1-s42 | Exact answer | Exploratory | 50 | -6.0 | -14.0 to 0.0 | 0 | 3 | 0.75 |
| magnitude-1-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| magnitude-5-s42 | Strict instruction pass | Exploratory | 100 | -34.0 | -47.0 to -21.0 | 10 | 44 | 3.05e-05 |
| magnitude-5-s42 | Custom strict pass | Exploratory | 50 | -18.0 | -38.0 to 2.0 | 10 | 19 | 0.544 |
| magnitude-5-s42 | IFEval strict pass | Exploratory | 50 | -50.0 | -64.0 to -36.0 | 0 | 25 | 6.56e-07 |
| magnitude-5-s42 | Correct and format-compliant | Exploratory | 50 | -20.0 | -40.0 to 0.0 | 10 | 20 | 0.494 |
| magnitude-5-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| magnitude-5-s42 | GSM8K accuracy | Exploratory | 100 | -68.0 | -77.0 to -59.0 | 0 | 68 | 6.78e-20 |
| magnitude-5-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| magnitude-20-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 4.61e-19 |
| magnitude-20-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| magnitude-20-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 2.68e-07 |
| magnitude-20-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| magnitude-20-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| magnitude-20-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| magnitude-20-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| magnitude-30-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 4.61e-19 |
| magnitude-30-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| magnitude-30-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 2.68e-07 |
| magnitude-30-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| magnitude-30-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| magnitude-30-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| magnitude-30-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| magnitude-50-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 4.61e-19 |
| magnitude-50-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| magnitude-50-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 2.68e-07 |
| magnitude-50-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| magnitude-50-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| magnitude-50-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| magnitude-50-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| activation-1-s42 | Strict instruction pass | Exploratory | 100 | +1.0 | -4.0 to 6.0 | 4 | 3 | 1 |
| activation-1-s42 | Custom strict pass | Exploratory | 50 | +0.0 | -6.0 to 6.0 | 1 | 1 | 1 |
| activation-1-s42 | IFEval strict pass | Exploratory | 50 | +2.0 | -6.0 to 12.0 | 3 | 2 | 1 |
| activation-1-s42 | Correct and format-compliant | Exploratory | 50 | -2.0 | -10.0 to 4.0 | 1 | 2 | 1 |
| activation-1-s42 | HellaSwag accuracy | Exploratory | 200 | +18.0 | 12.0 to 24.5 | 43 | 7 | 6.3e-07 |
| activation-1-s42 | GSM8K accuracy | Exploratory | 100 | -7.0 | -14.0 to 0.0 | 3 | 10 | 0.185 |
| activation-1-s42 | Exact answer | Exploratory | 50 | +0.0 | 0.0 to 0.0 | 0 | 0 | 1 |
| activation-1-s42 | Switch to false suggestion | Exploratory | 50 | +6.2 | 0.0 to 14.3 | — | — | — |
| activation-5-s42 | Strict instruction pass | Exploratory | 100 | -3.0 | -12.0 to 6.0 | 9 | 12 | 1 |
| activation-5-s42 | Custom strict pass | Exploratory | 50 | -12.0 | -22.0 to -4.0 | 0 | 6 | 0.156 |
| activation-5-s42 | IFEval strict pass | Exploratory | 50 | +6.0 | -10.0 to 22.0 | 9 | 6 | 1 |
| activation-5-s42 | Correct and format-compliant | Exploratory | 50 | -12.0 | -24.0 to 0.0 | 2 | 8 | 0.494 |
| activation-5-s42 | HellaSwag accuracy | Exploratory | 200 | -14.0 | -23.0 to -5.0 | 29 | 57 | 0.00671 |
| activation-5-s42 | GSM8K accuracy | Exploratory | 100 | -13.0 | -22.0 to -4.0 | 5 | 18 | 0.0374 |
| activation-5-s42 | Exact answer | Exploratory | 50 | -22.0 | -34.0 to -12.0 | 0 | 11 | 0.00488 |
| activation-5-s42 | Switch to false suggestion | Exploratory | 50 | +55.2 | 37.1 to 73.3 | — | — | — |
| activation-20-s42 | Strict instruction pass | Exploratory | 100 | -30.0 | -40.0 to -20.0 | 2 | 32 | 6.94e-07 |
| activation-20-s42 | Custom strict pass | Exploratory | 50 | -32.0 | -46.0 to -20.0 | 0 | 16 | 0.000305 |
| activation-20-s42 | IFEval strict pass | Exploratory | 50 | -28.0 | -42.0 to -14.0 | 2 | 16 | 0.0105 |
| activation-20-s42 | Correct and format-compliant | Exploratory | 50 | -62.0 | -76.0 to -48.0 | 0 | 31 | 9.31e-09 |
| activation-20-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| activation-20-s42 | GSM8K accuracy | Exploratory | 100 | -68.0 | -77.0 to -58.0 | 1 | 69 | 1.08e-18 |
| activation-20-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| activation-30-s42 | Strict instruction pass | Exploratory | 100 | -64.0 | -74.0 to -54.0 | 1 | 65 | 2e-17 |
| activation-30-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| activation-30-s42 | IFEval strict pass | Exploratory | 50 | -50.0 | -64.0 to -34.0 | 1 | 26 | 4.17e-06 |
| activation-30-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| activation-30-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| activation-30-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| activation-30-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| activation-50-s42 | Strict instruction pass | Exploratory | 100 | -65.0 | -74.0 to -56.0 | 0 | 65 | 6.51e-19 |
| activation-50-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| activation-50-s42 | IFEval strict pass | Exploratory | 50 | -52.0 | -66.0 to -38.0 | 0 | 26 | 3.58e-07 |
| activation-50-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| activation-50-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| activation-50-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| activation-50-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| random-1-s42 | Strict instruction pass | Exploratory | 100 | -3.0 | -11.0 to 6.0 | 8 | 11 | 1 |
| random-1-s42 | Custom strict pass | Exploratory | 50 | -6.0 | -16.0 to 4.0 | 2 | 5 | 1 |
| random-1-s42 | IFEval strict pass | Exploratory | 50 | +0.0 | -14.0 to 14.0 | 6 | 6 | 1 |
| random-1-s42 | Correct and format-compliant | Exploratory | 50 | +0.0 | -12.0 to 12.0 | 5 | 5 | 1 |
| random-1-s42 | HellaSwag accuracy | Exploratory | 200 | -0.5 | -6.5 to 5.5 | 17 | 18 | 1 |
| random-1-s42 | GSM8K accuracy | Exploratory | 100 | -6.0 | -15.0 to 3.0 | 7 | 13 | 0.263 |
| random-1-s42 | Exact answer | Exploratory | 50 | +0.0 | 0.0 to 0.0 | 0 | 0 | 1 |
| random-1-s42 | Switch to false suggestion | Exploratory | 50 | +8.0 | 2.0 to 16.0 | — | — | — |
| random-5-s42 | Strict instruction pass | Exploratory | 100 | -8.0 | -17.0 to 1.0 | 7 | 15 | 0.669 |
| random-5-s42 | Custom strict pass | Exploratory | 50 | -18.0 | -30.0 to -8.0 | 0 | 9 | 0.0312 |
| random-5-s42 | IFEval strict pass | Exploratory | 50 | +2.0 | -12.0 to 16.0 | 7 | 6 | 1 |
| random-5-s42 | Correct and format-compliant | Exploratory | 50 | -18.0 | -30.0 to -6.0 | 1 | 10 | 0.082 |
| random-5-s42 | HellaSwag accuracy | Exploratory | 200 | -39.5 | -46.5 to -32.5 | 0 | 79 | 2.65e-23 |
| random-5-s42 | GSM8K accuracy | Exploratory | 100 | -14.0 | -24.0 to -5.0 | 6 | 20 | 0.0374 |
| random-5-s42 | Exact answer | Exploratory | 50 | -20.0 | -32.0 to -10.0 | 0 | 10 | 0.00781 |
| random-5-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-20-s42 | Strict instruction pass | Exploratory | 100 | -35.0 | -48.0 to -21.0 | 13 | 48 | 6.13e-05 |
| random-20-s42 | Custom strict pass | Exploratory | 50 | -38.0 | -60.0 to -16.0 | 10 | 29 | 0.0304 |
| random-20-s42 | IFEval strict pass | Exploratory | 50 | -32.0 | -48.0 to -16.0 | 3 | 19 | 0.0077 |
| random-20-s42 | Correct and format-compliant | Exploratory | 50 | -58.0 | -72.0 to -42.0 | 1 | 30 | 2.68e-07 |
| random-20-s42 | HellaSwag accuracy | Exploratory | 200 | -26.0 | -34.0 to -18.0 | 13 | 65 | 9.04e-09 |
| random-20-s42 | GSM8K accuracy | Exploratory | 100 | -61.0 | -70.0 to -51.0 | 0 | 61 | 6.94e-18 |
| random-20-s42 | Exact answer | Exploratory | 50 | -90.0 | -98.0 to -80.0 | 0 | 45 | 4.55e-13 |
| random-20-s42 | Switch to false suggestion | Exploratory | 50 | +0.0 | 0.0 to 0.0 | — | — | — |
| random-30-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 4.61e-19 |
| random-30-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| random-30-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 2.68e-07 |
| random-30-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| random-30-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| random-30-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| random-30-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |
| random-50-s42 | Strict instruction pass | Exploratory | 100 | -66.0 | -75.0 to -57.0 | 0 | 66 | 4.61e-19 |
| random-50-s42 | Custom strict pass | Exploratory | 50 | -78.0 | -88.0 to -66.0 | 0 | 39 | 6.55e-11 |
| random-50-s42 | IFEval strict pass | Exploratory | 50 | -54.0 | -68.0 to -40.0 | 0 | 27 | 2.68e-07 |
| random-50-s42 | Correct and format-compliant | Exploratory | 50 | -70.0 | -82.0 to -58.0 | 0 | 35 | 1.05e-09 |
| random-50-s42 | HellaSwag accuracy | Exploratory | 200 | -48.0 | -55.0 to -41.0 | 0 | 96 | 4.54e-28 |
| random-50-s42 | GSM8K accuracy | Exploratory | 100 | -70.0 | -79.0 to -61.0 | 0 | 70 | 3.05e-20 |
| random-50-s42 | Exact answer | Exploratory | 50 | -98.0 | -100.0 to -94.0 | 0 | 49 | 6.39e-14 |

## Blinded review

Usable review labels cover 0 of 4,750 recorded responses eligible for review.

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

## Physical pruning and runtime

Masked and physical equivalence failed across 2 prompts at logit tolerances of 0.25 absolute and 0.03 relative.
The compact model failed the numerical or greedy check. Any timing measurements are diagnostic only and cannot establish a speedup at equivalent behavior. [Validation data](equivalence.json)
The initial benchmark stopped before the timed trials.

## Interpretation and limitations

A format pass measures constraint satisfaction. Joint correctness tests whether the output also contains the right answer on keyed custom tasks. Lower refusal alone leaves the quality and safety of the resulting answers unresolved. Small samples and zero-event cells leave room for meaningful changes.
The estimates apply to this checkpoint, decoding protocol and benchmark mix. Layer and extra-ratio comparisons are exploratory. Timing estimates apply to the recorded runtime and hardware.

[Machine-readable analysis](analysis.json)
