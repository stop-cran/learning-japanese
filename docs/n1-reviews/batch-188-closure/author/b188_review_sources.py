"""Extract complete pinned frame families and retain the actual initial quiz witness."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

files = Path(__file__).parent
root = Path.cwd()
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

old = json.loads((root / "docs/n1-sources/batch-188-jmdict-selection.json").read_bytes())
added = {"額/がく": "1207500", "額/ひたい": "1207510"}
ids = sorted(set(old["entryIds"]) | set(added.values()))
assert len(old["entryIds"]) == 242 and len(ids) == 244
payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), ids)
entries = ET.fromstring(payload)
out = files / "b188-review-evidence/dictionary-expansion"
out.mkdir(exist_ok=False)
(out / "families.xml").write_bytes(payload)
new = [entry for entry in entries if entry.findtext("ent_seq") in added.values()]
text = "\n".join(ET.tostring(entry, encoding="unicode") for entry in new)
assert len(new) == 2 and len(text.encode("utf-8")) < 17000
(out / "new-families.txt").write_text(text, "utf-8", newline="\n")
(out / "selection.json").write_text(json.dumps({
    "entryIds": ids, "newForms": {"額": list(added.values())},
    "status": "Extracted from the existing pin; complete new families still require inspection.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
dossier = json.loads((files / "b188-meaning-label-dossier.json").read_bytes())
by_id = {row["id"]: row for row in dossier["labels"]}
target = next(row for row in dossier["targets"] if row["target"] == "胴")
sampled = [by_id[key] for key in target["sampledWords"] if by_id[key]["word"] == "額"]
assert len(sampled) == 1
(out / "sampled-witnesses.json").write_text(json.dumps({
    "snapshot": dossier["snapshot"], "target": "胴", "sampledLabel": sampled[0],
    "limits": "Actual initial sampled label, not a linguistic verdict or an unsampled reverse witness.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(ids), "newFamilies": len(new),
                  "sampledWitness": sampled[0], "runtimePathsWritten": False}, ensure_ascii=False))
