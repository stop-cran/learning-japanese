"""Preserve the exact candidate and extract the missing comparison family."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b185-panel-state.json").read_bytes())
snapshot = state["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
out = files / "b185-review-evidence"
out.mkdir(exist_ok=True)
archive = out / "before-corrections.zip"
assert not archive.exists()
ledger = json.loads((root / "docs/n1-sources/batch-185-progress.json").read_bytes())
paths = {f"kanji/{ch}.md" for ch in ledger["membership"]}
paths |= {f"strokes/{ch}.json" for ch in ledger["membership"]}
paths |= {row["article"] for row in ledger["supportMappings"] if row["newArticle"]}
paths |= {row["article"] for row in ledger["changedReusedPassages"]}
paths |= {"manifest.json"}
paths |= {f"docs/n1-sources/batch-185-{name}" for name in (
    "membership.json", "progress.json", "jmdict-selection.json", "jmdict.xml",
    "external-evidence.json", "stroke-evidence.json")}
assert len(paths) == 68
binding = {}
with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as z:
    for name in sorted(paths):
        data = subprocess.check_output(
            ["git", "-c", "core.longpaths=true", "show", snapshot + ":" + name])
        assert data == (root / name).read_bytes(), name
        z.writestr(name, data)
        binding[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

selected = json.loads((root / "docs/n1-sources/batch-185-jmdict-selection.json").read_bytes())
assert "1262660" not in selected["entryIds"]
xml = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), ["1262660"])
assert [entry.findtext("ent_seq") for entry in ET.fromstring(xml)] == ["1262660"]
(out / "new-families.xml").write_bytes(xml)
(out / "binding.json").write_text(json.dumps({
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "capturedFiles": binding,
    "archiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
    "newComparisonFamilies": ["1262660"], "newFamilySha256": hashlib.sha256(xml).hexdigest(),
    "reason": "Complete 厳重 family for the two newly reported direct meaning comparisons. The original 179-family packet remains unchanged.",
    "limits": "Preservation and extraction only. The new family must be read before any teaching or exclusion decision; no candidate edit or acceptance is implied.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "capturedFiles": len(binding), "newFamilies": 1}))
