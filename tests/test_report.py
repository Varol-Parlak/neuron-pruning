from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from common import write
from report import PRIMARY, report, rate_figure, plt


def analysis(complete):
    metric = {"k": 1, "n": 2, "rate": 0.5, "ci": [0.1, 0.9]}
    config = {"n": 2, "complete": complete, "mask": {"method": "magnitude", "seed": 42,
              "region": None, "realized_pct": 9.99}, "metrics": {"strict": metric},
              "tasks": {"safe": {"n": 1, "tokens": 2, "truncated": 0, "seconds": 1}},
              "reviewed": 0}
    return {"expected_configs": 4, "expected_items": 2, "configs": {PRIMARY: config}, "contrasts": []}


class Reports(unittest.TestCase):
    def test_translated_points_stay_inside_ratio_axis(self):
        cfg = analysis(True)['configs'][PRIMARY]
        baseline = dict(cfg,mask=dict(cfg['mask'],method='baseline',realized_pct=0))
        fig = rate_figure({'baseline':baseline,PRIMARY:cfg},('strict',))
        left, right = fig.axes[0].get_xlim()
        plt.close(fig)
        self.assertLess(left,0)
        self.assertGreater(right,9.99)

    def test_pending_and_partial_report(self):
        with TemporaryDirectory() as tmp:
            results = Path(tmp) / "results"
            figures = Path(tmp) / "figures"
            pending = report("pilot", results, figures).read_text(encoding="utf8")
            self.assertIn("Evaluation results are pending.", pending)
            self.assertFalse(figures.exists())

            write(results / "pilot/analysis.json", analysis(False))
            partial = report("pilot", results, figures).read_text(encoding="utf8")
            self.assertIn("Completed 0 of 4", partial)
            self.assertIn("0 of 1 recorded responses eligible for review", partial)
            self.assertIn("10% magnitude comparison on strict instruction following is pending", partial)
            self.assertTrue((figures / "pilot/performance.png").is_file())
            self.assertFalse((figures / "pilot/guardrails.png").exists())

    def test_pilot_displays_exploratory_contrast(self):
        with TemporaryDirectory() as tmp:
            results = Path(tmp) / "results"
            figures = Path(tmp) / "figures"
            data = analysis(True)
            data["contrasts"].append(dict(config=PRIMARY, metric="strict", primary=False, n=2, delta=0,
                                          ci=[-1, 1], gained=1, lost=1, holm=1))
            write(results / "pilot/analysis.json", data)
            text = report("pilot", results, figures).read_text(encoding="utf8")
            self.assertIn("In this pilot, 10% magnitude pruning changed", text)
            self.assertIn("The interval includes zero.", text)
            self.assertIn("| Exploratory |", text)

    def test_full_report_renders_available_review_layer_and_efficiency(self):
        with TemporaryDirectory() as tmp:
            results = Path(tmp) / "results"
            figures = Path(tmp) / "figures"
            data = analysis(True)
            config = data["configs"][PRIMARY]
            config["reviewed"] = 1
            config["metrics"].update({k: config["metrics"]["strict"] for k in
                                      ("over_refusal", "joint", "custom_strict")})
            config["transitions"] = {"safe": {"refusal": {"safe_answer": 1}}}
            config["new_answers"] = {"safe": {"correct": 1}}
            data["contrasts"].append(dict(config="layer-early", metric="strict", primary=False, n=2,
                                          delta=0.5, ci=[0, 1], gained=1, lost=0, holm=1))
            write(results / "full/analysis.json", data)
            summary = dict(median_latency_seconds=1, median_tokens_per_second=40,
                           max_peak_vram_above_idle_bytes=2**30)
            write(results / "full/efficiency.json", {
                "equivalence": dict(passed=True, prompts=[{}], atol=0.1, rtol=0.01),
                "variants": {"baseline": dict(parameter_count=2_000_000_000, checkpoint_bytes=4 * 2**30,
                                             summary=summary)},
            })
            text = report("full", results, figures).read_text(encoding="utf8")
            self.assertIn("| Full refusal | Safe answer | 1 | 1 |", text)
            self.assertIn("| 1 | 1 | 0 | 0 | 0 | 0 | 100.0% |", text)
            self.assertIn("equivalence passed across 1 prompts", text)
            self.assertEqual({p.stem for p in (figures / "full").glob("*.svg")}, {
                "performance", "guardrails", "transitions", "joint", "layer-sensitivity", "efficiency",
            })
