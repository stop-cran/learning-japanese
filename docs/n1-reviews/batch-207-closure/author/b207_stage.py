"""Stage only the B207 candidate and verify exact index bytes before signing."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", "-c",
                                    "core.quotepath=false", *args], cwd=ROOT)


sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
inventory = json.loads((F / "b207-draft-v4" / "inventory.json").read_bytes())
assert len(inventory) == 23
sources = sorted(p.relative_to(ROOT).as_posix()
                 for p in (ROOT / "docs" / "n1-sources").glob("batch-207-*"))
assert len(sources) == 6
expected = sorted([*inventory, *sources, ".gitattributes"])
assert len(expected) == len(set(expected)) == 30
already_staged = set(git("diff", "--cached", "--name-only", "-z").decode().rstrip("\0").split("\0")) - {""}
assert already_staged <= set(expected)
modified = set(git("diff", "HEAD", "--name-only", "-z").decode().rstrip("\0").split("\0"))
untracked = set(git("ls-files", "--others", "--exclude-standard", "-z").decode().rstrip("\0").split("\0"))
assert (modified | untracked) - {""} == set(expected)
subprocess.run(["git", "-c", "core.longpaths=true", "add", "--", *expected], cwd=ROOT, check=True)
water = "kanji/水.md"
assert git("show", BASE + ":" + water).count(b"\r\n") == 47
subprocess.run(["git", "add", "--renormalize", "--", water], cwd=ROOT, check=True)
staged = git("diff", "--cached", "--name-only", "-z").decode().rstrip("\0").split("\0")
assert set(staged) == set(expected)
bindings = {}
for name in expected:
    raw = git("show", ":" + name)
    local = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    assert raw == local, name
    if name in inventory:
        assert sha(raw) == inventory[name]["sha256"], name
        assert raw == (F / "b207-draft-v4" / name).read_bytes(), name
    bindings[name] = {"sha256": sha(raw), "bytes": len(raw)}
subprocess.run(["git", "diff", "--cached", "--check"], cwd=ROOT, check=True)
out = F / "b207-staged-verification.json"
assert not out.exists()
out.write_text(json.dumps({"base": BASE, "contentVersion": "494c5621c64b6a0a",
                           "exactExpectedPaths": len(expected), "indexBlobsMatchSealedLF": True,
                           "explicitIndexNormalization": {
                               "path": water, "baseCrLfLines": 47,
                               "initialIndexCrLfLines": 48,
                               "cause": "core.autocrlf=true preserves an already-CRLF base blob on ordinary add.",
                               "action": "git add --renormalize -- kanji/水.md",
                               "result": "Exact sealed LF bytes; working-tree text and normalized runtime hash unchanged.",
                           },
                           "bindings": bindings}, ensure_ascii=False, indent=2) + "\n",
               "utf-8", newline="\n")
print(json.dumps({"stagedPaths": len(expected), "runtimeSnapshotFiles": len(inventory),
                  "indexBlobsMatchSealedLF": True}))
