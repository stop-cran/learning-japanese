"""Reproduce the three B198 label pairs with the retained selector ports."""
import argparse
import ast
import hashlib
import itertools
import json
import random
import re
import subprocess
import sys
import unittest
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
INITIAL = "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
parser = argparse.ArgumentParser()
parser.add_argument("phase")
parser.add_argument("--case", choices=["press", "dispute", "viewing"])
args = parser.parse_args()
assert re.fullmatch(r"[a-z0-9-]+", args.phase)
output = F / f"b198-review-pairs-{args.phase}.json"
assert not output.exists(), output


def load_functions(path, names, namespace):
    tree = ast.parse(path.read_text("utf-8"))
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
    assert {node.name for node in nodes} == set(names)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), "exec"), namespace)


audit = ROOT / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
word_ns = {"re": re, "FM": re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)}
load_functions(audit, {"front", "excluded", "score", "meaning"}, word_ns)
front = word_ns["front"]
kanji = {row["kanji"]: row for path in sorted((ROOT / "kanji").glob("*.md")) for row in [front(path)]}
words = {}
for path in sorted((ROOT / "words").glob("*.md")):
    row = front(path)
    words[row["word"]] = {
        "word": row["word"], "reading": row.get("reading", ""),
        "title": row["title"], "type": row.get("type") or None,
        "kanji": row.get("kanji", []), "tags": row.get("tags", []),
        "excl": row.get("quiz_exclusions", []), "cur": row.get("quiz_distractors", []),
    }
word_ns["W"] = words
kanji_ns = {"random": random}
kanji_source = F / "b190-kanji-meaning-effective.py"
load_functions(kanji_source, {"excluded", "options"}, kanji_ns)
word_source = F / "b173_meaning_regressions.py"
word_code = word_source.read_text("utf-8")
assert word_code.count("def sampled(pool, target, seed):") == 1
assert word_code.count("assert len(chosen) == 3") == 1
word_code = word_code.replace(
    "def sampled(pool, target, seed):", "def sampled(pool, target, seed, expected_count=3):"
).replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
sample_ns = {"random": random, "itertools": itertools, "namespace": word_ns}
nodes = [node for node in ast.parse(word_code).body
         if isinstance(node, ast.FunctionDef) and node.name in {"sampled", "summary"}]
assert len(nodes) == 2
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(word_source), "exec"), sample_ns)
CASES = {
    "press": ("kanji", "鎮", "詰", ["雨", "水"]),
    "dispute": ("words", "闘争", "紛糾", ["カメラ", "ホテル"]),
    "viewing": ("words", "閲覧", "視聴", ["カメラ", "ホテル"]),
}
records = {}
for name, (kind, a, b, neutral) in CASES.items():
    pool = kanji if kind == "kanji" else words
    small = {key: pool[key] for key in [a, b, *neutral]}
    guarded = (kanji_ns["excluded"](pool, a, b) if kind == "kanji"
               else word_ns["excluded"](pool[a], pool[b]))
    rows = []
    for target in [a, b, neutral[0]]:
        draws = []
        for seed in range(32):
            chosen = (kanji_ns["options"](small, target, seed) if kind == "kanji"
                      else sorted(sample_ns["sampled"](small, target, seed, 2 if guarded else 3)))
            draws.append(chosen)
        rows.append({
            "target": target, "draws": draws,
            "pairCoPresenceDraws": sum({a, b} <= {target, *draw} for draw in draws),
        })
    full = []
    for target in [a, b]:
        seen, hits = set(), []
        for seed in range(100):
            chosen = (kanji_ns["options"](pool, target, seed) if kind == "kanji"
                      else sample_ns["sampled"](pool, target, seed))
            seen.update(chosen)
            if {a, b} <= {target, *chosen}:
                hits.append(seed)
        full.append({
            "target": target, "samples": 100, "pairCoPresenceSeeds": hits,
            "labels": [{"id": key, "title": pool[key]["title"]} for key in sorted(seen)],
        })
    records[name] = {
        "kind": kind, "pair": [a, b], "guarded": guarded,
        "fixtureHeaders": small, "partial": rows, "full": full,
    }
    if kind == "words":
        records[name]["targetPrintedTier"] = [
            {"id": key, "title": pool[key]["title"]}
            for key in sorted(sample_ns["summary"](pool, a))
        ]
        word_ns["W"] = words


class LabelPairRegression(unittest.TestCase):
    def assert_pair_safe(self, name):
        record = records[name]
        for row in record["partial"]:
            with self.subTest(case=name, target=row["target"]):
                self.assertEqual(row["pairCoPresenceDraws"], 0, record["pair"])
                self.assertTrue(all(len(draw) == 2 for draw in row["draws"]),
                                "The excluded pair must not be reinserted to fill four choices")
        for row in record["full"]:
            with self.subTest(case=name, full_target=row["target"]):
                self.assertEqual(row["pairCoPresenceSeeds"], [], record["pair"])

    def test_press(self):
        self.assert_pair_safe("press")

    def test_dispute(self):
        self.assert_pair_safe("dispute")

    def test_viewing(self):
        self.assert_pair_safe("viewing")


suite = (unittest.TestSuite([LabelPairRegression("test_" + args.case)])
         if args.case else unittest.defaultTestLoader.loadTestsFromTestCase(LabelPairRegression))
result = unittest.TextTestRunner(verbosity=2).run(suite)
sources = [audit, kanji_source, word_source, F / "b192-native-QuizBuilder.kt", F / "b192-native-Words.kt"]
record = {
    "initialSnapshot": INITIAL,
    "gitHead": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "phase": args.phase, "selectedCase": args.case,
    "contentVersion": json.loads((ROOT / "manifest.json").read_bytes())["contentVersion"],
    "poolCounts": {"kanji": len(kanji), "words": len(words)},
    "headerSha256": {
        "kanji": hashlib.sha256(json.dumps(kanji, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
        "words": hashlib.sha256(json.dumps(words, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    },
    "sources": [{"name": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()} for path in sources],
    "cases": records, "successful": result.wasSuccessful(),
    "testsRun": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
    "limits": "Retained Python ports of native selectors at Android 3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5, not Android execution. Four-card fixtures exercise forward, reverse and third-target co-presence; 100 full-pool draws per endpoint are samples. Co-presence is not a count of semantically wrong answers. The word sampling wrapper only adds an expected-count parameter to the retained helper. Viewing is an additional author-proposed conservative broad-label guard, not a claim that 閲覧 and 視聴 are freely interchangeable. An uncommitted phase is bound by the exact header hashes, not by gitHead or a potentially stale manifest version alone.",
}
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({
    "phase": args.phase, "successful": result.wasSuccessful(),
    "pairs": {name: {"guarded": row["guarded"],
                     "partialPairCounts": [item["pairCoPresenceDraws"] for item in row["partial"]],
                     "fullPairCounts": [len(item["pairCoPresenceSeeds"]) for item in row["full"]]}
              for name, row in records.items()},
}, ensure_ascii=False))
sys.exit(0 if result.wasSuccessful() else 1)
