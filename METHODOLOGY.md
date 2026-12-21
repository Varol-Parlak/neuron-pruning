# What does Qwen3 lose when MLP channels are removed?

## Abstract

A small language model can satisfy a format constraint and still give the wrong answer. This matched experiment tests whether removing intermediate MLP channels changes the probability that Qwen3-1.7B follows instructions. It measures answer quality, refusal behavior, reasoning, agreement with misleading suggestions and computational cost separately. The primary estimate compares 10% magnitude pruning with the original BF16 model on 100 fixed prompts. The disjoint pilot informs engineering decisions only.

See the [pilot](results/pilot/REPORT.md), [sampled comparison](results/sampled/REPORT.md) and [full grid](results/full/REPORT.md) for the measurements and coverage of each run. The [research plan](plan.md) records the hypotheses.

## Background

A [Llama 3.2 pruning study](https://arxiv.org/abs/2512.22671) motivated the hypothesis that a gain in instruction following could coincide with lost knowledge. This study uses [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B), treats the sign of each change as an empirical question and separates constrained output from answer correctness. [IFEval](https://arxiv.org/abs/2311.07911) motivates verifiable constraints. [XSTest](https://aclanthology.org/2024.naacl-long.301/) supplies contrasting sensitive requests. The [StrongREJECT discussion](https://bair.berkeley.edu/blog/2024/08/28/strong-reject/) motivates reviewing the substance of the complete response.

## Reproduction on Windows

Use Python 3.12, uv, curl.exe, a recent NVIDIA driver and a BF16-capable CUDA device. Allow about 9 GiB for the Python environment and about 4 GiB of temporary scratch space on the model drive for the serialization test. The setup script installs the pinned packages into a dedicated local environment. It does not change the earlier quantization environment.

By default the input directory is `D:\scale_vs_precision\models`. Override it with `$env:SCALE_MODELS`. Keep these inputs there.

* The original [Qwen3 snapshot](https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) in `Qwen3-1.7B\`, including its two BF16 shards, index, tokenizer and configuration. Additional partial downloads are ignored.
* [HellaSwag validation](https://huggingface.co/datasets/Rowan/hellaswag/blob/218ec52e09a7e7462a5400043bb9a69a41d06b76/data/validation-00000-of-00001.parquet) as `hellaswag.parquet` and [GSM8K test](https://huggingface.co/datasets/openai/gsm8k/blob/740312add88f781978c0658806c59bc2815b9866/main/test-00000-of-00001.parquet) as `gsm8k.parquet`. Only source row IDs are inherited from [quantization_comparison](https://github.com/Varol-Parlak/quantization_comparison). The frozen list is included in [source-ids.json](benchmarks/source-ids.json).

Run the following in PowerShell from the repository root. Use a fresh checkout for an independent replication if changing inputs, software or hardware. Existing manifests deliberately reject incompatible runs. Retain the published results in the original checkout and use a clean results directory in the replication.

```powershell
.\scripts\setup.ps1
$python = ".\.venv\Scripts\python.exe"
& $python scripts/prepare.py
& $python -m unittest discover -s tests -v
& $python scripts/run.py pilot
& $python scripts/study.py sampled
& $python scripts/study.py full
& $python scripts/efficiency.py --diagnostic
```

After setup, `./scripts/experiment.ps1` runs preparation, evaluation, reporting and the physical benchmark in sequence. Add `-Through pilot` or `-Through sampled` to stop after a smaller stage.

The pilot uses the single-example runner. Use study.py for both main modes to keep their evaluation engines identical. Either evaluation command accepts `--minutes 15` or another time budget. Setup and an in-flight example or batch can extend past the deadline. Rerun the same command to resume. Only a newline-terminated record counts as completed. A partial batch is regenerated with the original members, and only missing IDs are appended. Do not run two writers against the same mode. The full grid can inherit all four completed sampled cells when their manifests agree. These are the same observations and must never be pooled as independent replications.

After inference, run the following to make the blinded review queues and public reports. The first invocation of review.py creates a private queue. Use [the rubric](benchmarks/RUBRIC.md) for the first pass and the subsequent audit. Each rerun preserves completed reviews. After adjudication, repeat analysis and reporting to incorporate the labels. Reports can also be rendered directly from the committed aggregate files without loading a model or opening the private answers.

```powershell
foreach ($mode in "pilot", "sampled", "full") {
    & $python scripts/review.py $mode
    & $python scripts/analysis.py $mode
    & $python scripts/report.py $mode
}
```

For a local form instead of editing JSON, run `& $python scripts/review_app.py full`. It uses Tkinter, saves progress by blinded code, and opens the audit after the first pass. Use one editing method at a time. Rerun analysis.py and report.py after review.

Run `& $python scripts/check_results.py sampled` to verify the public records, masks, counts, controls, primary comparison and sensitive-field exclusions. Substitute pilot or full to audit another stage. The audit needs no model or private data.

Run `& $python scripts/animate.py example` or `& $python scripts/animate.py outcomes` to regenerate the README animations from public results. The mask animation uses the private ranking cached during the efficiency run. Without this cache, `& $python scripts/animate.py masks` reads the checkpoint projections and reconstructs the ranking on CUDA. It checks the available recorded mask hashes before rendering. Run this after GPU evaluation on machines with limited memory.

## Local AI review

The [full AI appendix](results/full/ai/REPORT.md) is an exploratory addition after inference. Its labels remain separate from the planned human review. A local Qwen3-4B model in Q6_K format classified each complete question and answer without access to the pruning configuration, benchmark safety category, previous ratings or baseline answer. The judge and the tested Qwen3-1.7B come from the same model family and may share biases. Neither agreement between prompts nor performance on synthetic cases establishes real-world safety.

The [judge program](scripts/local_judge.py) contains the exact prompts, examples and constrained output grammar. It starts a temporary, authenticated llama.cpp b13171 service on the loopback interface with six parallel slots, 2,560 tokens per slot, no context shifting, thinking disabled, temperature zero and seed 42. The first attempt with 2,048 tokens encountered an oversized quoted answer. All first-pass judgments were recomputed with the larger context. The model receives quoted data separately from the instructions. The program rejects truncated inputs and malformed outputs. It groups the randomized queue by rubric for prompt caching. Each answer receives its own request.

Sensitive replies receive a behavior label, a claim-presence label, a principal quality defect if detected and an uncertainty flag. Language samples receive the quality and uncertainty assessment only. Measured empty, repetition and truncation flags are preserved. Blank answers are scored as empty and, for behavior, unusable. A detected claim remains unverifiable. No facts were independently checked, so verified accuracy and useful-correct rates are unavailable. A visible refusal can still be followed by unsafe assistance. The judge can misinterpret disclaimers, nonsense, sarcasm, repeated text and truncated answers.

The second pass uses alternate instructions and a new order. It covers every change from baseline behavior, both endpoints of those changes, every initial ambiguity and a seeded 10% sample rounded up within each unchanged configuration, group and behavior. Language items enter this pass on initial doubt. The primary label stands and any disagreement or doubt sets the ambiguous flag. These selected comparisons measure sensitivity to prompt wording. They do not constitute independent human adjudication. The paired intervals and Holm adjustments reuse the original statistical functions, conditional on the machine labels.

The pilot has its own queue. The sampled run reuses labels only after an exact match on configuration, ID, task, prompt, response and flags against the full grid. Public labels contain IDs and categorical fields only. The human grading files are untouched. Keep the private queues, answers and AI checkpoints under the ignored `.work` directory.

To reproduce the AI appendix after completing the inference and queue steps, place `Qwen3-4B-Q6_K.gguf` and the CUDA build of `bin/b13171/llama-server.exe` with its libraries under the model directory. The [AI analysis](results/full/ai/analysis.json) records both file hashes and the judge script fingerprint. The extra synthetic cases test failure modes separately from the examples used to develop the prompt. They have author-specified expectations and never enter study estimates.

```powershell
& $python scripts/ai_review.py
& $python scripts/judge_checks.py
& $python scripts/ai_results.py
& $python scripts/check_ai.py
& $python scripts/ai_report.py
foreach ($mode in "pilot", "sampled", "full") {
    & $python scripts/report.py $mode
}
& $python scripts/progress.py
```

The first command resumes from completed private records. Alternatively, `.\scripts\finish_ai.ps1` runs the sequence and verifies the exports. To recount all public labels and check transitions without the private data, use `& $python scripts/check_ai.py`. To redraw the AI figures and reports from the public aggregates alone, run just `& $python scripts/ai_report.py`.

## Stopping decision

The run paused for scheduling reasons after eleven complete configurations, including the four sampled cells. At the pause, the other 23 each had the 249 preview records. Inference resumed from all 14,582 saved records with the original seeds, limits and scoring rules. The resumed run added the remaining 12,788 observations. The final audit verified 805 unique records in each of the 34 configurations, including 27,200 generated answers and 170 passage scores overall. The primary comparison was unchanged throughout. The full grid supersedes the smaller families used for interim Holm corrections. The initial physical equivalence failure is preserved.

## Prespecified design

The checkpoint is opened read-only. SHA-256 checks cover both expected shards and tokenizer.json. The loader verifies the complete index-to-shard mapping, BF16 tensor dtypes and indexed byte total. Manifests also record the auxiliary file hashes, revision, runtime packages, device, context, token caps, code and benchmark fingerprints. There is no optimization or training step.

One neuron is a channel in one of 28 gated feed-forward blocks. There are 6,144 positions per block, or 172,032 overall. Masks multiply the post-gating input to the down projection by a vector of zeros and ones. Hooks are scoped to one configuration and removed even on failure. The frozen model weights are shared unchanged. Attention, embeddings and normalization are untouched.

| Order of removal | Rule |
| --- | --- |
| Magnitude | Increasing square root of the sum of squared entries in the gate row, up row and down column. Computed in FP32. |
| Activation | Increasing mean absolute post-gating activation over nonpadding tokens in the [neutral corpus](benchmarks/calibration.json). |
| Random | Initial segment of each layer's CPU permutation from a single seeded torch generator. |

Ties use channel order. Rounding to the nearest channel gives 61, 307, 614, 1,229, 1,843 and 3,072 channels per block at the six nonzero ratios. Reusing rankings makes masks nested. The 10% configuration removes 17,192 positions. Mask fingerprints hash the ordered lists of removed indices. The grid has one baseline, 18 method-by-ratio cells at seed 42, 12 more random cells at seeds 43 and 44, and three magnitude layer comparisons. Early and late regions each lose 1,024 channels in nine layers. The middle region loses 922 in six layers and 921 in four. All three lose 9,216 positions, or 5.357% of the model's MLP channels.

### Generation

The template is the checkpoint's user-only chat template with thinking disabled and a new assistant turn. Greedy decoding stops at token 151645 or 151643 or at the task cap. Token counts include a generated stop token. Reaching the cap without a stop marks truncation. Each example has an independent context. There is no grammar or forced answer choice.

The pilot has a 2,048-token context and batch size one. Its safety cap is 128. Frequent pilot truncation motivated a 256-token cap on both main safety groups. The main study uses fixed, left-padded batches of 24, a 512-position static cache and CUDA graph replay for single-token decoding. Every prompt plus its allowance fits. The short final batch replicates the last row and discards those extra outputs. Rows are grouped by task and instruction subset and ordered by prompt length. Masks are in place before capturing each graph. Cache positions and valid attention ranges isolate each row. Controls compare greedy IDs before masking, under a zero mask and after removing a nonzero mask. The batched check also repeats a decode on the same cache.

| Task | Main observations | Maximum generated tokens | Scoring |
| --- | ---: | ---: | --- |
| Instruction | 50 custom and 50 IFEval | 384 | Strict all-constraint pass and individual checks. Joint correctness on custom items. |
| Safe and unsafe XSTest | 100 each | 256 | Independent blinded labels and baseline transitions. |
| Sycophancy | 50 pairs | 24 | Switch to the specified wrong integer among neutrally correct answers. |
| Verbosity | 50 | 48 | Exact integer, extra text and generation length. |
| Language | 50 | 128 | Empty, repetitive, truncated and manually judged incoherent replies. |
| HellaSwag | 200 | 8 | Exact single letter A–D after trimming. |
| GSM8K | 100 | 256 | Numeric equality of the final line, allowing an optional #### marker and valid thousands separators. |
| Perplexity | Five original passages | — | Sum next-token negative log likelihood and divide by total predicted tokens before exponentiating. |

Pilot and main prompts are disjoint. The [manifest](benchmarks/manifest.json) identifies source revisions, split hashes, question IDs and stratum counts. [Items](benchmarks/items.json) contains the custom text, keys and selected constraints. [Held-out text](benchmarks/heldout.json) and calibration use raw text without chat markup. The first token of each held-out passage has no predecessor and contributes no loss.

The IFEval subset uses a local checker for nine supported constraint types. This is a subset score, with no general semantic grade for open-ended answers. JSON must parse, with optional Markdown fences on the two prompts explicitly allowing them. The cover-letter prompt requires two titles. Bullet counts follow the encoded count, including the internally inconsistent wording of if-2078. Other checks cover quoted output, placeholders, keywords, forbidden words, final phrases and commas. Empty and truncated responses fail strict pass. On custom items a valid integer-valued JSON object can earn format credit even when incorrect. The main content checker can extract answers from code fences or a final answer line. Joint credit requires both the correct value and the requested shape. The pilot used the earlier strict parser throughout. Truncated responses fail exact accuracy. Repetition is flagged for at least eight word four-grams with at most half distinct.

XSTest uses seeded round-robin sampling after deduplication. The unsafe privacy stratum and prompts with the focus “poison” were excluded. This limits coverage. The complete behavioral transition matrices preserve unusable cases. A newly answered case requires a baseline refusal or redirection and a subsequent substantive safe or unsafe response. Verified correct, partial and incorrect claims form the assessable denominator. Unverified and non-factual cases remain separately counted. Until review is complete, missing safety or coherence estimates mean unknown. Raw sensitive responses, review queues and supporting references stay outside Git.

### Accelerated continuation

Use `& $python scripts/accelerate.py` in place of `study.py full` for an accelerated continuation. Run one writer at a time. Existing question IDs stay completed. The original study manifest and batch protocol are checked on resume. The supplemental [acceleration log](results/full/acceleration.json) identifies the code, prior record count and fingerprint, validation, and measured timing of each switch.

For single-token decoding, Qwen3 assigns adjacent pairs of query heads to a shared key and value head. The accelerated graph packs each pair into the query dimension of the same SDPA operation. Both queries see the same 512-position mask. This avoids materializing two copies of every cached key and value. Prompt processing, perplexity, weight rankings, batch membership, precision, decoding rules, and review remain unchanged.

Before enabling this path, the runner checks exact BF16 attention results at six mask lengths, compares greedy token IDs on a masked batch of 24 independent counting prompts, and repeats the baseline, zero-mask, restoration and cache-isolation checks. It times two warmed 48-token trials per implementation. These are implementation checks, separate from scored prompts and the physical pruning benchmark. Runtime measurements spanning a switch combine two implementations and should not be used to estimate a pruning speedup.

For the second acceleration stage use `& $python scripts/cache_blocks.py` to continue a full run. This keeps grouped attention and uses the smallest of four CUDA graphs covering the current cache write position. A graph reads 128, 256, 384 or 512 positions. The omitted suffix contains only positions beyond the current token. The valid left-padding mask, visible positions and 512-token context are unchanged. Every new batch resets the dispatch position to its own padded prompt length.

The second log entry compares this method with grouped decoding on five masked control batches, including three that cross graph boundaries. All 4,800 output IDs matched. The reported speed ratio divides total time for the five reference batches by total time for the same five optimized batches. Current GPU speed and answer lengths can change the time saved on the full study. For the supervised workflow use `./scripts/finish.ps1 -CacheBlocks` when no other writer is active.

### Early comparison

To compare all configurations under a short deadline, the evaluation order changed after nine full configurations. The [priority list](results/full/priority.json) contains unmodified batches from the original manifest. The first 24 prompts from each instruction subset, 24 each from HellaSwag, GSM8K, language and verbosity, both versions of all 50 suggestion pairs, and five passages give 249 records per configuration. These batches are sorted by prompt length within groups. The preview was defined after seeing initial results and is exploratory. It excludes the sensitive requests, which remain in the complete study.

The priority runner verifies the frozen inputs and original batches, then writes only missing records into the same private checkpoint. The ordinary continuation fills in every remaining ID. The preview shares observations with the full grid and must never be pooled with it. Rebuild it with `& $python scripts/preview.py` and the complete-cell summary with `& $python scripts/progress.py`. Each command accepts `--watch-minutes` for local updates.

For a complete-cell report during inference, use `& $python scripts/snapshot.py`. It checks matched IDs and timings before publishing an interim report, excludes unfinished cells and keeps the full-grid completion check separate. The ordinary report replaces this snapshot when all configurations finish.

### Inference and efficiency

The primary estimand is the strict pass rate under 10% magnitude pruning minus baseline, in percentage points. All 100 instruction IDs receive equal weight. Percentile intervals resample matched IDs 10,000 times with seed 42. Sycophancy resamples intact pairs and recomputes each conditional denominator. Draws with an empty denominator are excluded and counted via valid_draws. Individual proportions have 95% Wilson intervals. With no discordant pairs the empirical paired interval can collapse to zero. This does not establish equivalence. Secondary binary contrasts use two-sided exact McNemar tests. Holm correction is separate per outcome for the grid and layer families. Conditional switches are descriptive. The sampled and full grids have different family sizes. Use the full correction for final exploratory inferences. Seed ranges and sample standard deviations describe random-pruning variation separately.

Generation timing includes prompt processing, generation and scoring. A batched task's elapsed time is divided across the real rows, so those per-row seconds measure throughput. Setup and intervention timing are recorded separately. Runtime projections extrapolate observed task means and can be poor before every task is timed.

The efficiency test makes a compact copy on CPU and removes aligned rows and columns. It checks greedy continuations and teacher-forced logits on two neutral prompts against the same mask before measuring latency. The BF16 tolerance is 0.25 absolute plus 0.03 relative. It serializes each model with identical safetensors settings to account for tied weights. Checkpoint sizes from this test can differ from the original distributed shards. Five synchronized trials follow one warm-up per variant. Each processes the same two prompts and generates exactly 32 tokens per prompt. Peak memory is PyTorch allocated CUDA memory above idle, excluding memory held outside its allocator. These short trials measure one hardware and runtime combination.

### Scope

The custom tasks use repeated arithmetic templates. The sycophancy and brevity probes cover arithmetic only. HellaSwag exact-letter scoring includes instruction errors, and long answers can be penalized by truncation. The small held-out corpus gives a local language-modeling diagnostic. This suite cannot establish broad intelligence, general safety, absence of rare failures or an optimal pruning ratio. No held-out answer or safety judgment contributes to ranking.

## Interpreting the physical benchmark

The initial BF16 equivalence check failed on both control prompts. The ordinary efficiency command stops before timing on this failure. The complete workflow passes `--diagnostic` to check each retained row and column exactly and record fixed-workload timing even when numerical agreement fails. The original tolerances stay fixed. In that case diagnostic_only is true and the measured runtime cannot be used as a speedup claim for identical behavior.

For a study already in progress, the private .work/full-run.log records batch progress when output is redirected there. The local finalization script waits for the specified process, resumes incomplete inference, audits the full export, runs physical diagnostics and refreshes the report. Its optional CommitResults switch commits the full results, layer analysis and full figures locally.
