"""Exercise C2's raw-declaration counterexamples without changing the candidate."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path.cwd() / "tools"))
from audit_n1_batch import reused_changes


class RawAlternativeAuditRegression(unittest.TestCase):
    OLD = "---\nword: A\nreading: a\n---\nA is a noun.\n"

    def test_additive_decision_rejects_runtime_incompatible_list(self):
        for raw, after in (("[C,]", ["C"]), ("['C,D']", ["C,D"]),
                           ('["\\u0043"]', ["C"])):
            with self.subTest(raw=raw):
                row = {
                    "before": "reading: a\n",
                    "after": f"reading: a\ntyping_alternatives: {raw}\n",
                    "typingAlternativesChange": {
                        "before": None, "after": after,
                        "reason": "A separately reviewed Type alternative.",
                    },
                }
                new = self.OLD.replace(row["before"], row["after"])
                with self.assertRaises(ValueError):
                    reused_changes(self.OLD, new, [row])

    def test_same_yaml_value_cannot_hide_bad_or_shadowed_declaration(self):
        plain = "typing_alternatives: [C]\n"
        old = self.OLD.replace("reading: a\n", "reading: a\n" + plain)
        for raw in ("typing_alternatives: [C,]\n", plain * 2,
                    plain + '"typing_alternative\\u0073": [C]\n'):
            with self.subTest(raw=raw):
                row = {"before": plain, "after": raw}
                with self.assertRaises(ValueError):
                    reused_changes(old, old.replace(plain, raw), [row])

    def test_additive_decision_cannot_hide_an_escaped_duplicate_key(self):
        row = {
            "before": "reading: a\n",
            "after": 'reading: a\ntyping_alternatives: [C]\n'
                     '"typing_alternative\\u0073": [C]\n',
            "typingAlternativesChange": {
                "before": None, "after": ["C"],
                "reason": "A separately reviewed Type alternative.",
            },
        }
        with self.assertRaises(ValueError):
            reused_changes(self.OLD, self.OLD.replace(row["before"], row["after"]), [row])

    def test_additive_decision_checks_the_old_raw_list(self):
        old = self.OLD.replace("reading: a\n", "reading: a\ntyping_alternatives: [C,]\n")
        row = {
            "before": "typing_alternatives: [C,]\n",
            "after": "typing_alternatives: [C, D]\n",
            "typingAlternativesChange": {
                "before": ["C"], "after": ["C", "D"],
                "reason": "Retain the original alternative and append another.",
            },
        }
        with self.assertRaises(ValueError):
            reused_changes(old, old.replace(row["before"], row["after"]), [row])


if __name__ == "__main__":
    unittest.main(verbosity=2)
