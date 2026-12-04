"""Catch missing B196 direct guards through the retained selector, not YAML assertions."""
import random
import sys
import unittest
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
source = root / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
arguments = sys.argv
sys.argv = [str(source), str(root), "輪郭", "要領", "還元", "返却"]
exec(compile(code, str(source), "exec"), namespace)
sys.argv = arguments
current = namespace["W"]
template = (files / "b173_meaning_regressions.py").read_text("utf-8")
sample_code = template[template.index("def sampled("):template.index("\n\nrows = []")]
exec(compile(sample_code, "Retained meaning selection function", "exec"))


class B196MeaningPairTests(unittest.TestCase):
    def assert_pair_kept_apart(self, a, b):
        fillers = {"ホテル", "カメラ", "スポーツ"}
        pool = {word: current[word] for word in sorted({a, b} | fillers)}
        for target, forbidden in ((a, b), (b, a)):
            with self.subTest(target=target, forbidden=forbidden):
                choices = sampled(pool, target, 0)
                self.assertNotIn(forbidden, choices, "An overlapping meaning remains a wrong answer")
                self.assertEqual(fillers, choices, "Unrelated alternatives should remain available")

    def test_outline_and_gist_do_not_compete(self):
        self.assert_pair_kept_apart("輪郭", "要領")

    def test_giving_back_and_borrowed_return_do_not_compete(self):
        self.assert_pair_kept_apart("還元", "返却")


if __name__ == "__main__":
    unittest.main(verbosity=2)
