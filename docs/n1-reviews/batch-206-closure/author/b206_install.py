"""Install exactly the sealed B206 draft in the isolated unpublished worktree."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
PREP, DRAFT, LOGS = F / "b206-prepared-v1", F / "b206-draft-v1", F / "b206-install-gates-v1"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not LOGS.exists()
receipt = json.loads((PREP / "receipt.json").read_bytes())
assert receipt["baseCommit"] == BASE and len(receipt["draftFiles"]) == 17
before = json.loads(subprocess.check_output(["git", "show", BASE + ":manifest.json"]))
for name, digest in receipt["draftFiles"].items():
    assert sha((DRAFT / name).read_bytes()) == digest, name
    destination = ROOT / name
    if name in before["files"]:
        old = subprocess.check_output(["git", "show", BASE + ":" + name])
        assert destination.read_bytes().replace(b"\r\n", b"\n") == old.replace(b"\r\n", b"\n"), name
    else:
        assert not destination.exists(), name
for name in receipt["draftFiles"]:
    (ROOT / name).write_bytes((DRAFT / name).read_bytes())
LOGS.mkdir()
for script in ("validate.py", "build_manifest.py"):
    with (LOGS / (script + ".txt")).open("wb") as stream:
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / script)],
                                cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
    lines = (LOGS / (script + ".txt")).read_text("utf-8").splitlines()
    print(script, "exit=" + str(result.returncode), "\n" + "\n".join(lines[-5:]), flush=True)
    assert result.returncode == 0, script
after = json.loads((ROOT / "manifest.json").read_bytes())
added = set(after["files"]) - set(before["files"])
modified = {name for name in before["files"] if before["files"][name] != after["files"][name]}
assert len(added) == 14 and not (set(before["files"]) - set(after["files"]))
assert modified == {"kanji/春.md", "kanji/壮.md", "words/うれしい.md"}
record = {"runtimeAdditions": sorted(added), "changedExisting": sorted(modified),
          "contentVersion": after["contentVersion"], "published": False,
          "preparationReceiptSha256": sha((PREP / "receipt.json").read_bytes())}
(LOGS / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                  "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False))
