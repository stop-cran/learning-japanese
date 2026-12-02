"""Capture current uncommitted draft bytes before a correction, without overwriting."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import zipfile

from b187_content import BASE

root = Path.cwd()
files = Path(__file__).parent
label = sys.argv[1]
assert label and all(c.isalnum() or c == "-" for c in label)
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
paths = sorted(subprocess.check_output([
    "git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
    "ls-files", "-m", "-o", "--exclude-standard"
]).decode("utf-8").splitlines())
assert len(paths) == 68 and len(set(paths)) == len(paths)
destination = files / ("b187-author-draft-" + label)
assert not destination.with_suffix(".json").exists()
assert not destination.with_suffix(".zip").exists()
hashes = {}
with zipfile.ZipFile(destination.with_suffix(".zip"), "x", zipfile.ZIP_DEFLATED) as archive:
    for path in paths:
        payload = (root / path).read_bytes()
        hashes[path] = hashlib.sha256(payload).hexdigest()
        archive.writestr(path, payload)
record = {"baseCommit": BASE, "label": label, "files": hashes,
          "hashConvention": "Raw file bytes; CRLF and canonical manifest hashes remain distinct."}
destination.with_suffix(".json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"capturedPaths": len(hashes), "baseCommit": BASE, "label": label}))
