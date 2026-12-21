from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import torch
from transformers import Qwen3Config, Qwen3ForCausalLM

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from efficiency import (benchmark, checkpoint_bytes, compact_fresh_copy, compare_validation, masking_overhead,
                        model_parameters, validation_probe)
from pruning import masked, physical_copy


class Efficiency(unittest.TestCase):
    @torch.inference_mode()
    def test_masked_and_saved_compact_model(self):
        torch.manual_seed(42)
        config = Qwen3Config(vocab_size=32, hidden_size=16, intermediate_size=32,
                             num_hidden_layers=2, num_attention_heads=2,
                             num_key_value_heads=1, head_dim=8,
                             pad_token_id=0, bos_token_id=1, eos_token_id=2)
        baseline = Qwen3ForCausalLM(config).eval()
        removed = [[2, 4, 8, 16], [1, 5, 10, 20]]
        ids = torch.tensor([[1, 3, 4, 5]])
        batch = dict(input_ids=ids, attention_mask=torch.ones_like(ids))
        with tempfile.TemporaryDirectory() as directory:
            original_size = checkpoint_bytes(baseline, Path(directory) / "baseline")
            compact_path = Path(directory) / "compact"
            compact = physical_copy(baseline, removed)
            compact_size = checkpoint_bytes(compact, compact_path)
            model = Qwen3ForCausalLM.from_pretrained(compact_path, local_files_only=True).eval()
        self.assertEqual(model.config.intermediate_size, 28)
        self.assertLess(compact_size, original_size)
        self.assertEqual(model_parameters(baseline) - model_parameters(model), 2 * 4 * 16 * 3)
        import copy
        streamed = compact_fresh_copy(copy.deepcopy(baseline), removed)
        self.assertEqual(streamed.config.intermediate_size, 28)
        torch.testing.assert_close(streamed(**batch).logits, compact(**batch).logits)

        with patch("efficiency.EOS", [2]), patch("efficiency.VALIDATION_TOKENS", 3):
            with masked(baseline, removed):
                reference = validation_probe(baseline, batch)
            result = compare_validation(model, [batch], [reference])
            self.assertTrue(result["passed"], result)
            tokens, logits = reference
            bad_logits = compare_validation(model, [batch], [(tokens, logits + 1)])
            self.assertFalse(bad_logits["prompts"][0]["logits_within_tolerance"])
            bad_tokens = [(tokens[0] + 1) % config.vocab_size, *tokens[1:]]
            bad_greedy = compare_validation(model, [batch], [(bad_tokens, logits)])
            self.assertFalse(bad_greedy["prompts"][0]["greedy_identical"])

    def test_warmup_excluded_and_trials_matched(self):
        model = torch.nn.Linear(1, 1)

        def trial(model, batches, config, idle_bytes, index):
            self.assertEqual(config.min_new_tokens, config.max_new_tokens)
            latency = index or 99
            return dict(trial=index, latency_seconds=latency, generated_tokens=32,
                        tokens_per_second=32 / latency, peak_vram_above_idle_bytes=latency * 128)

        with patch("efficiency.benchmark_trial", side_effect=trial) as measure:
            baseline = benchmark(model, [], 0)
        self.assertEqual([call.args[-1] for call in measure.call_args_list], list(range(6)))
        self.assertEqual(baseline["summary"]["median_latency_seconds"], 3)
        self.assertEqual(baseline["summary"]["max_peak_vram_above_idle_bytes"], 5 * 128)
        hooked = {"trials": [dict(t, latency_seconds=t["latency_seconds"] * 1.5) for t in baseline["trials"]]}
        result = masking_overhead(baseline, hooked)
        self.assertEqual(result["median_latency_delta_seconds"], 1.5)
        self.assertEqual(result["median_latency_delta_pct"], 50)
        hooked["trials"][0]["generated_tokens"] = 1
        with self.assertRaises(ValueError):
            masking_overhead(baseline, hooked)


if __name__ == "__main__":
    unittest.main()
