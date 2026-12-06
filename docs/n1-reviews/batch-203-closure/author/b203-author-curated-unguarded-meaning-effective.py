"""Inspect full-pool choices for new words without direct exclusion pairs."""
import hashlib
import itertools
import json
import random
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
ledger = json.loads((root / "docs/n1-sources/batch-203-progress.json").read_bytes())
assert subprocess.check_output(["git", "merge-base", head, ledger["baseCommit"]]).decode().strip() == ledger["baseCommit"]
initial_manifest = (root / "manifest.json").read_bytes()
initial_status = subprocess.check_output(["git", "status", "--porcelain"])
input_hashes = {str(p.relative_to(root)).replace("\\", "/"): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted((root / "words").glob("*.md"))}
pairs = json.loads((files / "b203-author-curated-meaning-regressions.json").read_bytes())
new = {Path(r["article"]).stem for r in ledger["supportMappings"] if r["newArticle"]}
targets = sorted(new - {r["target"] for r in pairs["targets"]})
assert targets == ["伊", "伶人"]
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *targets]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
template = (files / "b173_meaning_regressions.py").read_text("utf-8")
functions = template[template.index("def summary("):template.index("\n\nrows = []")]
exec(compile(functions, "Retained meaning selection functions", "exec"))
rows = []
for target in targets:
    assert not current[target]["excl"]
    modeled = summary(current, target)
    observed = set()
    for seed in range(100):
        observed.update(sampled(current, target, seed))
    label = lambda w: {"word": w, "title": current[w]["title"]}
    rows.append({
        "target": target,
        "currentModeledTier": [label(w) for w in sorted(modeled)],
        "sampledLabels": [label(w) for w in sorted(observed)],
        "sampledOutsidePrintedTier": [label(w) for w in sorted(observed - modeled)],
    })
record = {
    "observedHead": head, "uncommittedChangesIncluded": bool(initial_status.strip()),
    "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "allWordInputHashes": input_hashes, "targets": rows, "drawsPerTarget": 100, "totalDraws": 100 * len(targets),
    "nativeRevision": pairs["nativeRevision"],
    "nativeSourceSha256": pairs["nativeSourceSha256"],
    "retainedFunctionsSha256": hashlib.sha256(functions.encode("utf-8")).hexdigest(),
    "limits": "Fresh bounded Python-port execution on the hash-bound working tree, not native execution or semantic approval. These two new words have no direct pairs, so they are absent from the pair-regression report. The report preserves all modeled cutoff candidates and sampled outside-tier labels; no before/after comparison or exhaustive random reachability is claimed."
}
assert (root / "manifest.json").read_bytes() == initial_manifest
assert subprocess.check_output(["git", "status", "--porcelain"]) == initial_status
assert all(hashlib.sha256(root.joinpath(*name.split("/")).read_bytes()).hexdigest() == digest
           for name, digest in input_hashes.items())
out = files / "b203-author-curated-unguarded-meaning.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "observedHead": head, "uncommittedChangesIncluded": bool(initial_status.strip()), "draws": 100 * len(targets),
    "targets": [{"target": r["target"], "modeled": len(r["currentModeledTier"]),
                 "sampled": len(r["sampledLabels"]), "outside": len(r["sampledOutsidePrintedTier"])}
                for r in rows]}, ensure_ascii=False))
