"""Rebind the retained reverse screen to B210 and its exact accepted baseline."""
from pathlib import Path
import hashlib
import json
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
assert Path(sys.modules["n1lib"].REPO).resolve() == ROOT.resolve()
template = F / "b209-author-v3-bound-reverse-effective.py"
source = template.read_text("utf-8").replace("b209", "b210").replace("B209", "B210")
source = source.replace("batch-209", "batch-210")
source = source.replace("b210-author-v3-bound-reverse-kanji.json", "b210-draft-v2-bound-reverse-kanji.json")
effective = F / "b210-draft-v2-bound-reverse-effective.py"
output = F / "b210-draft-v2-bound-reverse-kanji.json"
assert not output.exists() and not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
expanded = F / "b210-draft-v2-reverse-expanded.py"
assert not expanded.exists()
expanded.write_text(source, "utf-8", newline="\n")
report = json.loads(output.read_bytes())
raw = (ROOT / "manifest.json").read_bytes()
report["currentManifestSha256"] = hashlib.sha256(raw).hexdigest()
report["currentContentVersion"] = json.loads(raw)["contentVersion"]
report["priorRunnerSourceSha256"] = hashlib.sha256(template.read_bytes()).hexdigest()
report["effectiveRunnerSha256"] = hashlib.sha256(effective.read_bytes()).hexdigest()
report["expandedRunnerSha256"] = hashlib.sha256(expanded.read_bytes()).hexdigest()
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
