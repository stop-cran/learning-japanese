"""Stage only the audited B190 draft, preserving base line endings and bytes."""
import json
import subprocess
from pathlib import Path

root = Path.cwd()
ledger = json.loads((root / "docs/n1-sources/batch-190-progress.json").read_bytes())
assert subprocess.check_output(["git", "-c", "core.longpaths=true", "rev-parse", "HEAD"]).decode().strip() == ledger["baseCommit"]
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "diff", "--cached", "--name-only"]).strip()
paths = {f"kanji/{ch}.md" for ch in ledger["membership"]}
paths |= {f"strokes/{ch}.json" for ch in ledger["membership"]}
paths |= {row["article"] for row in ledger["supportMappings"] if row["newArticle"]}
reused = {row["article"] for row in ledger["changedReusedPassages"]}
paths |= reused | {"manifest.json"}
paths |= {f"docs/n1-sources/batch-190-{name}" for name in (
    "membership.json", "progress.json", "jmdict-selection.json", "jmdict.xml",
    "external-evidence.json", "stroke-evidence.json")}
assert len(paths) == 59
actual = set(subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "ls-files", "-m", "-o", "--exclude-standard"]
).decode("utf-8").splitlines())
assert actual == paths, (actual - paths, paths - actual)
for name in sorted(reused):
    baseline = subprocess.check_output(["git", "-c", "core.longpaths=true", "show", ledger["baseCommit"] + ":" + name])
    path = root / name
    data = path.read_bytes()
    normalized = data.replace(b"\r\n", b"\n")
    if b"\r\n" in baseline:
        assert baseline.count(b"\r\n") == baseline.count(b"\n"), name
        formatted = normalized.replace(b"\n", b"\r\n")
    else:
        formatted = normalized
    if formatted != data:
        path.write_bytes(formatted)
        print("Restored accepted-base line-ending style:", name)
subprocess.run(["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", "add", "--", *sorted(paths)], check=True)
staged = set(subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "diff", "--cached", "--name-only"]
).decode("utf-8").splitlines())
assert staged == paths
for name in sorted(paths):
    assert subprocess.check_output(["git", "-c", "core.longpaths=true", "show", ":" + name]) == (root / name).read_bytes(), name
subprocess.run(["git", "-c", "core.longpaths=true", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check"], check=True)
print("Verified exact staged bytes for all 59 B190 draft files.")
