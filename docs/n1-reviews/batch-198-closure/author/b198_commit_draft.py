"""Commit only the captured B198 candidate, without publishing it."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
capture = json.loads((files / "b198-author-draft-author-round-1.json").read_bytes())
sha = lambda data: hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=root)


assert git("rev-parse", "HEAD").decode().strip() == capture["baseCommit"]
assert not git("diff", "--cached", "--name-only").strip(), "Unexpected staged changes"
paths = git("ls-files", "-m", "-o", "--exclude-standard").decode("utf-8").splitlines()
assert len(paths) == len(set(paths)) == 54 and set(paths) == set(capture["files"])
assert not {"words/絞る.md", "words/搾る.md"} & set(paths)
for name in paths:
    assert sha((root / name).read_bytes()) == capture["files"][name], name
git("-c", "core.autocrlf=false", "add", "--", *paths)
assert set(git("diff", "--cached", "--name-only").decode("utf-8").splitlines()) == set(paths)
git("-c", "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol",
    "diff", "--cached", "--check")
environment = {**os.environ,
               "GIT_AUTHOR_NAME": "stop-cran", "GIT_AUTHOR_EMAIL": "stop-cran@list.ru",
               "GIT_COMMITTER_NAME": "stop-cran", "GIT_COMMITTER_EMAIL": "stop-cran@list.ru"}
subprocess.run(
    ["git", "-c", "core.longpaths=true", "-c", "user.name=stop-cran",
     "-c", "user.email=stop-cran@list.ru",
     "-c", "user.signingkey=D4C9A275A218AF747B787AFA9D94B9D311BD26A7",
     "commit", "-S", "-m",
     "Draft N1 batch 198 for independent review\n\n"
     "Add ten source-backed kanji, thirteen supporting word cards and bounded "
     "reuse passages. Preserve frozen reading dispositions and exact source evidence. "
     "This local candidate is not yet approved for publication.\n\n"
     "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"],
    cwd=root, env=environment, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
snapshot = git("rev-parse", "HEAD").decode().strip()
assert git("rev-parse", "HEAD^").decode().strip() == capture["baseCommit"]
assert not git("status", "--porcelain").strip()
signature = git("log", "-1", "--format=%H %G? %GK %ce").decode().strip()
assert signature == snapshot + " G 9D94B9D311BD26A7 stop-cran@list.ru", signature
for name, digest in capture["files"].items():
    assert sha(git("show", snapshot + ":" + name)) == digest, name
record = {
    "snapshot": snapshot, "baseCommit": capture["baseCommit"],
    "contentVersion": capture["contentVersion"], "localSignature": signature,
    "capturedCommittedFiles": len(paths), "publication": False,
    "limits": "Local signed recoverability checkpoint, not independent review or public delivery."
}
out = files / ("b198-local-draft-" + snapshot[:12] + ".json")
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
