"""Stage only the audited B210 candidate and bind the actual index blobs."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args],
        cwd=ROOT,
    )


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("diff", "--cached", "--name-only").strip()
ledger = json.loads((ROOT / "docs" / "n1-sources" / "batch-210-progress.json").read_bytes())
manifest = json.loads((ROOT / "manifest.json").read_bytes())
assert manifest["contentVersion"] == "ae1dc7be3dcf87fb"
paths = {f"kanji/{c}.md" for c in ledger["membership"]}
paths.update(f"strokes/{c}.json" for c in ledger["membership"])
paths.update(row["article"] for row in ledger["supportMappings"] if row["newArticle"])
paths.update(row["article"] for row in ledger["changedReusedPassages"])
paths.update(f"docs/n1-sources/batch-210-{suffix}" for suffix in (
    "membership.json", "progress.json", "jmdict.xml", "lexical-selection.json",
    "stroke-evidence.json", "support-policy-original.json",
))
paths.add("manifest.json")
assert len(paths) == 30
status = git("status", "--porcelain=v1", "-z").decode("utf-8").split("\0")
assert {row[3:] for row in status if row} == paths
assert not (F / "b210-staged-verification.json").exists()
subprocess.run(["git", "-c", "core.longpaths=true", "add", "--", *sorted(paths)], check=True)
assert set(git("diff", "--cached", "--name-only", "-z").decode().split("\0")) - {""} == paths
subprocess.run(["git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check"], check=True)
bindings, preserved_crlf = {}, []
for name in sorted(paths):
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    staged = git("show", ":" + name)
    assert raw.replace(b"\r\n", b"\n") == staged.replace(b"\r\n", b"\n"), name
    old = subprocess.run(["git", "show", BASE + ":" + name], capture_output=True)
    if old.returncode == 0 and b"\r\n" in old.stdout:
        assert b"\r\n" in staged, name
        preserved_crlf.append(name)
    else:
        assert b"\r\n" not in staged, name
    if name in manifest["files"]:
        assert sha(staged.replace(b"\r\n", b"\n")) == manifest["files"][name], name
    bindings[name] = {"sha256": sha(staged), "bytes": len(staged)}
record = {
    "baseCommit": BASE, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(git("show", ":manifest.json")),
    "bindings": bindings, "preservedCommittedCRLF": preserved_crlf,
    "whitespaceCommand": "git -c core.whitespace=cr-at-eol diff --cached --check",
    "limits": "Local unaccepted review candidate, not publication or independent approval. The plain diff check reports CR at EOL on the two modified lines of the already-CRLF kanji/名.md; no space-before-EOL was found.",
}
(F / "b210-staged-verification.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"stagedFiles": len(bindings), "preservedCommittedCRLF": preserved_crlf,
                  "contentVersion": manifest["contentVersion"]}, ensure_ascii=False))
