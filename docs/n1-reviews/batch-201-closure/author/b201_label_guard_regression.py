"""Check new semantic guards in both answer roles and as paired distractors."""
import itertools
import json
import random
import sys
import unittest
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
rulings = json.loads((F / "b201-author-label-rulings.json").read_bytes())
pairs = [row["pair"] for row in rulings["additionalDirectPairs"]]
source = ROOT / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(ROOT), *sorted({a for a, _ in pairs})]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
template = (F / "b173_meaning_regressions.py").read_text("utf-8")
functions = template[template.index("def summary("):template.index("\n\nrows = []")]
assert functions.count("    assert len(chosen) == 3\n") == 1
functions = functions.replace("    assert len(chosen) == 3\n", "")
exec(compile(functions, "Retained word selector with count asserted by caller", "exec"))


class LabelGuardRegression(unittest.TestCase):
    def test_defensible_pair_cannot_cooccur(self):
        for a, b in pairs:
            pool = {word: current[word] for word in (a, b, "カメラ", "ホテル")}
            for target in (a, b, "カメラ"):
                with self.subTest(pair=(a, b), target=target):
                    for seed in range(8):
                        options = sampled(pool, target, seed) | {target}
                        self.assertFalse({a, b} <= options, (seed, sorted(options)))
                        self.assertEqual(len(options), 3, "retain safe options without unsafe backfill")

    def test_related_but_distinct_words_remain_drawable(self):
        for row in rulings["nonPairs"]:
            a, b = row["pair"]
            pool = {word: current[word] for word in (a, b, "カメラ", "ホテル")}
            with self.subTest(pair=(a, b)):
                for seed in range(8):
                    options = sampled(pool, a, seed) | {a}
                    self.assertTrue({a, b} <= options)
                    self.assertEqual(len(options), 4)


if __name__ == "__main__":
    unittest.main(argv=[__file__], verbosity=2)
