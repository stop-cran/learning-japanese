"""Preserve the exact initial B186 evidence before any review correction."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
state = json.loads((files / "b186-panel-state.json").read_bytes())
snapshot = state["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
manifest = json.loads(subprocess.check_output(["git", "show", snapshot + ":manifest.json"]))
out = files / "b186-review-evidence" / "initial-proofs"
out.mkdir(parents=True, exist_ok=False)
names = [
    "b186-local-proofs.json", "b186-reverse-kanji.json", "b186-word-reading-proof.json",
    "b186-meaning-regressions.json", "b186-kanji-meaning-proof.json",
    "b186-meaning-label-dossier.json", "b186-native-source.json",
    f"b186-manifest-{snapshot[:12]}.json", f"b186-package-check-{snapshot[:12]}.txt",
    f"b186-reading-regressions-{snapshot[:12]}-{manifest['contentVersion']}.json",
    "b186_content.py", "b186_render.py", "b186_proofs.py", "b186_gates.py",
    "b186_option_dossier.py", "b186_reading_regressions.py", "b186_native.py",
    "b186_panel.py", "b186-panel-effective.py", "b186_trace.py",
]
records = {}
for name in names:
    data = (files / name).read_bytes()
    (out / name).write_bytes(data)
    records[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
(out / "inventory.json").write_text(json.dumps({
    "snapshot": snapshot, "files": records,
    "limits": "Byte-exact initial author evidence, including bounded checks and their limitations. Not corrected-candidate evidence or independent approval.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "preservedInitialFiles": len(records)}))
