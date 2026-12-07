"""Rerun the existing reverse screens under new, non-overwriting artifact names."""
from pathlib import Path
import hashlib
import json
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
kind, = sys.argv[1:]
if kind == "word":
    original = F / "b209_reverse_word_screen_v3.py"
    source = original.read_text("utf-8").replace("b209-five-v3", "b209-correction-v4")
    output = F / "b209-correction-v4-reverse-word-screen.json"
else:
    assert kind == "kanji"
    original = F / "b209-author-v3-bound-reverse-effective.py"
    source = original.read_text("utf-8").replace(
        "b209-author-v3-bound-reverse-kanji.json",
        "b209-correction-v4-bound-reverse-kanji.json")
    output = F / "b209-correction-v4-bound-reverse-kanji.json"
    assert Path(sys.modules["n1lib"].REPO).resolve() == ROOT.resolve()
assert not output.exists()
exec(compile(source, str(F / f"b209-correction-v4-{kind}-effective.py"), "exec"))
report = json.loads(output.read_bytes())
manifest_raw = (ROOT / "manifest.json").read_bytes()
report["currentManifestSha256"] = hashlib.sha256(manifest_raw).hexdigest()
report["currentContentVersion"] = json.loads(manifest_raw)["contentVersion"]
report["priorRunnerSourceSha256"] = hashlib.sha256(original.read_bytes()).hexdigest()
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                  "utf-8", newline="\n")
