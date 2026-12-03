"""Probe proposed word readings in memory; do not write runtime cards."""
from pathlib import Path
import hashlib
import itertools
import json
import random
import re
import subprocess
import sys

root = Path.cwd()
files = Path(__file__).parent
base = "d6e1c4d7de940ce1088e31ed6c13880c8dacb6a8"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == base
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"])
proposed = {
    "藩": "はん", "藩主": "はんしゅ", "藻": "も", "海藻": "かいそう",
    "虐待": "ぎゃくたい", "虐げる": "しいたげる", "捕虜": "ほりょ", "虜": "とりこ",
    "恐れ": "おそれ", "野蛮": "やばん", "蛮勇": "ばんゆう", "均衡": "きんこう",
    "平衡": "へいこう", "衰える": "おとろえる", "衰退": "すいたい",
    "折衷": "せっちゅう", "衷心": "ちゅうしん", "褐色": "かっしょく",
}
port = root / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
code = port.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "selection_probe", "__file__": str(port)}
saved = sys.argv
sys.argv = [str(port), str(root)]
try:
    exec(compile(code, str(port), "exec"), namespace)
finally:
    sys.argv = saved
words = namespace["W"]
old_pool = list(namespace["RPOOL"])
assert not set(proposed) & words.keys()
for word, reading in proposed.items():
    words[word] = dict(word=word, reading=reading, kanji=list(dict.fromkeys(re.findall("[一-鿿]", word))))
pool = old_pool + [words[word] for word in proposed]
mutations, closeness, attested = (namespace[name] for name in ("mutations", "closeness", "attested"))
proof = (files / "b173_word_reading_proof.py").read_text("utf-8")
functions = proof[proof.index("def exact("):proof.index("rows, failures =")]
exec(compile(functions, str(files / "b173_word_reading_proof.py"), "exec"))
rows, reverse, problems = [], [], []
for word, primary in proposed.items():
    target = words[word]
    reached, outcomes = exact(target, pool)
    alternatives = attested(word)
    assert primary in alternatives, (word, primary, alternatives)
    hits = sorted(reached & alternatives)
    for seed in range(100):
        chosen = sampled(target, pool, seed)
        assert len(chosen) == len(set(chosen)) == 3 and set(chosen) <= reached
    rows.append(dict(word=word, primary=primary, attested=sorted(alternatives),
                     reachableWrongKeys=sorted(reached), attestedWrongKeys=hits,
                     initialPairCount=len(outcomes)))
    problems.extend(dict(word=word, key=key) for key in hits)
for target in old_pool:
    relevant = (attested(target["word"]) - {target["reading"]}) & set(proposed.values())
    if not relevant:
        continue
    before, _ = exact(target, old_pool)
    after, _ = exact(target, pool)
    for key in sorted(relevant):
        row = dict(target=target["word"], attestedKey=key, beforeDrawable=key in before,
                   afterDrawable=key in after, newlyDrawable=key in after and key not in before)
        reverse.append(row)
        if row["newlyDrawable"]:
            problems.append(row)
native = files / "b172-native-Words.kt"
assert hashlib.sha256(native.read_bytes()).hexdigest() == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"
record = dict(baseCommit=base, proposed=proposed, targets=rows, reverse=reverse, problems=problems,
              nativeFileSha256=hashlib.sha256(native.read_bytes()).hexdigest(),
              limits="In-memory proposed spellings/readings with the exact current All corpus and retained verified Python port. Not native execution, arbitrary custom-pool proof, meaning-quiz acceptance or an independently reviewed draft. Final rendered tree requires fresh proofs.")
output = files / "b190-word-selection-probe.json"
assert not output.exists()
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(dict(proposed=len(proposed), sampledDraws=100 * len(proposed),
                      specialCases=[row for row in rows if row["word"] in ("虜", "褐色", "藻", "恐れ")],
                      reverse=reverse, problems=problems), ensure_ascii=False))
