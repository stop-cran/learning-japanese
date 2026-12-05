"""Bind the accepted repair's exact runtime, CI, signatures and archive to a receipt."""
from pathlib import Path
import hashlib
import json
import subprocess

F = Path(__file__).parent
ROOT = Path.cwd()
P = ROOT / "docs" / "n1-reviews" / "issue-073-publication"
ledger_path = ROOT / "docs" / "n1-sources" / "issue-073-spelling-cues.json"
git = lambda *a: subprocess.check_output(["git", "-c", "core.longpaths=true", *a])
sha = lambda b: hashlib.sha256(b).hexdigest()
commit = git("rev-parse", "HEAD").decode().strip()
ledger = json.loads(ledger_path.read_bytes())
assert not ledger["runtimePublished"] and ledger["status"] == "review closed; publication pending"
verified = json.loads((F / ("issue73-supported-verified-" + commit[:12] + ".json")).read_bytes())
assert verified["commit"] == commit
public = json.loads(Path(verified["receipt"]).read_bytes())
local = json.loads(Path(verified["localZipReceipt"]).read_bytes())
assert public["commit"] == local["commit"] == commit
assert public["verifiedRuntimeHashes"] == local["verifiedRuntimeHashes"] == ledger["runtimeManifestEntries"]
assert public["contentVersion"] == ledger["contentVersion"]
assert public["manifestSha256"] == ledger["manifestSha256"]
assert public["packages"]["verifiedPublicDownload"] and public["packages"]["verifiedAfterUpload"]
assert public["allPublishingBudgetsPassed"] and not public["legacyZipWarnings"]
closure = "docs/n1-reviews/issue-073-closure/"
inventory_raw = git("show", commit + ":" + closure + "capture-inventory.json")
inventory = json.loads(inventory_raw)
for path, meta in inventory["files"].items():
    assert sha(git("show", commit + ":" + closure + path)) == meta["sha256"], path
assert not git("diff", "--name-only", ledger["reviewedSnapshot"], commit, "--",
               "manifest.json", "kanji", "words", "articles", "strokes", "tools", "docs/content-format.md")
P.mkdir(exist_ok=False)
files = {}
for name, source in (
    ("publication-receipt.json", Path(verified["receipt"])),
    ("independent-zip-receipt.json", Path(verified["localZipReceipt"])),
    ("github-identities.json", F / ("issue73-supported-github-identities-" + commit[:12] + ".json")),
    ("local-signatures.json", F / ("issue73-supported-outgoing-" + commit[:12] + ".json")),
    ("ci-discovery.json", F / ("issue73-supported-ci-discovery-" + commit[:12] + ".json")),
):
    raw = source.read_bytes()
    assert b"C:\\\\Users\\\\" not in raw and b"C:/Users/" not in raw, name
    (P / name).write_bytes(raw)
    files[name] = {"sha256": sha(raw), "bytes": len(raw)}
identities = json.loads((P / "github-identities.json").read_bytes())
assert all(r["verified"] and r["reason"] == "valid" and
           r["authorLogin"] == r["committerLogin"] == "stop-cran" for r in identities["commits"])
record = {
    "contentCommit": commit, "reviewedSnapshot": ledger["reviewedSnapshot"],
    "appCommit": ledger["appCommit"], "ciRunId": verified["runId"],
    "ciUrl": "https://github.com/stop-cran/learning-japanese/actions/runs/" + verified["runId"],
    "publicReleaseUrl": verified["releaseUrl"], "contentVersion": public["contentVersion"],
    "manifestSha256": public["manifestSha256"], "verifiedRuntimeHashes": public["verifiedRuntimeHashes"],
    "closureFilesVerifiedFromCommittedBlobs": len(inventory["files"]),
    "captureInventorySha256": sha(inventory_raw),
    "nativeBeforeAfterExecutedAt": [ledger["baseCommit"], ledger["reviewedSnapshot"]],
    "unchangedRuntimeSinceReviewedSnapshot": True,
    "newCommitsWithVerifiedGitHubIdentities": len(identities["commits"]),
    "accounting": ledger["accounting"], "files": files,
    "notes": [
        "All outgoing commits have valid GitHub signatures and stop-cran author/committer identities.",
        "The published runtime, validator, tests and format contract equal the independently reviewed candidate bytes.",
        "Full-tree JVM replay and actual-content Compose/Room acceptance are complementary evidence at the pinned app revision.",
        "Neither source-extraction replay nor Robolectric is handset, APK or native-speaker acceptance.",
        "Archive figures come from the actual commit-bound API ZIP, not the Windows checkout.",
        "Indexed assets were anonymously downloaded and verified at publication time; no GitHub immutable-release guarantee is asserted.",
        "The receipt-only commit is verified separately, not self-referentially asserted in this record."
    ]
}
(P / "publication.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
ledger["runtimePublished"] = True
ledger["status"] = "published and verified"
ledger["publication"] = dict(commit=commit, ciRunId=verified["runId"],
                             record="docs/n1-reviews/issue-073-publication/publication.json")
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"commit": commit, "runId": verified["runId"], "files": len(files),
                  "closureFilesVerified": len(inventory["files"]),
                  "runtimeHashes": public["verifiedRuntimeHashes"], "releaseUrl": verified["releaseUrl"]}))
