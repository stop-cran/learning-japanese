"""Preserve earlier B202 outputs before refreshing proofs and HTML wrappers."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

files = Path(__file__).parent
out = files / "b202-before-integrated-proofs"
out.mkdir(exist_ok=False)
paths = sorted(p for p in files.iterdir() if p.is_file() and p.name.startswith("b202"))
paths += sorted(p for p in (files / "b202-preview").rglob("*") if p.is_file())
rows = []
for source in paths:
    relative = source.relative_to(files)
    target = out / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    raw = target.read_bytes()
    assert raw == source.read_bytes()
    rows.append({"path": relative.as_posix(), "bytes": len(raw),
                 "sha256": hashlib.sha256(raw).hexdigest()})
record = {
    "headAtPreservation": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "currentContentVersion": json.loads(Path("manifest.json").read_bytes())["contentVersion"],
    "files": rows,
    "limits": "Earlier outputs retain their original mixed proof versions. This archive preserves bytes; it does not rebind earlier results or renders to the current content version.",
}
(out / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"preservedFiles": len(rows), "archive": str(out)}))
