"""Verify and sign only the exact B190 correction tree, without publishing."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = 'af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33'
ledger = json.loads((root / "docs/n1-sources/batch-190-progress.json").read_bytes())


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "-c", "core.autocrlf=false", "-c", "core.whitespace=cr-at-eol", *args])


assert git("rev-parse", "HEAD").decode().strip() == initial
assert not git("diff", "--cached", "--name-only").strip()
assert not git("ls-files", "--others", "--exclude-standard").strip()
expected = {"kanji/藩.md", "manifest.json", "docs/n1-sources/batch-190-progress.json"}
assert set(git("diff", "--name-only").decode().splitlines()) == expected
git("diff", "--check")
binding = {}
for name in sorted(expected):
    path = root / name
    binding[name] = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None
git("add", "--", *sorted(expected))
assert set(git("diff", "--cached", "--name-only").decode().splitlines()) == expected
for name, digest in binding.items():
    if digest is None:
        assert not git("ls-files", "--", name).strip()
    else:
        assert hashlib.sha256(git("show", ":" + name)).hexdigest() == digest, name
identity = {
    "GIT_AUTHOR_NAME": "Roman Konstantinovskiy", "GIT_AUTHOR_EMAIL": "stop-cran@list.ru",
    "GIT_COMMITTER_NAME": "Roman Konstantinovskiy", "GIT_COMMITTER_EMAIL": "stop-cran@list.ru",
}
subprocess.run([
    "git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
    "-c", "user.name=Roman Konstantinovskiy", "-c", "user.email=stop-cran@list.ru",
    "-c", "user.signingkey=D4C9A275A218AF747B787AFA9D94B9D311BD26A7",
    "-c", "commit.gpgsign=true", "commit",
    "-m", "Align remaining N1 B190 origin note",
    "-m", "Remove the remaining unsupported chronology implication identified by the complete serial correctness replay. Preserve all selector inputs and other learner bytes. Original-reviewer confirmation remains pending.",
    "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>",
], check=True, env={**os.environ, **identity})
head = git("rev-parse", "HEAD").decode().strip()
assert git("rev-parse", "HEAD^").decode().strip() == initial
assert not git("status", "--porcelain").strip()
for name, digest in binding.items():
    if digest is None:
        assert not git("ls-tree", "--name-only", head, "--", name).strip()
    else:
        assert hashlib.sha256(git("show", head + ":" + name)).hexdigest() == digest, name
signature = git("log", "-1", "--format=%H%n%G?%n%GK%n%an <%ae>%n%cn <%ce>").decode().splitlines()
assert signature[1] in ("G", "U") and signature[2] == "9D94B9D311BD26A7", signature
assert signature[3:] == ["Roman Konstantinovskiy <stop-cran@list.ru>"] * 2
record = {"initial": initial, "candidate": head, "paths": binding,
          "signature": signature[1:],
          "limits": "Signed local correction checkpoint only; no push, independent acceptance or delivery claim."}
(files / "b190-residual-freeze.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"candidate": head, "verifiedPaths": len(binding), "published": False}))
