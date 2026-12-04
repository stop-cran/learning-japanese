"""Replay the five reviewed kanji edges and the reviewed word edge."""
import argparse
import ast
import hashlib
import io
import json
import random
import subprocess
import tarfile
from pathlib import Path

import yaml

parser = argparse.ArgumentParser()
parser.add_argument("phase", choices=[
    "before", "draft", "corrected", "before-extra", "draft-extra", "corrected-extra",
])
parser.add_argument("--commit", default="76d44067bd16201e0c3f82b95dd9c040790925aa")
parser.add_argument("--drafts", type=Path)
args = parser.parse_args()
root, files = Path.cwd(), Path(__file__).parent
source = files / "b190-kanji-meaning-effective.py"
nodes = [node for node in ast.parse(source.read_text("utf-8")).body
         if isinstance(node, ast.FunctionDef) and node.name in ("excluded", "options")]
kanji_port = {"random": random}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), "exec"), kanji_port)
audit = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
nodes = [node for node in ast.parse(audit.read_text("utf-8")).body
         if isinstance(node, ast.FunctionDef) and node.name in ("excluded", "score")]
word_helpers = {}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(audit), "exec"), word_helpers)
word_source = files / "b173_meaning_regressions.py"
code = word_source.read_text("utf-8")
code = code.replace("def sampled(pool, target, seed):", "def sampled(pool, target, seed, expected_count=3):")
code = code.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
nodes = [node for node in ast.parse(code).body
         if isinstance(node, ast.FunctionDef) and node.name == "sampled"]
word_port = {"random": random, "namespace": word_helpers}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(word_source), "exec"), word_port)

metadata, blob_hashes = {}, {}
archive = subprocess.check_output(["git", "archive", args.commit, "kanji", "words"])
with tarfile.open(fileobj=io.BytesIO(archive)) as entries:
    for member in entries:
        if member.isfile() and member.name.endswith(".md"):
            blob = entries.extractfile(member).read()
            metadata[member.name] = yaml.safe_load(blob.decode("utf-8").split("---", 2)[1])
            blob_hashes[member.name] = hashlib.sha256(blob).hexdigest()
overrides = {}
if args.drafts:
    for path in sorted(args.drafts.glob("*.md")):
        blob = path.read_bytes()
        fm = yaml.safe_load(blob.decode("utf-8").split("---", 2)[1])
        article = f"words/{fm['word']}.md" if "word" in fm else f"kanji/{fm['kanji']}.md"
        assert {k: v for k, v in fm.items() if k != "quiz_exclusions"} == {
            k: v for k, v in metadata[article].items() if k != "quiz_exclusions"}, article
        metadata[article] = fm
        overrides[article] = hashlib.sha256(blob).hexdigest()
kanji = {fm["kanji"]: fm for path, fm in metadata.items() if path.startswith("kanji/")}
words = {
    fm["word"]: {
        "word": fm["word"], "reading": fm["reading"], "title": fm["title"],
        "type": fm.get("type"), "kanji": fm.get("kanji", []), "tags": fm.get("tags", []),
        "excl": fm.get("quiz_exclusions", []), "cur": fm.get("quiz_distractors", []),
    }
    for path, fm in metadata.items() if path.startswith("words/")
}

kanji_pairs = [("酷", "残"), ("醸", "致"), ("鋼", "刀"), ("鋼", "剣"), ("錯", "非")]
fixtures = [
    (["残", "死", "歳", "酷"], "残", "酷"),
    (["酷", "死", "歳", "残"], "酷", "残"),
    (["死", "残", "歳", "酷"], "死", None),
    (["醸", "酢", "配", "致"], "醸", "致"),
    (["致", "話", "買", "醸"], "致", "醸"),
    (["酢", "醸", "配", "致"], "酢", None),
]
for other in ["刀", "剣"]:
    fixtures.extend([
        (["鋼", "銅", "銀", other], "鋼", other),
        ([other, "銅", "銀", "鋼"], other, "鋼"),
        (["銅", "鋼", "銀", other], "銅", None),
    ])
fixtures.extend([
    (["錯", "銀", "白", "非"], "錯", "非"),
    (["非", "銀", "白", "錯"], "非", "錯"),
    (["銀", "錯", "白", "非"], "銀", None),
])
extra = args.phase.endswith("-extra")
if extra:
    fixtures = []
