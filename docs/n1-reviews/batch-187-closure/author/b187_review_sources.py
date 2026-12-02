"""Extract complete pinned comparison families and actual initial quiz witnesses."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

files = Path(__file__).parent
root = Path.cwd()
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

old = json.loads((root / "docs/n1-sources/batch-187-jmdict-selection.json").read_bytes())
added = {"臍": "1571170", "主要": "1326320"}
ids = sorted(set(old["entryIds"]) | set(added.values()))
assert len(old["entryIds"]) == 242 and len(ids) == 244
payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), ids)
entries = ET.fromstring(payload)
out = files / "b187-review-evidence/dictionary-expansion"
out.mkdir(exist_ok=False)
(out / "families.xml").write_bytes(payload)
new = [entry for entry in entries if entry.findtext("ent_seq") in added.values()]
text = "\n".join(ET.tostring(entry, encoding="unicode") for entry in new)
assert len(new) == 2 and len(text.encode("utf-8")) < 17000
(out / "new-families.txt").write_text(text, "utf-8", newline="\n")
existing = {"1214630", "1590870", "1408220", "1312070", "1312520", "1576720",
            "1232870", "1251620", "1484270"}
text = "\n".join(ET.tostring(entry, encoding="unicode") for entry in entries
                 if entry.findtext("ent_seq") in existing)
assert len(text.encode("utf-8")) < 17000
(out / "existing-families.txt").write_text(text, "utf-8", newline="\n")
(out / "selection.json").write_text(json.dumps({
    "entryIds": ids, "newForms": {key: [value] for key, value in added.items()},
    "status": "Extracted from the existing pin; complete new families still require inspection.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
dossier = json.loads((files / "b187-meaning-label-dossier.json").read_bytes())
by_id = {row["id"]: row for row in dossier["labels"]}
witnesses = []
for target, word in (("肝", "臍"), ("肝心", "主要")):
    row = next(item for item in dossier["targets"] if item["target"] == target)
    sampled = {by_id[item]["word"]: by_id[item] for item in row["sampledWords"]}
    assert word in sampled, (target, word)
    witnesses.append({"target": target, "sampledLabel": sampled[word]})
(out / "sampled-witnesses.json").write_text(json.dumps({
    "snapshot": dossier["snapshot"], "witnesses": witnesses,
    "limits": "Actual initial sampled labels, not a linguistic verdict or an unsampled reverse witness.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(ids), "newFamilies": len(new),
                  "sampledWitnesses": witnesses, "runtimePathsWritten": False}, ensure_ascii=False))
