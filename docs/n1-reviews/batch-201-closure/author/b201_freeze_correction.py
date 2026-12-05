"""Sign the corrected B201 candidate locally, with no publication."""
import hashlib
import json
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
PARENT = "39c357fdff8467546d66eb18c2460b8c25e2408a"
BASE = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
EMAIL = "stop-cran@list.ru"
config = ["-c", "core.autocrlf=false", "-c", "core.longpaths=true",
          "-c", "user.name=stop-cran", "-c", f"user.email={EMAIL}",
          "-c", f"user.signingkey={KEY}"]
capture_path = F / "b201-author-draft-review-author-checked.json"
capture = json.loads(capture_path.read_bytes())
sha = lambda data: hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *config, *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == PARENT
assert git("rev-parse", "origin/main").decode().strip() == capture["baseCommit"] == BASE
assert not git("diff", "--cached", "--name-only").strip()
assert not git("ls-files", "-o", "--exclude-standard").strip()
assert len(capture["files"]) == 35 and capture["contentVersion"] == "53b2f55f4b9cc825"
for name, digest in capture["files"].items():
    assert sha((ROOT / name).read_bytes()) == digest, name
expected = {
    *(f"kanji/{char}.md" for char in "騰髄魂麗麻"),
    *(f"words/{word}.md" for word in ("霊魂", "魂", "沸騰")),
    *(f"docs/n1-sources/batch-201-{suffix}" for suffix in
      ("progress.json", "external-evidence.json", "jmdict-selection.json", "jmdict.xml")),
    "manifest.json",
}
assert set(git("diff", "--name-only", "-z").decode("utf-8").split("\0")) - {""} == expected
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"]).decode().strip() == "stop-cran"
registered = json.loads(subprocess.check_output(["gh", "api", "users/stop-cran/gpg_keys"]))
match, = [r for r in registered if r["key_id"] == KEY[-16:]
          and any(e["email"] == EMAIL for e in r["emails"])]
assert match["can_sign"]
git("add", "--", *(name.replace("/", "\\") for name in sorted(expected)))
git("-c", "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol",
    "diff", "--cached", "--check")
assert set(git("diff", "--cached", "--name-only", "-z").decode("utf-8").split("\0")) - {""} == expected
git("commit", "-S", "-m", "Reconcile B201 source, quiz and clarity findings",
    "-m", "Add six direct guards, replace ambiguous soul choices and clarify recognition guidance. Preserve exact initial evidence, recovery disclosures and corrected-input checks; keep the candidate local pending original-reviewer confirmation.",
    "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>")
head, signature, key, email = git("log", "-1", "--format=%H%n%G?%n%GK%n%ce").decode().strip().splitlines()
assert signature == "G" and key == KEY[-16:] and email == EMAIL
assert git("rev-parse", "HEAD^").decode().strip() == PARENT
assert not git("status", "--porcelain").strip()
for name, digest in capture["files"].items():
    assert sha(git("show", head + ":" + name)) == digest, name
receipt = {
    "snapshot": head, "parent": PARENT, "baseCommit": BASE,
    "contentVersion": capture["contentVersion"], "signature": signature,
    "signingKey": key, "committer": email, "gitHubAccount": "stop-cran",
    "registeredSigningIdentityMatched": True, "verifiedRawChangedPaths": 35,
    "correctionPaths": len(expected), "captureSha256": sha(capture_path.read_bytes()),
    "authorEvidenceSha256": sha((F / "b201-review-author-evidence.json").read_bytes()),
    "clean": True, "published": False,
    "limits": "Local signed corrected candidate. Independent confirmations and public signatures/CI/delivery remain pending.",
}
out = F / "b201-corrected-candidate-commit.json"
assert not out.exists()
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(receipt, ensure_ascii=False))
