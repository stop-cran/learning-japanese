"""Keep exact initial evidence before corrected-candidate checks replace outputs."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
state = json.loads((files / "b185-panel-state.json").read_bytes())
snapshot = state["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
out = files / "b185-review-evidence" / "initial-proofs"
out.mkdir(exist_ok=False)
names = [
    "b185-local-proofs.json", "b185-reverse-kanji.json", "b185-word-reading-proof.json",
    "b185-meaning-regressions.json", "b185-kanji-meaning-proof.json",
    "b185-meaning-label-dossier.json", "b185-native-source.json",
    f"b185-manifest-{snapshot[:12]}.json", f"b185-package-check-{snapshot[:12]}.txt",
    f"b185-reading-regressions-{snapshot[:12]}-57dfe4a8f39a3d5b.json",
    "b185_content.py", "b185_render.py", "b185_proofs.py", "b185_gates.py",
    "b185_option_dossier.py", "b185_reading_regressions.py", "b185_native.py",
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
