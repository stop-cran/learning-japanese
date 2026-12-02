"""Capture every initial draft byte before the observed audit/reading corrections."""
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-186-progress.json").read_bytes())
assert subprocess.check_output(["git", "-c", "core.longpaths=true", "rev-parse", "HEAD"]).decode().strip() == ledger["baseCommit"]
paths = set(subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "ls-files", "-m", "-o", "--exclude-standard"]
).decode("utf-8").splitlines())
assert len(paths) == 68
label = sys.argv[1] if len(sys.argv) > 1 else "before-corrections"
assert label in ("before-corrections", "six-options")
archive = files / f"b186-author-draft-{label}.zip"
receipt = files / f"b186-author-draft-{label}.json"
assert not archive.exists() and not receipt.exists()
digests = {}
with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as z:
    for name in sorted(paths):
        data = (root / name).read_bytes()
        digests[name] = hashlib.sha256(data).hexdigest()
        z.writestr(name, data)
receipt.write_text(json.dumps({
    "baseCommit": ledger["baseCommit"], "files": digests,
    "archiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
    "observations": (
        "Initial draft: canonical alternate-spelling check fails when only a constituent is linked and the literal complete spelling disappears. Reading ports expose 紋/ブン, 紛/みだれる, 網/ボウ and 繊/チン in named small pools."
        if label == "before-corrections" else
        "Six-option intermediate draft removes named-pool reading exposure but violates the N1 batch's exact-three-distractor contract. Raw failed gates are retained; no validator is weakened."
    ),
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"capturedFiles": len(digests), "archiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest()}))
