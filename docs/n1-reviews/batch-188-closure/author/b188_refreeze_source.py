"""Preserve the rejected packet and sign only the corrected baseline-lint accounting."""
import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
freeze_path = files / "b188-correction-freeze.json"
freeze = json.loads(freeze_path.read_bytes())
old = freeze["candidate"]
name = "docs/n1-sources/batch-188-progress.json"


def git(*args):
    return subprocess.check_output([
        "git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
        "-c", "core.autocrlf=false", *args])


assert git("rev-parse", "HEAD").decode().strip() == old
assert git("diff", "--name-only").decode().splitlines() == [name]
assert not git("diff", "--cached", "--name-only").strip()
assert not git("ls-files", "--others", "--exclude-standard").strip()
before = json.loads(git("show", old + ":" + name))
after = json.loads((root / name).read_bytes())
before["sources"]["reuseDecisions"]["legacyLintBoundary"] = (
    after["sources"]["reuseDecisions"]["legacyLintBoundary"])
assert before == after
proof = json.loads((files / "b188-local-proofs.json").read_bytes())["preExistingLint"]
assert {k: len(v) for k, v in proof["base"].items()} == {"errors": 5, "warnings": 72}
assert {k: len(v) for k, v in proof["draft"].items()} == {"errors": 5, "warnings": 69}
assert proof["base"]["errors"] == proof["draft"]["errors"]
assert set(proof["base"]["warnings"]) - set(proof["draft"]["warnings"]) == {
    f"kanji/{ch}.md: no Metadata: line" for ch in ("店", "行", "足")}
assert not set(proof["draft"]["warnings"]) - set(proof["base"]["warnings"])
packet = Path(json.loads((files / "b188-panel-state.json").read_bytes())["packet"])
inventory = json.loads((packet / "inventory.json").read_bytes())
for filename, row in inventory.items():
    assert hashlib.sha256((packet / filename).read_bytes()).hexdigest() == row["sha256"]
partial = sorted(path for path in packet.iterdir()
                 if path.is_file() and path.name.startswith("confirm-"))
assert partial and not (packet / "confirmation-inventory.json").exists()
archive = files / "b188-review-evidence" / "confirmation-packet-first-failure"
archive.mkdir(exist_ok=False)
captured = {}
for path in partial:
    assert path.name not in inventory
    captured[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    shutil.move(path, archive / path.name)
(archive / "failure.json").write_text(json.dumps({
    "snapshot": old, "files": captured,
    "failure": "Packaging assertion expected five errors/69 warnings at base; actual proof has five/72. No confirmation reviewer launched.",
    "correction": "Base72, retained69, three new verified alias warnings; raw combined72.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
backup = files / "b188-correction-freeze-before-lint-precision.json"
assert not backup.exists()
backup.write_bytes(freeze_path.read_bytes())
git("diff", "--check")
git("add", "--", name)
expected = hashlib.sha256((root / name).read_bytes()).hexdigest()
assert hashlib.sha256(git("show", ":" + name)).hexdigest() == expected
identity = {
    "GIT_AUTHOR_NAME": "Roman Konstantinovskiy", "GIT_AUTHOR_EMAIL": "stop-cran@list.ru",
    "GIT_COMMITTER_NAME": "Roman Konstantinovskiy", "GIT_COMMITTER_EMAIL": "stop-cran@list.ru",
}
subprocess.run([
    "git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
    "-c", "user.name=Roman Konstantinovskiy", "-c", "user.email=stop-cran@list.ru",
    "-c", "user.signingkey=D4C9A275A218AF747B787AFA9D94B9D311BD26A7",
    "-c", "commit.gpgsign=true", "commit",
    "-m", "Clarify N1 batch 188 baseline lint accounting",
    "-m", "Distinguish 72 exact-base warnings from 69 remaining inherited warnings and three new verified alias diagnostics. Runtime blobs are unchanged; preserve the original report and rejected packaging attempt.",
    "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>",
], check=True, env={**os.environ, **identity})
head = git("rev-parse", "HEAD").decode().strip()
assert git("diff", "--name-only", old, head).decode().splitlines() == [name]
assert not git("status", "--porcelain").strip()
signature = git("log", "-1", "--format=%H%n%G?%n%GK%n%an <%ae>%n%cn <%ce>").decode().splitlines()
assert signature[1] in ("G", "U") and signature[2] == "9D94B9D311BD26A7"
assert signature[3:] == ["Roman Konstantinovskiy <stop-cran@list.ru>"] * 2
freeze["paths"][name] = expected
assert set(git("diff", "--name-only", freeze["initial"], head).decode().splitlines()) == set(freeze["paths"])
for path, digest in freeze["paths"].items():
    assert hashlib.sha256(git("show", head + ":" + path)).hexdigest() == digest
freeze.update(candidate=head, priorCandidate=old, sourcePrecisionCommit=head,
              signature=signature[1:], sourcePrecisionRuntimeChanges=0)
freeze_path.write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + "\n",
                       "utf-8", newline="\n")
print(json.dumps({"candidate": head, "preservedPartialPacketFiles": len(captured),
                  "verifiedCombinedPaths": len(freeze["paths"]), "runtimeChanges": 0,
                  "published": False}))
