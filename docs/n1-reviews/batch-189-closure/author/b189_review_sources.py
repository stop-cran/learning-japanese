"""Extract complete additional lexical evidence without altering the reviewed snapshot."""
from pathlib import Path
import json
import sys
import xml.etree.ElementTree as ET

import n1lib

root = Path.cwd()
files = Path(__file__).parent
previous = json.loads((root / "docs" / "n1-sources" / "batch-189-jmdict-selection.json").read_bytes())
data = n1lib.build_jmdict_cache()
forms = ["ボートレース"]
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in forms
}
assert all(by_form.values())
ids = sorted(set(previous["entryIds"]) | {eid for rows in by_form.values() for eid in rows})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
added = [entry for entry in ET.fromstring(packet)
         if entry.findtext("ent_seq") not in previous["entryIds"]]
out = files / "b189-review-evidence" / "dictionary-expansion"
out.mkdir(exist_ok=False)
(out / "families.xml").write_bytes(packet)
(out / "selection.json").write_text(json.dumps({
    "entryIds": ids, "newForms": by_form,
    "previousCount": len(previous["entryIds"]),
    "limits": "New families await full inspection. This does not change the frozen review snapshot.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
text = "\n".join(ET.tostring(entry, encoding="unicode") for entry in added)
assert len(text.encode("utf-8")) < 18000
(out / "new-families.txt").write_text(text, "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(ids), "newFamilies": len(added),
                  "newForms": by_form, "learnerTreeChanged": False}, ensure_ascii=False))
