"""Install only the hash-verified private revision into the isolated worktree."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
DRAFT, RESEARCH = F / "b204-draft-v2", F / "b204-research-v2"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
receipt = json.loads((RESEARCH / "preparation-receipt.json").read_bytes())
selection = json.loads((RESEARCH / "author-selection.json").read_bytes())
assert receipt["baseCommit"] == selection["baseCommit"] == BASE
assert receipt["members"] == selection["members"] == list("佑倖倭偲匡叡只")
assert len(receipt["draftFiles"]) == 21
assert "words/叡知.md" in receipt["draftFiles"]
assert "words/比叡山.md" not in receipt["draftFiles"]
manifest = json.loads((ROOT / "manifest.json").read_bytes())
for name, digest in receipt["draftFiles"].items():
    parts = name.split("/")
    assert len(parts) == 2 and parts[0] in ("kanji", "words", "strokes")
    source, target = DRAFT.joinpath(*parts), ROOT.joinpath(*parts)
    assert name not in manifest["files"] and not target.exists(), name
    assert hashlib.sha256(source.read_bytes()).hexdigest() == digest, name
for name in receipt["draftFiles"]:
    parts = name.split("/")
    shutil.copyfile(DRAFT.joinpath(*parts), ROOT.joinpath(*parts))
out = F / "b204-local-install.json"
assert not out.exists()
out.write_text(json.dumps({
    "baseCommit": BASE, "draftRevision": 2, "installed": receipt["draftFiles"],
    "published": False, "independentReviewAccepted": False,
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"installedRuntimeDraftFiles": 21, "published": False}))
