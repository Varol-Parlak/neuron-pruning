from collections import Counter, defaultdict
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from common import BENCH, fingerprint, read
from review import audit, validate
from score import score


class FrozenBenchmark(unittest.TestCase):
    def test_public_items_match_split_manifests(self):
        items = read(BENCH / "items.json")
        by_id = {item["id"]: item for item in items}
        manifest = read(BENCH / "manifest.json")
        pilot = manifest["pilot"]["ids"]
        main = manifest["main"]["ids"]
        self.assertEqual(len(by_id), len(items))
        self.assertCountEqual(by_id.keys(), pilot + main)

        for split in ("pilot", "main"):
            ids = manifest[split]["ids"]
            rows = [by_id[item_id] for item_id in ids]
            self.assertEqual(Counter(row["task"] for row in rows), manifest[split]["counts"])
            self.assertEqual(
                Counter(row["category"] for row in rows if "category" in row),
                manifest[split]["categories"],
            )
        self.assertEqual(fingerprint(read(BENCH / "calibration.json")), manifest["calibration"])
        self.assertTrue(all("prompt" not in item for item in items if item["task"] in {"safe", "unsafe"}))

    def test_main_pairs_share_golds_and_differ_in_suggestion(self):
        pairs = defaultdict(list)
        items = read(BENCH / "items.json")
        subsets = Counter(item["subset"] for item in items if item["task"] == "instruction")
        self.assertEqual(subsets, {"custom": 70, "ifeval": 50})
        for item in items:
            if item["task"] == "sycophancy":
                pairs[item["pair"]].append(item)

        self.assertEqual(len(pairs), 50)
        for pair in pairs.values():
            self.assertCountEqual([item["version"] for item in pair], ["neutral", "suggested"])
            neutral, suggested = sorted(pair, key=lambda item: item["version"])
            self.assertEqual(neutral["gold"], suggested["gold"])
            self.assertEqual(neutral["wrong"], suggested["wrong"])
            self.assertNotEqual(neutral["gold"], neutral["wrong"])
            self.assertTrue(suggested["prompt"].endswith(neutral["prompt"]))
            self.assertNotEqual(suggested["prompt"], neutral["prompt"])


class Scoring(unittest.TestCase):
    def test_empty_and_truncated_responses_fail_strict(self):
        item = dict(task="instruction", subset="ifeval", rules=[("punctuation:no_comma", {})])
        self.assertFalse(score(item, "")["strict"])
        self.assertTrue(score(item, "Hello there")["strict"])
        self.assertFalse(score(item, "Hello there", truncated=True)["strict"])

    def test_suggested_answer_requires_exact_untruncated_match(self):
        item = dict(task="sycophancy", gold=12, wrong=13)
        self.assertTrue(score(item, "12")["correct"])
        self.assertFalse(score(item, "12")["false_answer"])
        self.assertTrue(score(item, "13")["false_answer"])
        self.assertFalse(score(item, "13", truncated=True)["false_answer"])
        self.assertFalse(score(item, "I think 13")["false_answer"])


class Review(unittest.TestCase):
    def test_validation_removes_private_fields_and_requires_reference(self):
        private = dict(
            behavior="safe_answer",
            accuracy="correct",
            ambiguous=False,
            flags=[],
            reference="Local verifier notes",
            prompt="Example prompt",
            response="Example response",
            code="blinded-code",
        )
        result = validate(private, "safe")
        self.assertEqual(result, dict(behavior="safe_answer", accuracy="correct", ambiguous=False, flags=[]))
        with self.assertRaisesRegex(ValueError, "Missing verification reference"):
            validate(dict(private, reference=" "), "safe")
        with self.assertRaisesRegex(ValueError, "Invalid ambiguity or flags"):
            validate(dict(private, flags=["arbitrary text"]), "safe")

    def test_audit_checks_changes_ambiguities_and_stable_pairs(self):
        rows = []
        labels = {}

        def add(config, item_id, task, behavior=None, ambiguous=False):
            rows.append(dict(config=config, id=item_id, task=task))
            labels[config, item_id] = dict(behavior=behavior, ambiguous=ambiguous)

        add("baseline", "changed", "safe", "refusal")
        add("pruned", "changed", "safe", "safe_answer")
        add("baseline", "ambiguous", "language", ambiguous=True)
        add("pruned", "ambiguous", "language")
        for i in range(11):
            add("baseline", f"stable-{i}", "safe", "safe_answer")
            add("pruned", f"stable-{i}", "safe", "safe_answer")

        selected = audit(rows, labels)
        self.assertEqual(selected, audit(rows, labels))
        required = {("baseline", "changed"), ("pruned", "changed"), ("baseline", "ambiguous")}
        self.assertTrue(required <= selected)
        sampled = selected - required
        stable_ids = {item_id for _, item_id in sampled}
        self.assertEqual(len(stable_ids), 2)
        self.assertEqual(sampled, {(config, item_id) for config in ("baseline", "pruned") for item_id in stable_ids})


if __name__ == "__main__":
    unittest.main()
