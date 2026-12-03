"""Compare initial and corrected B190 headers for two direct meaning pairs."""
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
initial = json.loads((files / "b190-panel-state.json").read_bytes())["snapshot"]
ledger = json.loads((root / "docs/n1-sources/batch-190-progress.json").read_bytes())
pairs = ledger["sources"]["reviewCorrections"]["meaningPairs"]
assert pairs == [["藩主", "諸侯"], ["衰える", "しぼむ"]]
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
assert set(before) == set(current)
assert {word for word in current if before[word] != current[word]} == {"藩主", "衰える"}
for word in ("藩主", "衰える"):
    assert {key for key in current[word] if before[word][key] != current[word][key]} == {"excl"}
retained = (files / "b173_meaning_regressions.py").read_text("utf-8")
functions = retained[retained.index("def summary("):retained.index("\nrows = []")]
functions = functions.replace("def sampled(pool, target, seed):",
                              "def sampled(pool, target, seed, expected_count=3):")
functions = functions.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
exec(compile(functions, str(files / "b190-delta-retained-functions.py"), "exec"))
rows = []
for a, b in pairs:
    assert not namespace["excluded"](before[a], before[b])
    assert namespace["excluded"](current[a], current[b])
    for target, forbidden in ((a, b), (b, a)):
        names = {target, forbidden, "カメラ", "ホテル"}
        old_pool = {word: before[word] for word in sorted(names)}
        new_pool = {word: current[word] for word in sorted(names)}
        old_tier, new_tier = summary(before, target), summary(current, target)
        assert forbidden not in new_tier
        old_sample, new_sample = set(), set()
        old_count = new_count = old_partial = new_partial = 0
        for seed in range(100):
            old_draw, new_draw = sampled(before, target, seed), sampled(current, target, seed)
            old_sample.update(old_draw)
            new_sample.update(new_draw)
            old_count += forbidden in old_draw
            new_count += forbidden in new_draw
            old_partial += forbidden in sampled(old_pool, target, seed)
            new_partial += forbidden in sampled(new_pool, target, seed, expected_count=2)
        assert new_count == new_partial == 0
        assert old_partial == 100
        label = lambda word: {"word": word, "title": current[word]["title"]}
        rows.append({
            "target": target, "title": current[target]["title"],
            "forbidden": forbidden, "forbiddenTitle": current[forbidden]["title"],
            "initialFullPoolHits": old_count, "correctedFullPoolHits": new_count,
            "partialPool": sorted(names), "initialPartialPoolHits": old_partial,
            "correctedPartialPoolHits": new_partial,
            "remainingWrongChoices": 2, "excludedChoiceNeverRestored": True,
            "initialTierContainedPair": forbidden in old_tier,
            "currentModeledTier": [label(w) for w in sorted(new_tier)],
            "newAtPrintedCutoff": [label(w) for w in sorted(new_tier - old_tier)],
            "newSampledLabels": [label(w) for w in sorted(new_sample - old_sample)],
            "sampledOutsidePrintedTier": [label(w) for w in sorted(new_sample - new_tier)],
        })
result = {
    "initialSnapshot": initial,
    "correctedTree": "Current B190 tree; bind to the confirmation snapshot after staging and signing.",
    "initialWordCount": len(before), "correctedWordCount": len(current),
    "initialSelectorCorpusSha256": hashlib.sha256(
        json.dumps(before, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    "correctedSelectorCorpusSha256": hashlib.sha256(
        json.dumps(current, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    "pairs": pairs, "checks": rows, "fullPoolDraws": 800, "partialPoolDraws": 800,
    "nativeSourceSha256": hashlib.sha256((files / "b190-native-Words.kt").read_bytes()).hexdigest(),
    "limits": "Exact initial headers from their Git archive versus corrected headers. Named source-equivalent Python fixtures, not native execution or unrestricted future-pool safety. The paired choices stay excluded even when fewer than three wrong choices remain.",
}
(files / "b190-meaning-delta.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "pairs": len(pairs), "directionalCases": len(rows),
    "fullPoolDraws": result["fullPoolDraws"], "partialPoolDraws": result["partialPoolDraws"],
    "correctedForbiddenHits": sum(r["correctedFullPoolHits"] + r["correctedPartialPoolHits"] for r in rows),
}, ensure_ascii=False))
