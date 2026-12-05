"""Commit only the hash-verified author candidate; do not publish it."""
import hashlib
import json
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
capture_path = F / "b201-author-draft-author-checked.json"
capture = json.loads(capture_path.read_bytes())
key = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
email = "stop-cran@list.ru"
config = ["-c", "core.autocrlf=false", "-c", "core.longpaths=true",
          "-c", "user.name=stop-cran", "-c", f"user.email={email}",
          "-c", f"user.signingkey={key}"]


def git(*args):
    return subprocess.check_output(["git", *config, *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == capture["baseCommit"]
assert git("rev-parse", "origin/main").decode().strip() == capture["baseCommit"]
assert not git("diff", "--cached", "--name-only").strip()
assert len(capture["files"]) == 35
for name, digest in capture["files"].items():
    assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
assert capture["contentVersion"] == "41929426ecf19223"
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"]).decode().strip() == "stop-cran"
registered = json.loads(subprocess.check_output(["gh", "api", "users/stop-cran/gpg_keys"]))
matching = [row for row in registered
            if row["key_id"] == key[-16:] and any(item["email"] == email for item in row["emails"])]
assert len(matching) == 1 and matching[0]["can_sign"]
subprocess.run(["python", "-B", "-X", "utf8", "tools\\audit_n1_batch.py", "--batch", "201"],
               cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
paths = [name.replace("/", "\\") for name in capture["files"]]
git("add", "--", *paths)
git("-c", "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol",
    "diff", "--cached", "--check")
staged = set(git("diff", "--cached", "--name-only", "-z").decode("utf-8").split("\0")) - {""}
assert staged == set(capture["files"])
git("commit", "-S", "-m", "Author final Joyo N1 batch 201",
    "-m", "Add five source-backed kanji and eight support words, preserving reused identities and complete reading dispositions. Keep this signed local candidate unpublished until serial blind facet review and reconciliation.",
    "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>")
head, signature, signing_key, committer = git(
    "log", "-1", "--format=%H%n%G?%n%GK%n%ce").decode().strip().splitlines()
assert signature == "G" and signing_key == key[-16:] and committer == email
assert not git("status", "--porcelain").strip()
assert git("rev-parse", "HEAD^").decode().strip() == capture["baseCommit"]
for name, digest in capture["files"].items():
    assert hashlib.sha256(git("show", head + ":" + name)).hexdigest() == digest, name
receipt = {
    "snapshot": head, "baseCommit": capture["baseCommit"],
    "contentVersion": capture["contentVersion"], "signature": signature,
    "signingKey": signing_key, "committer": committer, "gitHubAccount": "stop-cran",
    "registeredSigningIdentityMatched": True, "verifiedRawChangedPaths": 35,
    "captureSha256": hashlib.sha256(capture_path.read_bytes()).hexdigest(),
    "clean": True, "published": False,
    "limits": "Local signed review candidate. Independent reviews, exact committed package checks and public signature/CI/delivery verification remain separate.",
}
out = F / "b201-candidate-commit.json"
assert not out.exists()
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(receipt, ensure_ascii=False))
