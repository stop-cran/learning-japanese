"""Publish a review-closed B204 and verify each immutable content/receipt commit."""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path.cwd()
FILES = Path(__file__).parent
REPO = "stop-cran/learning-japanese"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
LEDGER = "docs/n1-sources/batch-204-progress.json"
CLOSURE = "docs/n1-reviews/batch-204-closure"
PUB = "docs/n1-reviews/batch-204-publication"


def read(*args):
    return subprocess.check_output(args, cwd=ROOT).decode("utf-8").strip()


def run(*args):
    if args[0] == "git":
        args = ("git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", *args[1:])
    subprocess.run(args, cwd=ROOT, check=True)


def git(*args):
    return read("git", "-c", "core.longpaths=true", *args)


def gh(*args):
    return read("gh", *args)


def remote():
    return git("ls-remote", "origin", "refs/heads/main").split()[0]


def tool(name, *args):
    run(sys.executable, "-B", "-X", "utf8", name, *args)



def check_staged():
    inventory = json.loads((ROOT / CLOSURE / "capture-inventory.json").read_bytes())
    paths = subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "diff", "--cached", "--name-only", "-z"],
        cwd=ROOT).decode("utf-8").strip("\0").split("\0")
    authored = []
    checked = 0
    for path in paths:
        relative = path.removeprefix(CLOSURE + "/")
        if path.startswith(CLOSURE + "/") and relative in inventory["files"]:
            payload = subprocess.check_output(
                ["git", "-c", "core.longpaths=true", "show", ":" + path], cwd=ROOT)
            assert hashlib.sha256(payload).hexdigest() == inventory["files"][relative]["sha256"], path
            checked += 1
        else:
            authored.append(path)
    if authored:
        run("git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check", "--", *authored)
    print(json.dumps({"capturedFilesStagedByteExact": checked,
                      "authoredPathsWhitespaceChecked": len(authored)}))


def sign(message):
    run("git", "-c", "gc.auto=0", "-c", "user.signingkey=" + KEY, "commit", "--quiet", "-S",
        "-m", message, "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>")
    run("git", "verify-commit", "HEAD")


def verify(commit):
    assert git("rev-parse", "HEAD") == commit and not git("status", "--porcelain")
    signature = json.loads(gh("api", f"repos/{REPO}/commits/{commit}", "--jq", ".commit.verification | {verified,reason}"))
    assert signature == {"verified": True, "reason": "valid"}, signature
    from b188_ci_run import discover_ci
    discovery = discover_ci(gh, REPO, commit)
    runid = str(discovery["run"]["id"])
    discovery_path = FILES / ("b204-ci-discovery-" + commit[:12] + ".json")
    if discovery_path.exists():
        prior = json.loads(discovery_path.read_bytes())
        assert prior["commit"] == commit and prior["run"]["id"] == discovery["run"]["id"]
    else:
        discovery_path.write_text(json.dumps(discovery, indent=2) + "\n",
                                  "utf-8", newline="\n")
    run("gh", "run", "watch", runid, "--repo", REPO, "--exit-status", "--interval", "15", "--compact")
    out = FILES / ("b204-zip-" + commit[:12])
    assert not out.exists(), "Existing ZIP attempt: inspect before retrying"
    tool("tools/verify_legacy_zip.py", commit, str(out), "--repo", REPO)
    ci_out = FILES / ("b204-ci-" + commit[:12])
    assert not ci_out.exists(), "Existing CI receipt attempt: inspect before retrying"
    run("gh", "run", "download", runid, "--repo", REPO,
        "--name", "publication-receipt-" + commit, "--dir", str(ci_out))
    ci_receipt = ci_out / "publication-receipt.json"
    published = json.loads(ci_receipt.read_bytes())
    local = json.loads((out / "receipt.json").read_bytes())
    for key in ("commit", "contentVersion", "manifestSha256", "verifiedRuntimeHashes",
                "zipFiles", "retainedBytes", "inflatedBytes", "manifestEqual",
                "zipNamesEqualExportedTree", "allPublishingBudgetsPassed",
                "contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed",
                "legacyZipWithinOldClientLimits", "legacyZipWarnings"):
        assert published[key] == local[key], key
    packages = published["packages"]
    assert packages["commit"] == commit and packages["tag"] == "content-" + commit
    assert packages["status"] in {"published-verified", "already-published-verified"}
    assert packages["verifiedAfterUpload"] and packages["verifiedPublicDownload"]
    result = {"commit": commit, "runId": runid, "receipt": str(ci_receipt),
              "localZipReceipt": str(out / "receipt.json"), "releaseUrl": packages["releaseUrl"]}
    (FILES / ("b204-verified-" + commit[:12] + ".json")).write_text(json.dumps(result, indent=2) + "\n", "utf-8")
    return result



