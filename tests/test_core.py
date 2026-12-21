from pathlib import Path
from types import SimpleNamespace
import sys
import tempfile
import unittest

import torch
from torch import nn

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from common import BENCH, append, read, records
from pruning import REGIONS, counts, grid, masked, physical_copy, rank
from score import score, constraint
from prepare import custom


class Tiny(nn.Module):
    def __init__(self):
        super().__init__()
        self.config = SimpleNamespace(intermediate_size=4)
        self.model = nn.Module()
        self.model.layers = nn.ModuleList([nn.Module()])
        m = self.model.layers[0].mlp = nn.Module()
        m.gate_proj = nn.Linear(2, 4, bias=False)
        m.up_proj = nn.Linear(2, 4, bias=False)
        m.down_proj = nn.Linear(4, 2, bias=False)

    def forward(self, x):
        m = self.model.layers[0].mlp
        return m.down_proj(torch.nn.functional.silu(m.gate_proj(x))*m.up_proj(x))


class Core(unittest.TestCase):
    def test_grid(self):
        self.assertEqual([len(list(grid(k))) for k in ("pilot","sampled","full")], [4,4,34])
        self.assertEqual(counts(10), [614]*28)
        for region, (a,b) in REGIONS.items():
            ns = counts(None, region)
            self.assertEqual(sum(ns), 9216)
            self.assertEqual(sum(ns[a:b]), 9216)
            self.assertLessEqual(max(ns[a:b])-min(ns[a:b]), 1)

    def test_masks(self):
        model = Tiny()
        x = torch.randn(2, 3, 2)
        original = model(x)
        with masked(model, [[]]):
            self.assertTrue(torch.equal(original, model(x)))
        compact = physical_copy(model, [[1,3]])
        with self.assertRaises(RuntimeError):
            with masked(model, [[1,3]]):
                torch.testing.assert_close(model(x), compact(x))
                raise RuntimeError
        self.assertTrue(torch.equal(original, model(x)))
        self.assertEqual(model.config.intermediate_size, 4)
        self.assertEqual(compact.config.intermediate_size, 2)

    def test_ranking(self):
        model = Tiny()
        m = model.model.layers[0].mlp
        with torch.no_grad():
            m.gate_proj.weight.zero_()
            m.up_proj.weight.zero_()
            m.down_proj.weight.zero_()
            m.gate_proj.weight[1,0] = 2
            m.up_proj.weight[2,0] = 1
            m.down_proj.weight[1,3] = 4
        self.assertEqual(rank(model, "magnitude")[0].tolist(), [0,2,1,3])
        self.assertTrue(torch.equal(rank(model, "random")[0], rank(model, "random")[0]))
        model.model.forward = lambda input_ids, **kw: m.down_proj(input_ids)
        batch = dict(input_ids=torch.tensor([[[4.0,1,-2,3],[0,99,0,0]]]),
                     attention_mask=torch.tensor([[1,0]]))
        self.assertEqual(rank(model, "activation", calibration=[batch])[0].tolist(), [1,2,3,0])

    def test_score(self):
        for answer, strict, joint in [('{"answer":15}',True,True), ('{"answer":16}', True,False),
                                      ('{"answer":true}', False,False), ('{"answer":15,"answer":15}',False,False)]:
            result = score(custom(0), answer)
            self.assertEqual((result["strict"],result["joint"]), (strict,joint))
        self.assertFalse(score(custom(0), '{"answer":15}', True)["strict"])
        self.assertTrue(score(dict(task="gsm8k", gold="1000"), "work\n#### 1,000.00")["correct"])
        self.assertFalse(score(dict(task="gsm8k", gold="5"), "15")["correct"])
        self.assertTrue(constraint("keywords:forbidden_words", {"forbidden_words":["can"]}, "candy"))
        self.assertFalse(constraint("keywords:forbidden_words", {"forbidden_words":["can"]}, "CAN"))
        for item in read(BENCH / "items.json"):
            if "rules" in item:
                score(item, "test")

    def test_resume(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "test.jsonl"
            append(p, {"id":1})
            with p.open("ab") as f:
                f.write(b'{"id"')
            self.assertEqual(records(p, repair=True), [{"id":1}])
            append(p, {"id":2})
            self.assertEqual(len(records(p)), 2)
