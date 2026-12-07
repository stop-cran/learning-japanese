"""Stage the exact B208 candidate without renormalizing unrelated inherited blobs."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", "-c",
                                    "core.quotepath=false", *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
inventory = json.loads((F / "b208-draft-v4" / "inventory.json").read_bytes())
runtime = sorted(n for n in inventory if n.startswith(("kanji/", "words/", "strokes/")))
assert len(runtime) == 25
sources = sorted(p.relative_to(ROOT).as_posix()
                 for p in (ROOT / "docs" / "n1-sources").glob("batch-208-*"))
assert len(sources) == 6
expected = sorted([*runtime, *sources, "manifest.json"])
assert len(expected) == len(set(expected)) == 32
already_staged = set(git("diff", "--cached", "--name-only", "-z").decode().split("\0")) - {""}
assert already_staged <= set(expected)
modified = set(git("diff", "HEAD", "--name-only", "-z").decode().split("\0"))
untracked = set(git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0"))
assert (modified | untracked) - {""} == set(expected)
scores = json.loads((F / "b208-document-final.json").read_bytes())
assert all(row["targetMet"] for row in scores["articles"])
reverse = json.loads((F / "b208-reverse-word-screen.json").read_bytes())
assert reverse["potentialRetainedTargets"] == []
manifest = json.loads((ROOT / "manifest.json").read_bytes())
assert manifest["contentVersion"] == scores["contentVersion"] == reverse["contentVersion"] == "8d4d521d814c8152"
rare = {}
for name in runtime:
    if not name.endswith(".md"):
        continue
    text = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    points = sorted({ord(c) for c in text if
                     0x2E80 <= ord(c) <= 0x2FDF or 0x3400 <= ord(c) <= 0x4DBF or
                     0xF900 <= ord(c) <= 0xFAFF or 0x20000 <= ord(c) <= 0x2FFFF})
    if points:
        rare[name] = [f"U+{point:04X}" for point in points]
assert not rare, rare
subprocess.run(["git", "-c", "core.longpaths=true", "add", "--", *expected],
               cwd=ROOT, check=True)
assert set(git("diff", "--cached", "--name-only", "-z").decode().split("\0")) - {""} == set(expected)
bindings = {}
for name in expected:
    raw = git("show", ":" + name)
    local = ROOT.joinpath(*name.split("/")).read_bytes()
    canonical = raw.replace(b"\r\n", b"\n")
    assert canonical == local.replace(b"\r\n", b"\n"), name
    if name in runtime or name == "manifest.json":
        assert sha(canonical) == inventory[name]["sha256"], name
        assert canonical == (F / "b208-draft-v4").joinpath(*name.split("/")).read_bytes()
    bindings[name] = {"sha256": sha(raw), "canonicalSha256": sha(canonical),
                      "bytes": len(raw), "crlfLines": raw.count(b"\r\n")}
subprocess.run(["git", "diff", "--cached", "--check"], cwd=ROOT, check=True)
record = {
    "base": BASE, "contentVersion": manifest["contentVersion"],
    "exactExpectedPaths": len(expected), "runtimePaths": len(runtime),
    "indexCanonicalBlobsMatchSealedLF": True,
    "lineEndings": "Preserve Git's existing per-file behavior; compare both raw index SHA and normalized snapshot SHA. No broad renormalization or attributes change.",
    "rareHanInChangedArticles": rare,
    "rareHanLimits": "Five Android RareHan ranges screened in nineteen affected Markdown files; not a font inventory/device test or clearance of the pre-existing corpus issue.",
    "bindings": bindings,
}
out = F / "b208-staged-verification.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"stagedPaths": len(expected), "runtimePaths": len(runtime),
                  "indexCanonicalBlobsMatchSealedLF": True,
                  "stagedCrLfPaths": [n for n, r in bindings.items() if r["crlfLines"]],
                  "rareHan": rare}, ensure_ascii=False))