def check_registered_key(head):
    keys = json.loads(gh("api", "users/stop-cran/gpg_keys"))
    registered = [item for item in keys if item["key_id"] == KEY[-16:]]
    assert len(registered) == 1 and registered[0]["can_sign"]
    emails = [item for item in registered[0]["emails"]
              if item["email"] == "stop-cran@list.ru" and item["verified"]]
    assert len(emails) == 1, "Committer identity is not verified on the registered key"
    record = {"head": head, "account": "stop-cran", "registeredKeyId": KEY[-16:],
              "committerEmail": "stop-cran@list.ru", "emailVerified": True}
    path = FILES / ("b204-registered-key-" + head[:12] + ".json")
    if path.exists():
        assert json.loads(path.read_bytes()) == record
    else:
        path.write_text(json.dumps(record, indent=2) + "\n", "utf-8")


def check_outgoing(base, head):
    check_registered_key(head)
    commits = git("rev-list", "--reverse", base + ".." + head).splitlines()
    assert commits and commits[-1] == head
    rows = []
    for commit in commits:
        identity = git("show", "-s",
                       "--format=%H%x00%G?%x00%GF%x00%an%x00%ae%x00%cn%x00%ce",
                       commit).split("\0")
        expected = [commit, "G", KEY, "stop-cran", "stop-cran@list.ru",
                    "stop-cran", "stop-cran@list.ru"]
        assert identity == expected, ("Outgoing identity mismatch", commit, identity)
        run("git", "verify-commit", commit)
        rows.append({"commit": commit, "signature": identity[1], "key": identity[2],
                     "authorEmail": identity[4], "committerEmail": identity[6]})
    record = {"base": base, "head": head, "commits": rows,
              "limits": "Local signature/identity gate, not GitHub verification."}
    path = FILES / ("b204-outgoing-" + head[:12] + ".json")
    if path.exists():
        assert json.loads(path.read_bytes()) == record
    else:
        path.write_text(json.dumps(record, indent=2) + "\n", "utf-8")
    return commits


def verify_github_identities(commits, head):
    rows = []
    for commit in commits:
        data = json.loads(gh("api", f"repos/{REPO}/commits/{commit}"))
        assert data["sha"] == commit
        signature = data["commit"]["verification"]
        assert signature["verified"] and signature["reason"] == "valid", commit
        assert data["author"]["login"] == data["committer"]["login"] == "stop-cran", commit
        assert data["commit"]["author"]["email"] == "stop-cran@list.ru", commit
        assert data["commit"]["committer"]["email"] == "stop-cran@list.ru", commit
        rows.append({"commit": commit, "verified": True, "reason": "valid",
                     "authorLogin": "stop-cran", "committerLogin": "stop-cran"})
    path = FILES / ("b204-github-identities-" + head[:12] + ".json")
    record = {"head": head, "commits": rows}
    if path.exists():
        assert json.loads(path.read_bytes()) == record
    else:
        path.write_text(json.dumps(record, indent=2) + "\n", "utf-8")


def release(base):
    head = git("rev-parse", "HEAD")
    assert not git("status", "--porcelain") and remote() == base
    run("git", "merge-base", "--is-ancestor", base, head)
    outgoing = check_outgoing(base, head)
    run("git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential",
        "push", "--quiet", "origin", "HEAD:main")
    assert remote() == head
    (FILES / ("b204-pushed-" + head[:12] + ".json")).write_text(
        json.dumps({"commit": head, "base": base, "verificationPending": True}, indent=2) + "\n", "utf-8")
    verify_github_identities(outgoing, head)
    return verify(head)


