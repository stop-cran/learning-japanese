"""Stage the exact five-member candidate, preserving inherited line endings."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", "-c",
                                    "core.quotepath=false", *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
inventory = json.loads((F / "b209-draft-v3" / "inventory.json").read_bytes())
selection = json.loads((F / "b209-draft-v3" / "selection.json").read_bytes())
runtime = sorted(inventory)
assert len(runtime) == 22 and all(n.startswith(("kanji/", "words/", "strokes/")) for n in runtime)
sources = sorted(p.relative_to(ROOT).as_posix()
                 for p in (ROOT / "docs" / "n1-sources").glob("batch-209-*"))
assert len(sources) == 6
implementation = ["tools/audit_n1_batch.py", "tools/test_audit_n1_batch.py",
                  "tools/test_audit_n1_source_plan.py", "docs/n1-authoring-notes.md"]
expected = sorted([*runtime, *sources, *implementation, "manifest.json"])
assert len(expected) == len(set(expected)) == 33
staged = set(git("diff", "--cached", "--name-only", "-z").decode().split("\0")) - {""}
assert staged <= set(expected)
modified = set(git("diff", "HEAD", "--name-only", "-z").decode().split("\0"))
untracked = set(git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0"))
assert (modified | untracked) - {""} == set(expected)
scores = json.loads((F / "b209-document-final.json").read_bytes())
assert len(scores["articles"]) == 17 and all(row["targetMet"] for row in scores["articles"])
reverse = json.loads((F / "b209-five-v3-reverse-word-screen.json").read_bytes())
assert reverse["potentialRetainedTargets"] == []
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == scores["contentVersion"] == reverse["contentVersion"] == "a2108c4cfdb10a72"
assert sha(manifest_raw) == scores["manifestSha256"] == selection["currentManifestSha256"]
completion = json.loads((F / "b209-author-completion.json").read_bytes())
assert completion["toolsTests"]["count"] == 520 and completion["toolsTests"]["exitCode"] == 0
assert sha((F / completion["toolsTests"]["file"]).read_bytes()) == completion["toolsTests"]["sha256"]
rare = {}
for name in runtime:
    if not name.endswith(".md"):
        continue
    text = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    points = sorted({ord(c) for c in text if
                     0x2E80 <= ord(c) <= 0x2FDF or 0x3400 <= ord(c) <= 0x4DBF or
                     0xF900 <= ord(c) <= 0xFAFF or 0x20000 <= ord(c) <= 0x2FFFF})
    if points:
        old = git("show", BASE + ":" + name).decode("utf-8")
        assert all(chr(p) in old for p in points)
        rare[name] = [f"U+{point:04X}" for point in points]
assert rare == {"kanji/総.md": ["U+2EAF"]}
subprocess.run(["git", "-c", "core.longpaths=true", "add", "--", *expected],
               cwd=ROOT, check=True)
assert set(git("diff", "--cached", "--name-only", "-z").decode().split("\0")) - {""} == set(expected)
bindings = {}
for name in expected:
    raw = git("show", ":" + name)
    local = ROOT.joinpath(*name.split("/")).read_bytes()
    canonical = raw.replace(b"\r\n", b"\n")
    assert canonical == local.replace(b"\r\n", b"\n"), name
    if name in runtime:
        assert sha(canonical) == inventory[name]["sha256"] == manifest["files"][name], name
        assert canonical == (F / "b209-draft-v3").joinpath(*name.split("/")).read_bytes()
    if name == "manifest.json":
        assert sha(canonical) == selection["currentManifestSha256"]
    bindings[name] = {"sha256": sha(raw), "canonicalSha256": sha(canonical),
                      "bytes": len(raw), "crlfLines": raw.count(b"\r\n")}
subprocess.run(["git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check"],
               cwd=ROOT, check=True)
record = {
    "base": BASE, "contentVersion": manifest["contentVersion"],
    "exactExpectedPaths": len(expected), "runtimePaths": len(runtime),
    "indexCanonicalBlobsMatchSealedLF": True,
    "lineEndings": "Preserve existing per-file behavior; raw index and normalized hashes are separate. Explicit cr-at-eol whitespace checking does not change repository configuration.",
    "rareHanInChangedArticles": rare,
    "rareHanLimits": "Inherited U+2EAF in retained 総, unchanged from accepted base; not Android font/device acceptance.",
    "bindings": bindings,
}
out = F / "b209-staged-verification.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"stagedPaths": len(expected), "runtimePaths": len(runtime),
                  "stagedCrLfPaths": [n for n, r in bindings.items() if r["crlfLines"]],
                  "rareHan": rare, "publication": "pending independent review"}, ensure_ascii=False))
