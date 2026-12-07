"""Bind B209 research to the accepted B208 publication and frozen source rows."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", "--no-pager", *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain")
verified = json.loads((F / "b208-verified-48921d4f1b58.json").read_bytes())
receipt = json.loads(Path(verified["receipt"]).read_bytes())
checkpoint = json.loads((F / "b208-issue-receipt.json").read_bytes())
assert verified["commit"] == receipt["commit"] == BASE
assert receipt["manifestEqual"] and receipt["allPublishingBudgetsPassed"]
assert receipt["packages"]["verifiedAfterUpload"] and receipt["packages"]["verifiedPublicDownload"]
assert checkpoint["readBackConfirmed"] and checkpoint["author"] == "stop-cran"
assert checkpoint["id"] == 7475445055
manifest_raw = git("show", BASE + ":manifest.json")
manifest = json.loads(manifest_raw)
assert sha(manifest_raw) == receipt["manifestSha256"]
source_raw = git("show", BASE + ":docs/n1-sources/source-index.json")
assert sha(source_raw) == "0d517145b92c19ea4a17ba5aa9ca12c18f408001fdc01f0f7bb1a99659bbe1dd"
source = json.loads(source_raw)
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
absent = [row for row in pending if row["article"] not in manifest["files"]]
assert (len(source), len(pending), len(pending) - len(absent), len(absent)) == (1232, 1228, 1071, 157)
assert Counter(row["metadata"]["grade"] for row in absent) == {"9": 157}
record = {
    "baseCommit": BASE,
    "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw),
    "sourceIndexGitBlobSha256": sha(source_raw),
    "acceptedPublication": {
        "commit": BASE,
        "runId": verified["runId"],
        "receiptSha256": sha(Path(verified["receipt"]).read_bytes()),
        "issueCheckpoint": checkpoint["url"],
        "checkpointBodySha256": checkpoint["bodySha256"],
        "boundary": "Prior exact-commit delivery evidence; not a fresh download in this baseline step.",
    },
    "sourceRows": len(source), "frozenAdditions": len(pending),
    "deliveredAdditions": len(pending) - len(absent), "absent": len(absent),
    "absentGrades": dict(Counter(row["metadata"]["grade"] for row in absent)),
    "kanji": sum(name.startswith("kanji/") and name.endswith(".md") for name in manifest["files"]),
    "words": sum(name.startswith("words/") and name.endswith(".md") for name in manifest["files"]),
    "remainingRows": [
        {"kanji": row["kanji"], "sourceRow": row["sourceRow"],
         "on": row["metadata"]["onyomi"], "kun": row["metadata"]["kunyomi"]}
        for row in absent
    ],
    "status": "Verified delivered baseline; no B209 selection or learner draft yet.",
}
target = F / "b209-baseline.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({k: v for k, v in record.items() if k != "remainingRows"}, ensure_ascii=False))
print(json.dumps({"firstRemainingRows": record["remainingRows"][:40]}, ensure_ascii=False))
