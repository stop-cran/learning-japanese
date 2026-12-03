"""Preserve an exact unpublished B191 draft before corrective edits."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

root = Path.cwd()
files = Path(__file__).parent
label = sys.argv[1]
assert label.replace("-", "").isalnum()
ledger = json.loads((root / "docs" / "n1-sources" / "batch-191-progress.json").read_bytes())
base = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert base == ledger["baseCommit"]
paths = {f"kanji/{ch}.md" for ch in ledger["membership"]}
paths |= {f"strokes/{ch}.json" for ch in ledger["membership"]}
paths |= {row["article"] for row in ledger["supportMappings"] if row["newArticle"]}
paths |= {row["article"] for row in ledger["changedReusedPassages"]}
paths |= {f"docs/n1-sources/batch-191-{name}" for name in (
    "membership.json", "progress.json", "jmdict-selection.json", "jmdict.xml",
    "external-evidence.json", "stroke-evidence.json")}
paths.add("manifest.json")
actual = set(subprocess.check_output([
    "git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
    "ls-files", "-m", "-o", "--exclude-standard"
]).decode("utf-8").splitlines())
assert actual == paths, (actual - paths, paths - actual)
target = files / f"b191-author-draft-{label}"
record = files / f"b191-author-draft-{label}.json"
assert not target.exists() and not record.exists()
target.mkdir()
hashes = {}
for name in sorted(paths):
    data = (root / name).read_bytes()
    destination = target / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    hashes[name] = hashlib.sha256(data).hexdigest()
for name in ("b191_content.py", "b191_render.py", "b191_refresh_evidence.py"):
    (target / name).write_bytes((files / name).read_bytes())
record.write_text(json.dumps({
    "baseCommit": base, "label": label, "files": hashes,
    "runtimePublished": False,
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"capturedDraft": label, "files": len(hashes), "base": base}))
