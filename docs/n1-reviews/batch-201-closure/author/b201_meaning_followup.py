"""Separate counterfactual guard tests from exact-base effects on old targets."""
import copy
import hashlib
import io
import itertools
import json
import random
import subprocess
import sys
import tarfile
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
base = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
capture = json.loads((files / "b201-author-draft-curation.json").read_bytes())
for name, digest in capture["files"].items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
ledger = json.loads((root / "docs" / "n1-sources" / "batch-201-progress.json").read_bytes())
new = {Path(row["article"]).stem for row in ledger["supportMappings"] if row["newArticle"]}
proof = json.loads((files / "b201-meaning-regressions.json").read_bytes())
pairs = proof["pairs"]
assert len(new) == 8 and len(pairs) == 27
source = root / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *sorted(new)]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
template = (files / "b173_meaning_regressions.py").read_text("utf-8")
functions = template[template.index("def summary("):template.index("\n\nrows = []")]
functions = functions.replace("def sampled(pool, target, seed):",
                              "def sampled(pool, target, seed, expected_count=3):")
functions = functions.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
exec(compile(functions, "Retained meaning selection functions", "exec"))

unguarded = copy.deepcopy(current)
for word in new:
    unguarded[word]["excl"] = []
third_target = []
for a, b in pairs:
    names = {a, b, "カメラ", "ホテル"}
    before = {name: unguarded[name] for name in names}
    after = {name: current[name] for name in names}
    for seed in range(100):
        red = sampled(before, "カメラ", seed)
        green = sampled(after, "カメラ", seed, expected_count=2)
        assert {a, b} <= red
        assert not {a, b} <= green
    third_target.append({"pair": [a, b], "target": "カメラ", "seeds": 100,
                         "beforeBothDrawable": True, "afterBothDrawable": False,
                         "afterWrongChoices": 2, "unsafeBackfill": False})

archive_bytes = subprocess.check_output(["git", "archive", base, "--", "words"], cwd=root)
base_headers = {}
with tarfile.open(fileobj=io.BytesIO(archive_bytes)) as archive:
    for entry in archive:
        if not entry.isfile() or not entry.name.endswith(".md"):
            continue
        payload = archive.extractfile(entry).read().replace(b"\r\n", b"\n")
        name = Path(entry.name).stem
        header = payload.split(b"---", 2)[1]
        current_header = (root / "words" / (name + ".md")).read_bytes().replace(b"\r\n", b"\n").split(b"---", 2)[1]
        assert header == current_header, name
        base_headers[name] = hashlib.sha256(header).hexdigest()
assert set(current) - base_headers.keys() == new
baseline = {name: current[name] for name in base_headers}
old_targets = sorted({row["target"] for row in proof["targets"]} - new)
assert len(old_targets) == 16
rows = []
for target in old_targets:
    before_tier, after_tier = summary(baseline, target), summary(current, target)
    before_sample, after_sample = set(), set()
    for seed in range(100):
        before_sample.update(sampled(baseline, target, seed))
        after_sample.update(sampled(current, target, seed))
    label = lambda name: {"word": name, "title": current[name]["title"]}
    rows.append({
        "target": target, "baselineModeledTierCount": len(before_tier),
        "currentModeledTierCount": len(after_tier),
        "addedModeledLabels": [label(name) for name in sorted(after_tier - before_tier)],
        "removedModeledLabels": [label(name) for name in sorted(before_tier - after_tier)],
        "newSampledLabels": [label(name) for name in sorted(after_sample - before_sample)],
        "baselineSampledOutsideTier": [label(name) for name in sorted(before_sample - before_tier)],
        "currentSampledOutsideTier": [label(name) for name in sorted(after_sample - after_tier)],
    })
record = {
    "baseCommit": base, "contentVersion": capture["contentVersion"],
    "uncommittedChangesIncluded": True,
    "captureSha256": hashlib.sha256((files / "b201-author-draft-curation.json").read_bytes()).hexdigest(),
    "exactBaseArchiveSha256": hashlib.sha256(archive_bytes).hexdigest(),
    "allBaselineWordHeadersUnchanged": base_headers,
    "thirdTargetGuardChecks": third_target, "thirdTargetBeforeAfterDraws": 5400,
    "baselineComparisons": rows, "baselineBeforeAfterDraws": 3200,
    "retainedFunctionsSha256": hashlib.sha256(functions.encode("utf-8")).hexdigest(),
    "limits": [
        "The third-target RED state removes only new words' guards; it is a controlled fixture, not the actual base.",
        "The separate actual-base comparison verifies every old word header against Git, then compares sixteen old guard counterparts in the base and draft full pools.",
        "Cutoff sets are the retained approximation; finite native-order Python draws also enforce wrong-choice pair exclusions. Neither is exhaustive native reachability.",
        "No new linguistic approval, arbitrary-pool guarantee, installed Android or handset result.",
    ],
}
out = files / "b201-meaning-followup.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "baselineWordHeaders": len(base_headers), "thirdTargetCases": len(third_target),
    "thirdTargetBeforeAfterDraws": 5400, "baselineBeforeAfterDraws": 3200,
    "targets": [{key: value for key, value in row.items()
                 if key in ("target", "baselineModeledTierCount", "currentModeledTierCount", "addedModeledLabels")}
                for row in rows],
}, ensure_ascii=False))
