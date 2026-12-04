"""Recheck the affected meaning-choice scope without overwriting initial proofs."""
import copy
import hashlib
import itertools
import json
import random
import subprocess
import sys
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
initial = "e153f59b6357bb07226ff50cff7ff4c9e723d236"
head = "9b8709dda7438272aade09b7ceab268fb994a261"
git = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", *a])
assert git("rev-parse", "HEAD").decode().strip() == head
assert not git("status", "--porcelain").strip()
ledger = json.loads((root / "docs" / "n1-sources" / "batch-196-progress.json").read_bytes())
pairs = sorted({tuple(sorted((r["word"], other)))
                for r in ledger["wordQuizAudit"]["directExclusions"] for other in r["exclude"]})
original = json.loads((files / "b196-meaning-regressions.json").read_bytes())
new_pairs = {tuple(sorted(p)) for p in (("輪郭", "要領"), ("還元", "返却"))}
assert set(pairs) == {tuple(p) for p in original["pairs"]} | new_pairs
new_words = {Path(r["article"]).stem for r in ledger["supportMappings"] if r["newArticle"]}
targets = sorted(new_words | {w for pair in pairs for w in pair})
source = root / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *targets]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
before = copy.deepcopy(current)
for word, extra in (("輪郭", "要領"), ("還元", "返却")):
    old = yaml.safe_load(git("show", initial + f":words/{word}.md").decode().split("---", 2)[1])
    assert set(current[word]["excl"]) == set(old["quiz_exclusions"]) | {extra}
    before[word]["excl"] = old["quiz_exclusions"]
template = (files / "b173_meaning_regressions.py").read_text("utf-8")
functions = template[template.index("def summary("):template.index("\n\nrows = []")]
exec(compile(functions, "Retained meaning selection functions", "exec"))
rows = []
for target in targets:
    old_tier, new_tier = summary(before, target), summary(current, target)
    old_seen, new_seen = set(), set()
    for seed in range(100):
        old_seen.update(sampled(before, target, seed))
        new_seen.update(sampled(current, target, seed))
    for a, b in pairs:
        forbidden = b if target == a else a if target == b else None
        if forbidden:
            assert forbidden not in new_tier and forbidden not in new_seen, (target, forbidden)
    label = lambda w: {"word": w, "title": current[w]["title"]}
    rows.append({
        "target": target,
        "currentModeledTier": [label(w) for w in sorted(new_tier)],
        "newAtPrintedCutoff": [label(w) for w in sorted(new_tier - old_tier)],
        "removedAtPrintedCutoff": [label(w) for w in sorted(old_tier - new_tier)],
        "newSampledLabels": [label(w) for w in sorted(new_seen - old_seen)],
        "sampledOutsidePrintedTier": [label(w) for w in sorted(new_seen - new_tier)],
    })
record = {
    "initialSnapshot": initial, "snapshot": head,
    "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "pairs": pairs, "newPairs": sorted(new_pairs), "targets": rows,
    "drawsPerTargetPerSnapshot": 100, "totalDraws": 200 * len(targets),
    "newWordsCovered": sorted(new_words),
    "nativeRevision": original["nativeRevision"],
    "nativeSourceSha256": original["nativeSourceSha256"],
    "retainedFunctionsSha256": hashlib.sha256(functions.encode()).hexdigest(),
    "limits": "Fresh bounded Python-port execution on the final committed tree versus the initial freeze, restoring only the two changed exclusion fields. Every new word and current direct-pair endpoint is included. Printed tiers are approximate and samples are not exhaustive native reachability or semantic approval; all new labels are retained for review. Initial proofs and the separate native witnesses remain unchanged.",
}
out = files / "b196-review-meaning-delta.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "snapshot": head, "pairs": len(pairs), "targets": len(targets),
    "newWords": len(new_words), "draws": record["totalDraws"],
    "changedVectors": [r for r in rows if any(r[k] for k in (
        "newAtPrintedCutoff", "removedAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier"))],
}, ensure_ascii=False))
