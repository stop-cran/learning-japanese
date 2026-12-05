"""Use the established exact-commit delivery checks for the five-note repair."""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path


FILES = Path(__file__).parent
SNAPSHOT = "03538fefe270c6328936dd84bc5e7b77213a0a9f"
CLOSURE = "docs/n1-reviews/partner-notes-maintenance"
OUTPUT = FILES / "partner-notes-maintenance-e7c9cc7f" / "delivery"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["publish", "verify"])
    parser.add_argument("--base")
    args = parser.parse_args()
    if args.stage == "publish":
        assert args.base
    else:
        assert args.base is None
    spec = importlib.util.spec_from_file_location(
        "partner_note_delivery_helpers", FILES / "b201-publication-effective.py"
    )
    helpers = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helpers)
    def local_tool(name, *tool_args):
        helpers.run(sys.executable, "-B", "-X", "utf8", str(Path(name)), *tool_args)
    helpers.tool = local_tool
    OUTPUT.mkdir(exist_ok=True)
    helpers.FILES = OUTPUT
    os.environ["GH_TOKEN"] = helpers.read("gh", "auth", "token", "--user", "stop-cran")
    assert helpers.gh("api", "user", "--jq", ".login") == "stop-cran"
    os.environ.update(
        GIT_AUTHOR_NAME="stop-cran", GIT_AUTHOR_EMAIL="stop-cran@list.ru",
        GIT_COMMITTER_NAME="stop-cran", GIT_COMMITTER_EMAIL="stop-cran@list.ru",
    )
    head = helpers.git("rev-parse", "HEAD")
    assert not helpers.git("status", "--porcelain")
    record = json.loads(subprocess.check_output(["git", "show", f"HEAD:{CLOSURE}/reconciliation.json"]))
    assert record["snapshot"] == SNAPSHOT
    assert record["status"] == "accepted for bounded publication; verification recorded separately"
    assert not record["unresolvedFindings"]
    report = subprocess.check_output(["git", "show", f"HEAD:{CLOSURE}/review-report.txt"])
    assert hashlib.sha256(report).hexdigest() == record["review"]["reportSha256"]
    changed = subprocess.check_output([
        "git", "-c", "core.quotepath=false", "diff", "--name-only", "-z", SNAPSHOT, head
    ]).decode("utf-8").strip("\0").split("\0")
    assert changed and all(p.startswith(CLOSURE + "/") for p in changed), changed
    expected_manifest = subprocess.check_output(["git", "show", SNAPSHOT + ":manifest.json"])
    assert subprocess.check_output(["git", "show", "HEAD:manifest.json"]) == expected_manifest
    manifest = json.loads(expected_manifest)
    assert manifest["contentVersion"] == "bfa139fe001198bc"
    result = helpers.release(args.base) if args.stage == "publish" else helpers.verify(head)
    receipt = json.loads(Path(result["receipt"]).read_bytes())
    assert receipt["commit"] == head
    assert receipt["contentVersion"] == manifest["contentVersion"]
    assert receipt["manifestSha256"] == hashlib.sha256(expected_manifest).hexdigest()
    assert receipt["verifiedRuntimeHashes"] == 11243
    result.update({
        "reviewedSnapshot": SNAPSHOT,
        "scope": "Five existing first Notes bullets; no new cards or quiz metadata",
        "contentVersion": manifest["contentVersion"],
        "helperSource": "b201-publication-effective.py; reused delivery functions only, not its batch-ledger main",
        "helperSha256": hashlib.sha256((FILES / "b201-publication-effective.py").read_bytes()).hexdigest(),
    })
    path = OUTPUT / ("partner-notes-verified-" + head[:12] + ".json")
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