rows, failures = [], []
for names, target, forbidden in fixtures:
    pool = {c: kanji[c] for c in names}
    pair = next((a, b) for a, b in kanji_pairs if a in pool and b in pool)
    draws = [kanji_port["options"](pool, target, seed) for seed in range(32)]
    bad = sum(set(pair) <= set([target, *draw]) for draw in draws)
    rows.append({"kind": "kanji", "target": target, "forbidden": forbidden,
                 "guardedPair": pair, "pool": names, "unsafeDraws": bad,
                 "draws": 32, "firstWrongLabels": [pool[c]["title"] for c in draws[0]],
                 "wrongChoiceCounts": sorted({len(draw) for draw in draws})})
    if bad:
        failures.append({"kind": "kanji", "target": target, "pair": pair, "unsafeDraws": bad})

word_pairs = ([("醸造", "製造"), ("醸造", "生産"), ("醸し出す", "生じる")]
              if extra else [("感銘", "感ずる")])
for pair in word_pairs:
    control = "感銘" if extra else "鋳造"
    names = [*pair, control, "錠剤"]
    pool = {word: words[word] for word in names}
    guarded = word_helpers["excluded"](pool[pair[0]], pool[pair[1]])
    for target in [*pair, control]:
        draws = [word_port["sampled"](pool, target, seed, expected_count=2 if guarded else 3)
                 for seed in range(32)]
        bad = sum(set(pair) <= set([target, *draw]) for draw in draws)
        rows.append({"kind": "word", "target": target, "guardedPair": pair,
                     "pool": names, "unsafeDraws": bad, "draws": 32,
                     "firstWrongLabels": [pool[c]["title"] for c in sorted(draws[0])],
                     "wrongChoiceCounts": sorted({len(draw) for draw in draws})})
        if bad:
            failures.append({"kind": "word", "target": target, "pair": pair, "unsafeDraws": bad})

full = []
for target in ([] if extra else sorted({c for pair in kanji_pairs for c in pair})):
    draws = [kanji_port["options"](kanji, target, seed) for seed in range(32)]
    assert all(len(draw) == 3 for draw in draws), target
    bad = sum(any(set(pair) <= set([target, *draw]) for pair in kanji_pairs) for draw in draws)
    full.append({"kind": "kanji", "target": target, "draws": 32, "unsafeDraws": bad,
                 "observed": sorted({c for draw in draws for c in draw})})
    if bad:
        failures.append({"kind": "kanji-full", "target": target, "unsafeDraws": bad})
for target in sorted({c for pair in word_pairs for c in pair}):
    draws = [word_port["sampled"](words, target, seed) for seed in range(32)]
    bad = sum(any(set(pair) <= set([target, *draw]) for pair in word_pairs) for draw in draws)
    full.append({"kind": "word", "target": target, "draws": 32, "unsafeDraws": bad,
                 "observed": sorted({c for draw in draws for c in draw})})
    if bad:
        failures.append({"kind": "word-full", "target": target, "unsafeDraws": bad})

out = files / "b197-evidence" / f"review-pairs-{args.phase}.json"
assert not out.exists(), out
out.write_text(json.dumps({
    "phase": args.phase, "snapshot": args.commit, "draftOverrides": overrides,
    "kanjiPairs": [] if extra else kanji_pairs, "wordPairs": word_pairs,
    "partialChecks": rows, "fullChecks": full, "failures": failures,
    "sourceHashes": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in [
        source, audit, word_source, files / "b192-native-QuizBuilder.kt", files / "b192-native-Words.kt",
    ]},
    "baseInputDigest": hashlib.sha256(json.dumps(blob_hashes, sort_keys=True).encode()).hexdigest(),
    "limits": "Retained native-order Python ports, real committed inputs. Word sampling uses the established expected-count adaptation for legitimate fewer-option partial pools. unsafeDraws counts guarded-pair co-presence, not proof of semantic ambiguity in every direction: forward findings can justify a conservative bidirectional edge. Reverse/wrong-choice cases test that symmetric guard. Full pools are samples, not exhaustive semantic certification or native/device execution.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"phase": args.phase, "partialChecks": len(rows),
                  "partialDraws": 32 * len(rows), "fullChecks": len(full),
                  "fullDraws": 32 * len(full), "failures": failures}, ensure_ascii=False))
assert not failures, "Reviewed overlapping answer labels remain selectable"