def main(stage):
    os.environ["GH_TOKEN"] = read("gh", "auth", "token", "--user", "stop-cran")
    assert gh("api", "user", "--jq", ".login") == "stop-cran"
    os.environ.update(GIT_AUTHOR_NAME="stop-cran", GIT_AUTHOR_EMAIL="stop-cran@list.ru",
                      GIT_COMMITTER_NAME="stop-cran", GIT_COMMITTER_EMAIL="stop-cran@list.ru")
    ledger = json.loads((ROOT / LEDGER).read_bytes())
    if stage == "verify":
        print(json.dumps(verify(git("rev-parse", "HEAD"))))
        return
    if stage == "content":
        assert ledger["status"] == "review closed; publication pending" and not ledger["runtimePublished"]
        assert remote() == ledger["baseCommit"]
        integration = ledger["postReviewIntegration"]
        assert integration["upstream"] == ledger["baseCommit"]
        if integration["merged"]:
            assert git("rev-parse", "HEAD") == ledger["integratedSnapshot"]
            assert git("rev-parse", "HEAD^1") == integration.get("previousHead", ledger["reviewedSnapshot"])
            run("git", "merge-base", "--is-ancestor", ledger["reviewedSnapshot"],
                git("rev-parse", "HEAD^1"))
            assert git("rev-parse", "HEAD^2") == ledger["baseCommit"]
        else:
            assert git("rev-parse", "HEAD") == ledger["integratedSnapshot"]
            preserved = json.loads((ROOT / CLOSURE / "author/b204-integration-evidence.json").read_bytes())["reviewedPaths"]
            assert not git("diff", "--name-only", ledger["reviewedSnapshot"], "HEAD", "--", *preserved)
        run("git", "-c", "core.safecrlf=false", "add", "--", LEDGER, CLOSURE)
        check_staged()
        provenance = json.loads((ROOT / CLOSURE / "provenance.json").read_bytes())
        expected = [(row["report"], row["sha256"]) for row in provenance["reports"]]
        expected.append(("reconciliation.md", provenance["reconciliationSha256"]))
        for path, digest in expected:
            data = subprocess.check_output(["git", "show", ":" + CLOSURE + "/" + path], cwd=ROOT)
            assert hashlib.sha256(data).hexdigest() == digest, path
        sign("Close independent reviews for N1 kanji batch 204")
        receipt = release(ledger["baseCommit"])
        tool("tools/n1_record_publication.py", "--batch", "204", "--commit", receipt["commit"],
             "--run-id", receipt["runId"], "--zip-receipt", receipt["receipt"], "--review-identity",
             provenance["reviewIdentity"])
    elif stage == "receipt":
        assert ledger["runtimePublished"]
        base = ledger["publication"]["commit"]
        receipt_parent = git("rev-parse", "HEAD")
        assert receipt_parent == remote(), "Integrate live main before the receipt commit"
        run("git", "merge-base", "--is-ancestor", base, receipt_parent)
        preserved = json.loads((ROOT / CLOSURE / "author/b204-integration-evidence.json").read_bytes())["reviewedPaths"]
        assert not git("diff", "--name-only", ledger["reviewedSnapshot"], receipt_parent, "--", *preserved)
        parent_manifest = subprocess.check_output(["git", "show", receipt_parent + ":manifest.json"], cwd=ROOT)
        run("git", "-c", "core.safecrlf=false", "add", "--", PUB, LEDGER)
        check_staged()
        sign("Record verified B204 content CI and archive receipt")
        receipt = release(receipt_parent)
        current = json.loads(Path(receipt["receipt"]).read_bytes())
        assert current["manifestSha256"] == hashlib.sha256(parent_manifest).hexdigest()
        assert current["contentVersion"] == json.loads(parent_manifest)["contentVersion"]
        assert not git("diff", "--name-only", receipt_parent, receipt["commit"], "--", "manifest.json", *preserved)
        index = json.loads((ROOT / "docs/n1-sources/source-index.json").read_bytes())
        pending = [row for row in index if row["statusAtFreeze"] == "pending"]
        delivered = [row for row in pending if (ROOT / row["article"]).is_file()]
        assert len(delivered) == ledger["accounting"]["publishedPendingRecordsWithCards"]
        assert len(pending) - len(delivered) == ledger["accounting"]["undelivered"]
        print(json.dumps({"receiptCommit": receipt["commit"], "runId": receipt["runId"],
                          "receiptParent": receipt_parent, "originalContentCommit": base,
                          "delivered": len(delivered), "remaining": len(pending) - len(delivered)}))
    else:
        raise ValueError(stage)


if __name__ == "__main__":
    main(sys.argv[1])
