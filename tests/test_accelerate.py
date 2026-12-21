from pathlib import Path
import sys
from types import SimpleNamespace
import unittest

import torch
from torch.nn.functional import scaled_dot_product_attention
from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "scripts"))
from accelerate import grouped_attention, grouped_steps


class TestGrouped(unittest.TestCase):
    def test_paired_heads_with_padding(self):
        torch.manual_seed(42)
        q = torch.randn(3, 16, 1, 128)
        k = torch.randn(3, 8, 32, 128)
        v = torch.randn_like(k)
        slots = torch.arange(32)
        mask = ((slots < 25) & (slots >= torch.tensor([[0],[7],[23]])))[:,None,None,:]
        old = scaled_dot_product_attention(q, k.repeat_interleave(2,1), v.repeat_interleave(2,1),
                                            attn_mask=mask, scale=128**-0.5)
        new, _ = grouped_attention(None, q, k, v, mask, scaling=128**-0.5)
        torch.testing.assert_close(new, old.transpose(1,2))
        with self.assertRaises(ValueError):
            grouped_attention(None, q.expand(-1,-1,2,-1), k, v, mask)

    def test_only_during_capture(self):
        model = SimpleNamespace(config=SimpleNamespace(_attn_implementation="sdpa"))
        with self.assertRaisesRegex(RuntimeError, "interrupted"):
            with grouped_steps(model):
                self.assertIs(ALL_ATTENTION_FUNCTIONS[model.config._attn_implementation], grouped_attention)
                raise RuntimeError("interrupted")
        self.assertEqual(model.config._attn_implementation, "sdpa")
        self.assertNotIn("qwen3_grouped_decode", ALL_ATTENTION_FUNCTIONS)
