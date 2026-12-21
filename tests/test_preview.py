from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from common import read, write
import preview
from preview_plot import plot


class TestPreview(unittest.TestCase):
    def test_selection_matches_original_batches_and_preserves_pairs(self):
        ids, items, manifest = preview.selection()
        self.assertEqual(len(set(ids)), 249)
        self.assertEqual(len(manifest["grid"]),34)
        for batch in manifest["batch_ids"]:
            observed = [q in items for q in batch]
            self.assertIn(sum(observed), [0,len(batch)])
        pairs = [v for v in items.values() if v["task"]=="sycophancy"]
        for pair in range(50):
            self.assertCountEqual([v["version"] for v in pairs if v["pair"]==pair], ["neutral","suggested"])
        self.assertTrue(all(v["task"] not in ("safe","unsafe") for v in items.values()))

    def test_rejects_reordered_batch(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            priority = read(preview.OUT/"priority.json")
            priority["batch_ids"][0].reverse()
            write(out/"priority.json", priority)
            write(out/"manifest.json", read(preview.OUT/"manifest.json"))
            with patch.object(preview,"OUT",out), self.assertRaisesRegex(ValueError,"Changed batch"):
                preview.selection()

    def test_plot_covers_all_configurations(self):
        source = read(preview.OUT/"manifest.json")
        names = ["layer-"+r if r else (f"{m}-{p}-s{s}" if p else "baseline") for m,p,s,r in source["grid"]]
        configs = {name:dict(metrics={"strict":{"n":48, "k":i}}) for i,name in enumerate(names)}
        with TemporaryDirectory() as tmp:
            plot(configs,Path(tmp))
            self.assertGreater((Path(tmp)/"preview.png").stat().st_size,1000)
            self.assertGreater((Path(tmp)/"preview.svg").stat().st_size,1000)
