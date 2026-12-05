"""Record the verified content publication without changing batch ownership."""
import collections
import hashlib
import json
import os
import subprocess
from pathlib import Path

import yaml


FILES = Path(__file__).parent
ROOT = Path.cwd()
HEAD = "0a25c73f4a45a7e0b06e89cf386e9de0917f771c"
OUT = FILES / "partner-notes-maintenance-e7c9cc7f" / "delivery"
CLOSURE = ROOT / "docs" / "n1-reviews" / "partner-notes-maintenance"
PUB = CLOSURE / "publication"
REPO = "stop-cran/learning-japanese"


def read(*args):
    return subprocess.check_output(args).decode("utf-8").strip()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def put(name, data):
    with (PUB / name).open("xb") as stream:
        stream.write(data)


def put_json(name, data):
    put(name, (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())


def main():
    assert read("git", "rev-parse", "HEAD") == HEAD
    assert not read("git", "status", "--porcelain")
    os.environ["GH_TOKEN"] = read("gh", "auth", "token", "--user", "stop-cran")
    assert read("gh", "api", "user", "--jq", ".login") == "stop-cran"
    assert read("git", "ls-remote", "origin", "refs/heads/main").split()[0] == HEAD
    verified = json.loads((OUT / ("partner-notes-verified-" + HEAD[:12] + ".json")).read_bytes())
    assert verified["commit"] == HEAD
    published_bytes = Path(verified["receipt"]).read_bytes()
    published = json.loads(published_bytes)
    local_bytes = Path(verified["localZipReceipt"]).read_bytes()
    local = json.loads(local_bytes)
    for key in local:
        assert published[key] == local[key], key
    assert published["packages"]["verifiedAfterUpload"] and published["packages"]["verifiedPublicDownload"]
    run = json.loads(read("gh", "api", f"repos/{REPO}/actions/runs/{verified['runId']}"))
    assert run["head_sha"] == HEAD and run["head_branch"] == "main" and run["event"] == "push"
    assert run["status"] == "completed" and run["conclusion"] == "success"
    assert run["workflow_id"] == 378446878
    signatures_bytes = (OUT / ("b201-github-identities-" + HEAD[:12] + ".json")).read_bytes()
    signatures = json.loads(signatures_bytes)
    assert {r["commit"] for r in signatures["commits"]} == {
        "03538fefe270c6328936dd84bc5e7b77213a0a9f", HEAD,
    }
    assert all(r["verified"] and r["reason"] == "valid" for r in signatures["commits"])
    index_bytes = subprocess.check_output(["git", "show", "HEAD:docs/n1-sources/source-index.json"])
    index = json.loads(index_bytes)
    pending = [row for row in index if row["statusAtFreeze"] == "pending"]
    delivered = [row for row in pending if (ROOT / row["article"]).is_file()]
    missing = [row for row in pending if not (ROOT / row["article"]).is_file()]
    levels = collections.Counter()
    for row in delivered:
        article = (ROOT / row["article"]).read_text("utf-8")
        levels[str(yaml.safe_load(article.split("---", 2)[1])["jlpt"])] += 1
    grades = dict(collections.Counter(row["metadata"]["grade"] for row in missing))
    assert len(pending) == 1228 and levels == {"1": 1027, "2": 6} and grades == {"9": 195}
    PUB.mkdir()
    put("zip-receipt.json", published_bytes)
    put("local-zip-receipt.json", local_bytes)
    put("content-stack-signatures.json", signatures_bytes)
    put_json("ci-run.json", {key: run[key] for key in [
        "id", "head_sha", "head_branch", "event", "workflow_id", "path",
        "status", "conclusion", "html_url", "run_attempt", "created_at", "updated_at",
    ]})
    put_json("source-membership.json", {
        "commit": HEAD, "sourceIndexSha256": sha(index_bytes), "frozenPendingRows": len(pending),
        "delivered": len(delivered), "deliveredActualJlptLevels": dict(levels),
        "remaining": len(missing), "remainingGrades": grades,
        "firstRemaining": {"sourceRow": missing[0]["sourceRow"], "kanji": missing[0]["kanji"]},
        "newCardsInMaintenance": 0,
    })
    put_json("provenance.json", {
        "contentCommit": HEAD, "reviewedSnapshot": verified["reviewedSnapshot"],
        "ciRunId": run["id"], "ciUrl": run["html_url"], "contentVersion": published["contentVersion"],
        "manifestSha256": published["manifestSha256"],
        "verifiedRuntimeHashes": published["verifiedRuntimeHashes"],
        "exactLocalAndCiZipReceiptAgreement": True,
        "releaseUrl": published["packages"]["releaseUrl"],
        "releasePlatformImmutableFlag": published["packages"]["immutable"],
        "status": "Content commit verified; later documentation-only receipt commit is checked separately.",
        "closureInventorySha256": sha((CLOSURE / "capture-inventory.json").read_bytes()),
        "originalReviewSha256": sha((CLOSURE / "review-report.txt").read_bytes()),
        "limits": [
            "The indexed release reports immutable=false; verified content-addressed asset hashes are not a platform immutability guarantee.",
            "Exact-commit CI and delivered hashes do not certify every linguistic statement or native-device behavior.",
            "This repair preserves all frozen membership and batch ownership; 195 name-use rows remain.",
        ],
    })
    put("record-publication.py", Path(__file__).read_bytes())
    inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}
                 for p in sorted(PUB.iterdir()) if p.is_file()}
    put_json("inventory.json", {"contentCommit": HEAD, "files": inventory})
    print(json.dumps({"contentCommit": HEAD, "ci": run["id"], "receiptFiles": len(inventory),
                      "runtimeFiles": published["verifiedRuntimeHashes"],
                      "sourceDelivered": len(delivered), "remaining": len(missing)}, indent=2))


if __name__ == "__main__":
    main()
