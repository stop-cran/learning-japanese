"""Guard against dropping a label or conflating sampled and modeled evidence."""
import copy
import unittest

from b191_semantic_dossier import bind_title, group_vectors


class GroupVectorsTest(unittest.TestCase):
    def test_records_legacy_outer_quotes_without_accepting_other_label_changes(self):
        self.assertTrue(bind_title('"no"', "no", '"no"'))
        self.assertFalse(bind_title("reward; prize", "reward; prize", "reward; prize"))
        with self.assertRaises(ValueError):
            bind_title("award", "reward; prize", "reward; prize")

    def test_retains_every_label_and_its_distinct_admission_fields(self):
        first = {
            "target": "託す",
            "currentModeledTier": [{"word": "任せる", "title": "entrust"}],
            "newAtPrintedCutoff": [],
            "newSampledLabels": [{"word": "送る", "title": "send; escort"}],
            "sampledOutsidePrintedTier": [{"word": "送る", "title": "send; escort"}],
        }
        second = {
            "target": "委託",
            "currentModeledTier": [
                {"word": "任せる", "title": "entrust"},
                {"word": "預ける", "title": "leave in another's care"},
            ],
            "newAtPrintedCutoff": [],
            "newSampledLabels": [],
            "sampledOutsidePrintedTier": [],
        }
        groups = group_vectors([first, second, copy.deepcopy(first)])
        actual = {
            label["word"]: (label["title"], group["admissions"])
            for group in groups
            for label in group["labels"]
        }
        self.assertEqual(actual, {
            "任せる": ("entrust", {"currentModeledTier": ["委託", "託す"]}),
            "預ける": ("leave in another's care", {"currentModeledTier": ["委託"]}),
            "送る": ("send; escort", {
                "newSampledLabels": ["託す"],
                "sampledOutsidePrintedTier": ["託す"],
            }),
        })
        self.assertEqual(sum(len(g["labels"]) for g in groups), 3)

    def test_rejects_conflicting_repeated_target_evidence(self):
        row = {
            "target": "託す", "currentModeledTier": [],
            "newAtPrintedCutoff": [], "newSampledLabels": [],
            "sampledOutsidePrintedTier": [],
        }
        other = copy.deepcopy(row)
        other["newSampledLabels"] = [{"word": "送る", "title": "send; escort"}]
        with self.assertRaises(ValueError):
            group_vectors([row, other])


if __name__ == "__main__":
    unittest.main()
