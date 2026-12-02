"""Record B175's unchanged-main integration without manufacturing a merge."""
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs" / "n1-sources" / "batch-175-progress.json").read_bytes())
review = (files / "b175-review-runs" / "followup-snapshot").read_text("ascii").strip()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


head = git("rev-parse", "HEAD").decode().strip()
upstream = git("rev-parse", "origin/main").decode().strip()
assert head == review and not git("status", "--porcelain").strip()
assert upstream == ledger["baseCommit"] == ledger["selectionBase"], "Live main changed; inspect integration."
subprocess.run(["git", "merge-base", "--is-ancestor", upstream, head], check=True)
paths = git("diff", "--name-only", upstream, head, "--", "kanji", "words", "strokes").decode().splitlines()
assert len(paths) == 45
for name in ("source-index.json", "baseline-word-candidates.json"):
    path = "docs/n1-sources/" + name
    assert git("show", upstream + ":" + path) == git("show", head + ":" + path)
rows = json.loads(git("show", upstream + ":docs/n1-sources/source-index.json"))
pending = [row for row in rows if row["statusAtFreeze"] == "pending"]
counts = {}
for ref in (upstream, head):
    tree = set(git("ls-tree", "-r", "--name-only", ref).decode().splitlines())
    counts[ref] = sum(row["article"] in tree for row in pending)
assert len(pending) == 1228 and counts[upstream] == 768 and counts[head] == 778
record = {
    "merged": False, "upstream": upstream, "reviewedSnapshot": review,
    "selectionBase": ledger["selectionBase"], "reviewedRuntimeBlobsPreserved": len(paths),
    "allIncomingBlobsPreservedExceptRebuiltManifest": True, "incomingRuntimePaths": [],
    "reviewedPaths": paths, "incomingPaths": [], "frozenEvidenceUnchanged": True,
    "publishedAdditionsBeforeB175": counts[upstream],
    "unpublishedCombinedTreeAdditions": counts[head],
    "packagingPolicy": "Indexed packages remain the hard delivery gate; legacy aggregate ZIP thresholds warn. No B175 guard increase.",
    "limits": "Main is unchanged from the draft base; no merge or re-root was needed. Publication remains pending separate CI, immutable ZIP and public-package checks."
}
out = files / "b175-integration-evidence.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"reviewedSnapshot": review, "upstream": upstream, "merged": False,
                  "reviewedRuntimePaths": len(paths), "incomingPaths": 0}))
