"""Re-root the unpublished batch and prove exact reviewed/upstream blob preservation."""
import json
import subprocess
import sys
from pathlib import Path
import yaml

ROOT = Path.cwd()
FILES = Path(__file__).parent
REVIEW = (FILES / "b173-review-runs/followup-snapshot").read_text("ascii").strip()
LEDGER = ROOT / "docs/n1-sources/batch-173-progress.json"
MEMBERSHIP = ROOT / "docs/n1-sources/batch-173-membership.json"


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


def tree(ref):
    return {path: header.split()[2] for record in git("ls-tree", "-r", "-z", ref).decode().split("\0")
            if record for header, path in [record.split("\t", 1)]}


def save(path, record):
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


def prepare():
    ledger = json.loads(LEDGER.read_bytes())
    old = ledger["selectionBase"]
    upstream = git("rev-parse", "origin/main").decode().strip()
    assert git("rev-parse", "HEAD").decode().strip() == REVIEW
    assert git("rev-parse", "MERGE_HEAD").decode().strip() == upstream
    assert git("diff", "--name-only", "--diff-filter=U").decode().splitlines() == ["manifest.json"]
    reviewed = git("diff", "--name-only", old, REVIEW, "--", "kanji", "words", "strokes").decode().splitlines()
    incoming = git("diff", "--name-only", old, upstream).decode().splitlines()
    assert len(reviewed) == 46 and not set(reviewed) & set(incoming)
    for path in ("docs/n1-sources/source-index.json", "docs/n1-sources/baseline-word-candidates.json"):
        assert git("show", old + ":" + path) == git("show", upstream + ":" + path)
    card_paths = [p for p in incoming if p.startswith(("kanji/", "words/")) and p.endswith(".md")]
    for path in card_paths:
        before = yaml.safe_load(git("show", old + ":" + path).decode("utf-8").split("---", 2)[1])
        after = yaml.safe_load(git("show", upstream + ":" + path).decode("utf-8").split("---", 2)[1])
        assert before == after, f"Incoming quiz metadata changed: {path}"
    upstream_tree = tree(upstream)
    rows = json.loads(git("show", upstream + ":docs/n1-sources/source-index.json"))
    pending = [row for row in rows if row["statusAtFreeze"] == "pending"]
    delivered = [row for row in pending if row["article"] in upstream_tree]
    assert len(pending) == 1228 and len(delivered) == 748
    ledger["base"] = ledger["baseCommit"] = upstream
    ledger["integration"] = {
        "merged": True, "upstream": upstream, "reviewedSnapshot": REVIEW,
        "selectionBase": old, "reviewedRuntimeBlobsPreserved": len(reviewed),
        "allIncomingBlobsPreservedExceptRebuiltManifest": True,
        "incomingCardMetadataUnchanged": card_paths,
    }
    save(LEDGER, ledger)
    membership = json.loads(MEMBERSHIP.read_bytes())
    assert membership["selectionBase"] == old
    membership["baseCommit"] = upstream
    save(MEMBERSHIP, membership)
    (ROOT / "manifest.json").write_bytes(git("show", REVIEW + ":manifest.json"))
    save(FILES / "b173-integration-evidence.json", {
        **ledger["integration"], "reviewedPaths": reviewed, "incomingPaths": incoming,
        "frozenEvidenceUnchanged": True, "publishedAdditionsBeforeB173": 748,
        "unpublishedCombinedTreeAdditions": 758,
        "limits": "Exact integration preservation, not a fresh linguistic review of unrelated upstream edits. Combined-tree gates remain separate."
    })
    print(json.dumps({"upstream": upstream, "reviewedRuntimePaths": len(reviewed),
                      "incomingPaths": len(incoming), "incomingCardMetadataUnchanged": len(card_paths)}))


def check_index():
    record = json.loads((FILES / "b173-integration-evidence.json").read_bytes())
    assert not git("ls-files", "-u").strip()
    index = {}
    for row in git("ls-files", "-s", "-z").decode().split("\0"):
        if row:
            header, path = row.split("\t", 1)
            mode, digest, stage = header.split()
            assert stage == "0"
            index[path] = digest
    reviewed, upstream = tree(REVIEW), tree(record["upstream"])
    for path in record["reviewedPaths"]:
        assert index[path] == reviewed[path], path
    for path in record["incomingPaths"]:
        if path != "manifest.json":
            assert index[path] == upstream[path], path
    assert not git("diff", "--name-only", "--", *record["reviewedPaths"]).strip()
    print("All 46 reviewed runtime blobs and unrelated upstream blobs are preserved.")


if __name__ == "__main__":
    {"prepare": prepare, "check-index": check_index}[sys.argv[1]]()
