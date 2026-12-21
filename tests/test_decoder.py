from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import torch
from transformers import Qwen3Config, Qwen3ForCausalLM

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import decoder
from pruning import masked


class EagerDecoder(decoder.Decoder):
    def capture(self):
        self.graph = SimpleNamespace(replay=self.replay)

    def replay(self):
        self.next_token = self.step()


class StaticDecode(unittest.TestCase):
    @patch.object(decoder, "CAPACITY", 20)
    @patch.object(decoder, "BATCH", 3)
    def test_left_padding_repeat_and_mask(self):
        torch.manual_seed(42)
        cfg = Qwen3Config(vocab_size=50, hidden_size=16, intermediate_size=32, num_attention_heads=2,
                          num_hidden_layers=2, num_key_value_heads=1, head_dim=8, eos_token_id=None,
                          pad_token_id=0, attn_implementation="sdpa")
        model = Qwen3ForCausalLM(cfg).eval()
        inputs = SimpleNamespace(input_ids=torch.tensor([[0, 0, 1, 2], [5, 6, 7, 8]]),
                                 attention_mask=torch.tensor([[0, 0, 1, 1], [1, 1, 1, 1]]))
        for mask in [[[], []], [[1, 3], [2, 6]]]:
            with masked(model, mask):
                d = EagerDecoder(model)
                expected = model.generate(**vars(inputs), max_new_tokens=6, do_sample=False)[:, 4:]
                self.assertTrue(torch.equal(expected, d.decode(inputs, 6)))
                d.decode(SimpleNamespace(input_ids=torch.tensor([[5, 3]]),
                                         attention_mask=torch.tensor([[1, 1]])), 3)
                self.assertTrue(torch.equal(expected, d.decode(inputs, 6)))
