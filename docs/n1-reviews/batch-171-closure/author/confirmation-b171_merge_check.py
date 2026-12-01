"""Verify that integration preserves both upstream and the reviewed runtime blobs."""
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-171-progress.json").read_bytes())
review = "3460524449213393dde54edca395a526e0e5bd8f"
old = ledger["draftBaseCommit"]
upstream = ledger["baseCommit"]


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args])


def tree(ref):
    return {path: header.split()[2] for record in git("ls-tree", "-r", "-z", ref).decode().split("\0")
            if record for header, path in [record.split("\t", 1)]}


assert git("rev-parse", "HEAD").decode().strip() == review
assert git("rev-parse", "MERGE_HEAD").decode().strip() == upstream
assert not git("ls-files", "-u").strip(), "Resolve the generated manifest before checking"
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
assert len(reviewed) == 39
assert not set(reviewed) & set(incoming)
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
assert len(pending) == 1228 and len(delivered) == ledger["accounting"]["publishedPendingRecordsWithCards"] == 728
assert len([row for row in pending if row["article"] in index]) == 738
assert not git("diff", "--name-only", "--", *reviewed).strip()
result = {
    "reviewedSnapshot": review, "upstream": upstream, "merged": True,
    "reviewedRuntimeBlobsPreserved": len(reviewed), "allIncomingBlobsPreservedExceptRebuiltManifest": True,
    "reviewedPaths": reviewed, "incomingPaths": incoming,
    "selectionBase": ledger["selectionBase"], "frozenEvidenceUnchanged": True,
    "publishedAdditionsBeforeB171": len(delivered), "unpublishedCombinedTreeAdditions": 738,
    "limits": "Blob preservation and combined-tree validation, not a fresh linguistic review of unrelated upstream edits."
}
(files / "b171-integration-evidence.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({key: value for key, value in result.items() if key not in {"reviewedPaths", "incomingPaths"}}, ensure_ascii=False))
