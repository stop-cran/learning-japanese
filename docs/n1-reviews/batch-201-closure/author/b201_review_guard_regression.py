"""Catch defensible review-delta labels offered together in bounded quiz pools."""
import itertools
import json
import random
import sys
import unittest
from pathlib import Path

import n1lib

ROOT, F = Path.cwd(), Path(__file__).parent
cases = json.loads((F / "b201-review-guard-cases.json").read_bytes())
word_pairs, kanji_pairs = cases["newWordPairs"], cases["newKanjiPairs"]
source = ROOT / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(ROOT), *sorted({a for a, _ in word_pairs})]
exec(compile(code, str(source), "exec"), namespace)
words = namespace["W"]
template = (F / "b173_meaning_regressions.py").read_text("utf-8")
functions = template[template.index("def summary("):template.index("\n\nrows = []")]
assert functions.count("    assert len(chosen) == 3\n") == 1
functions = functions.replace("    assert len(chosen) == 3\n", "")
exec(compile(functions, "Retained word selector; safe count asserted by caller", "exec"))
kanji = {char: meta for char, (meta, _) in n1lib.load_cards()[0].items()}
template = (F / "b190-kanji-meaning-effective.py").read_text("utf-8")
functions = template[template.index("def excluded("):template.index("\n\npartial = []")]
kanji_namespace = {"random": random}
exec(compile(functions, "Retained kanji selector", "exec"), kanji_namespace)
kanji_options = kanji_namespace["options"]


class ReviewGuardRegression(unittest.TestCase):
    def test_word_pair_not_offered_in_either_role_or_among_wrong_choices(self):
        for a, b in word_pairs:
            pool = {word: words[word] for word in (a, b, "カメラ", "ホテル")}
            for target in (a, b, "カメラ"):
                with self.subTest(pair=(a, b), target=target):
                    for seed in range(8):
                        options = sampled(pool, target, seed) | {target}
                        self.assertFalse({a, b} <= options, (seed, sorted(options)))
                        self.assertEqual(len(options), 3, "no unsafe fourth-choice backfill")

    def test_kanji_pair_not_offered_in_either_role_or_among_wrong_choices(self):
        for a, b in kanji_pairs:
            pool = {char: kanji[char] for char in (a, b, "騰", "麻")}
            for target in (a, b, "麻"):
                with self.subTest(pair=(a, b), target=target):
                    for seed in range(8):
                        options = set(kanji_options(pool, target, seed)) | {target}
                        self.assertFalse({a, b} <= options, (seed, sorted(options)))
                        self.assertEqual(len(options), 3, "no unsafe fourth-choice backfill")

    def test_corrected_kanji_keep_three_safe_wrong_options_in_full_corpus(self):
        for target in ("魂", "麗"):
            for seed in range(8):
                with self.subTest(target=target, seed=seed):
                    options = set(kanji_options(kanji, target, seed)) | {target}
                    self.assertEqual(len(options), 4)
                    for pair in kanji_pairs:
                        self.assertFalse(set(pair) <= options, sorted(options))

    def test_unrelated_nonpairs_are_not_closed_transitively(self):
        for a, b in (("沸騰", "加熱"), ("沸騰", "ぐつぐつ"),
                     ("沸騰", "ことこと"), ("魂", "気分")):
            pool = {word: words[word] for word in (a, b, "カメラ", "ホテル")}
            with self.subTest(pair=(a, b)):
                for seed in range(8):
                    options = sampled(pool, a, seed) | {a}
                    self.assertTrue({a, b} <= options)
                    self.assertEqual(len(options), 4)


if __name__ == "__main__":
    unittest.main(argv=[__file__], verbosity=2)
