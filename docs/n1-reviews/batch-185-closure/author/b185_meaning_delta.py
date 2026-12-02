"""Compare the exact initial word headers with the corrected B185 corpus."""
import hashlib
import io
import itertools
import json
import random
import subprocess
import sys
import tarfile
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b185-panel-state.json").read_bytes())["snapshot"]
ledger = json.loads((root / "docs/n1-sources/batch-185-progress.json").read_bytes())
pairs = ledger["sources"]["reviewCorrections"]["meaningPairs"]
assert pairs == [["厳粛", "厳重"], ["窮屈", "厳重"]]
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *(a for a, _ in pairs)]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]


class Blob:
    def __init__(self, data):
        self.data = data

    def read_text(self, encoding):
        return self.data.decode(encoding).replace("\r\n", "\n")


before = {}
archive_bytes = subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "archive", initial, "words"])
with tarfile.open(fileobj=io.BytesIO(archive_bytes)) as archive:
    for member in archive:
        if not member.isfile() or not member.name.endswith(".md"):
            continue
        fm = namespace["front"](Blob(archive.extractfile(member).read()))
        before[fm["word"]] = dict(
            word=fm["word"], reading=fm.get("reading", ""), title=fm.get("title", ""),
            type=fm.get("type") or None, kanji=fm.get("kanji", []) or [],
            tags=fm.get("tags", []) or [], excl=fm.get("quiz_exclusions", []) or [],
            cur=fm.get("quiz_distractors", []) or [])
assert set(before) - set(current) == {"竜"}
assert not set(current) - set(before)
assert {word for word in current if before[word] != current[word]} == {"厳粛", "窮屈"}
for word in ("厳粛", "窮屈"):
    assert {key for key in current[word] if before[word][key] != current[word][key]} == {"excl"}
retained = (files / "b173_meaning_regressions.py").read_text("utf-8")
functions = retained[retained.index("def summary("):retained.index("\nrows = []")]
functions = functions.replace("def sampled(pool, target, seed):",
                              "def sampled(pool, target, seed, expected_count=3):")
functions = functions.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
exec(compile(functions, str(files / "b185-delta-retained-functions.py"), "exec"))
rows = []
for a, b in pairs:
    assert not namespace["excluded"](before[a], before[b])
    assert namespace["excluded"](current[a], current[b])
    for target, forbidden in ((a, b), (b, a)):
        names = {target, forbidden, "カメラ", "ホテル"}
        old_pool = {word: before[word] for word in sorted(names)}
        new_pool = {word: current[word] for word in sorted(names)}
        old_count = new_count = old_partial = new_partial = 0
        for seed in range(100):
            old_count += forbidden in sampled(before, target, seed)
            new_count += forbidden in sampled(current, target, seed)
            old_partial += forbidden in sampled(old_pool, target, seed)
            new_partial += forbidden in sampled(new_pool, target, seed, expected_count=2)
        assert new_count == new_partial == 0
        assert old_partial == 100
        rows.append({
            "target": target, "title": current[target]["title"],
            "forbidden": forbidden, "forbiddenTitle": current[forbidden]["title"],
            "initialFullPoolHits": old_count, "correctedFullPoolHits": new_count,
            "partialPool": sorted(names), "initialPartialPoolHits": old_partial,
            "correctedPartialPoolHits": new_partial,
            "remainingWrongChoices": 2, "excludedChoiceNeverRestored": True,
        })
dragon_pool = {word: before[word] for word in ("竜", "辰", "カメラ", "ホテル")}
assert not namespace["excluded"](before["竜"], before["辰"])
dragon_hits = sum("辰" in sampled(dragon_pool, "竜", seed) for seed in range(100))
assert dragon_hits == 100
result = {
    "initialSnapshot": initial,
    "correctedTree": "Uncommitted B185 review corrections; bind to the later confirmation snapshot.",
    "initialWordCount": len(before), "correctedWordCount": len(current),
    "initialSelectorCorpusSha256": hashlib.sha256(
        json.dumps(before, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    "correctedSelectorCorpusSha256": hashlib.sha256(
        json.dumps(current, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    "pairs": pairs, "checks": rows, "fullPoolDraws": 800, "partialPoolDraws": 800,
    "removedTarget": {
        "word": "竜", "initialReading": before["竜"]["reading"],
        "initialTitle": before["竜"]["title"],
        "reportedAlternative": "辰", "alternativeTitle": before["辰"]["title"],
        "initialPartialPool": list(dragon_pool), "draws": 100, "ambiguousChoiceHits": dragon_hits,
        "correctedDisposition": "No standalone 竜 article or word-quiz target remains. This is removal of an optional unpublished target, not a selector fix or a claim that native たつ is invalid.",
    },
    "nativeSourceSha256": hashlib.sha256((files / "b185-native-Words.kt").read_bytes()).hexdigest(),
    "limits": "Exact initial word headers from its Git archive, including the removed article, versus the corrected corpus. Native-order Python sampling and named partial fixtures, not native execution or universal future-pool safety.",
}
(files / "b185-meaning-delta.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(result, ensure_ascii=False, indent=2))
