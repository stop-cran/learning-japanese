"""Verify exact reviewed and upstream blobs before a B172 integration commit."""
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-172-progress.json").read_bytes())
review = (files / "b172-review-runs/followup-snapshot").read_text("ascii").strip()
old, upstream = ledger["selectionBase"], ledger["baseCommit"]


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args])


def tree(ref):
    return {path: header.split()[2] for record in git("ls-tree", "-r", "-z", ref).decode().split("\0")
            if record for header, path in [record.split("\t", 1)]}


assert git("rev-parse", "MERGE_HEAD").decode().strip() == upstream
assert not git("ls-files", "-u").strip()
index = {}
for record in git("ls-files", "-s", "-z").decode().split("\0"):
    if record:
        header, path = record.split("\t", 1)
        mode, digest, stage = header.split()
        assert stage == "0"
        index[path] = digest
review_tree, upstream_tree = tree(review), tree(upstream)
reviewed = git("-c", "core.quotepath=false", "diff", "--name-only", old, review,
               "--", "kanji", "words", "strokes").decode().splitlines()
incoming = git("-c", "core.quotepath=false", "diff", "--name-only", old, upstream).decode().splitlines()
assert len(reviewed) == 49 and not set(reviewed) & set(incoming)
for path in reviewed:
    assert index[path] == review_tree[path], path
for path in incoming:
    if path != "manifest.json":
        assert index[path] == upstream_tree[path], path
for path in ("docs/n1-sources/source-index.json", "docs/n1-sources/baseline-word-candidates.json"):
    assert git("show", old + ":" + path) == git("show", upstream + ":" + path), path
rows = json.loads(git("show", upstream + ":docs/n1-sources/source-index.json"))
pending = [row for row in rows if row["statusAtFreeze"] == "pending"]
delivered = [row for row in pending if row["article"] in upstream_tree]
combined = [row for row in pending if row["article"] in index]
assert len(pending) == 1228 and len(delivered) == ledger["accounting"]["publishedPendingRecordsWithCards"] == 738
assert len(combined) == 748
assert not git("diff", "--name-only", "--", *reviewed).strip()
result = {
    "reviewedSnapshot": review, "upstream": upstream, "merged": True,
    "reviewedRuntimeBlobsPreserved": len(reviewed), "allIncomingBlobsPreservedExceptRebuiltManifest": True,
    "reviewedPaths": reviewed, "incomingPaths": incoming, "selectionBase": old,
    "frozenEvidenceUnchanged": True, "publishedAdditionsBeforeB172": len(delivered),
    "unpublishedCombinedTreeAdditions": len(combined),
    "limits": "Exact blob preservation and combined-tree validation, not a fresh linguistic review of unrelated upstream edits."
}
(files / "b172-integration-evidence.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({k: v for k, v in result.items() if k not in {"reviewedPaths", "incomingPaths"}}, ensure_ascii=False))
