"""Expand the already inspected packet for substantive existing-word links."""
from pathlib import Path
import json
import re
import sys
import xml.etree.ElementTree as ET

import n1lib
from b190_content import words

files = Path(__file__).parent
root = Path.cwd()
source = files / "b190-evidence" / "final"
target = files / "b190-evidence" / "references"
assert not target.exists()
previous = json.loads((source / "selection.json").read_bytes())
data = n1lib.build_jmdict_cache()
forms = {word for value in words.values() for word in re.findall(r"&([ぁ-ヿ一-鿿]+)", value[7])}
requested = dict(previous["requestedForms"])
for form in sorted(forms - requested.keys()):
    requested[form] = sorted(
        eid for eid, row in data["entries"].items()
        if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]]
    )
    assert requested[form], form
ids = sorted(set(previous["entryIds"]) | {eid for values in requested.values() for eid in values})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
new_entries = [entry for entry in ET.fromstring(packet)
               if entry.findtext("ent_seq") not in previous["entryIds"]]
text = "\n".join(ET.tostring(entry, encoding="unicode") for entry in new_entries)
assert len(text.encode("utf-8")) < 18000
target.mkdir()
selection = dict(previous, entryIds=ids, requestedForms=requested,
                 previousInspection={"completeFamiliesRead": 168, "boundedParts": 8},
                 limits="Added complete families still require full inspection.")
(target / "selection.json").write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n", "utf-8")
(target / "families.xml").write_bytes(packet)
(target / "new-families-1.txt").write_text(text, "utf-8")
print(json.dumps({"completeFamilies": len(ids), "added": [entry.findtext("ent_seq") for entry in new_entries],
                  "newForms": sorted(requested.keys() - previous["requestedForms"].keys()),
                  "runtimePathsWritten": False}, ensure_ascii=False))
