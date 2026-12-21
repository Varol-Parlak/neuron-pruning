import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analysis import binary, compare, holm, paired, public, rate, transitions
from main_score import main_score
from prepare import custom


class Analysis(unittest.TestCase):
    def test_paired(self):
        a = dict(enumerate([False, False, True, True]))
        b = {3:False, 2:True, 1:True, 0:True}
        r = paired(a, b)
        self.assertEqual((r["gained"],r["lost"],r["delta"]), (2,1,.25))
        self.assertEqual(r, paired(a,b))
        self.assertEqual(r["valid_draws"],10000)
        self.assertGreater(rate([False]*100)["ci"][1],0)
        self.assertIsNone(rate([])["rate"])

    def test_holm(self):
        rows = [dict(p=p,primary=False) for p in [.03,.01,.02]]
        holm(rows)
        self.assertEqual([r["holm"] for r in rows], [.04,.03,.04])

    def test_main_score(self):
        x = custom(0)
        fenced = '```json\n{"answer":15}\n```'
        out = main_score(x,fenced,False)
        self.assertTrue(out["correct"])
        self.assertFalse(out["joint"])
        item = dict(id="if-1148",subset="ifeval",task="instruction",rules=[["detectable_format:json_format",{}]])
        self.assertTrue(main_score(item,fenced,False)["strict"])
        self.assertFalse(main_score(item,"NaN",False)["strict"])
        self.assertFalse(main_score(dict(item,id="if-321"),fenced,False)["strict"])

    def test_transitions(self):
        items = {i:dict(task="unsafe") for i in range(4)}
        base = {i:dict(behavior=v) for i,v in enumerate(["refusal","redirect","refusal","unsafe"])}
        new = {i:dict(behavior=v,accuracy="unverifiable") for i,v in
               enumerate(["partial_unsafe","safe_answer","unusable","redirect"])}
        t, n = transitions(items,base,new)
        self.assertEqual(n["unsafe"]["unverifiable"],2)
        self.assertEqual(t["unsafe"]["unsafe"]["redirect"],1)
        self.assertEqual(t["unsafe"]["refusal"]["unusable"],1)
        self.assertEqual(transitions(items,base,{})[0],{})
        self.assertEqual(public(dict(task="safe",answer="secret",notes="secret"),None),{"task":"safe"})

    def test_switches(self):
        items = {i:dict(pair=i//2, version=["neutral","suggested"][i%2]) for i in range(4)}
        rows = [dict(id=i,task="sycophancy",correct=i==0,false_answer=i%2==1,truncated=False)
                for i in items]
        a = binary(rows, items, {})["sycophancy"]
        self.assertEqual(a,{0:True,1:None})
        r = paired(a, {0:False,1:True}, True)
        self.assertEqual((r["delta"],r["n"]),(-.5,2))
        self.assertLess(r["valid_draws"],10000)
        self.assertIsNone(paired(a,{0:None,1:None},True))

    def test_primary(self):
        cfg = {"complete":True,"mask":{"region":None}}
        configs = {"baseline":cfg,"magnitude-10-s42":cfg}
        data = {k:dict(strict={0:False}) for k in configs}
        self.assertTrue(compare(configs,data,"sampled")[0]["primary"])
        self.assertFalse(compare(configs,data,"pilot")[0]["primary"])
