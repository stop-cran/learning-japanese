"""Preserve complete new comparison families without replacing the first packet."""
from pathlib import Path
import json
import re
import sys
import xml.etree.ElementTree as ET

import n1lib
from b189_content import (
    ADDITIONAL_FORMS, ADDITIONAL_IDS, CARD_EXTRA_FORMS, WORD_EXTRA_FORMS,
    REUSES, cards, words,
)

root = Path.cwd()
files = Path(__file__).parent
source = files / "b189-evidence"
previous = json.loads((source / "final" / "selection.json").read_bytes())
data = n1lib.build_jmdict_cache()
forms = set(previous["requestedForms"])
for row in words.values():
    forms.update(row[6])
    forms.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", row[7]))
for collection in (ADDITIONAL_FORMS, CARD_EXTRA_FORMS, WORD_EXTRA_FORMS):
    for values in collection.values():
        forms.update(values)
forms.update(REUSES)
forms.update(row["spelling"] for row in REUSES.values())
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in sorted(forms)
}
allowed_no_match = {form for form, entries in previous["requestedForms"].items() if not entries}
assert {form for form, entries in by_form.items() if not entries} <= allowed_no_match
ids = sorted(set(previous["entryIds"]) | {eid for entries in by_form.values() for eid in entries}
             | {eid for entries in ADDITIONAL_IDS.values() for eid in entries})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
new_entries = [entry for entry in ET.fromstring(packet) if entry.findtext("ent_seq") not in previous["entryIds"]]
parts, current, size = [], [], 0
for entry in new_entries:
    text = ET.tostring(entry, encoding="unicode")
    length = len(text.encode("utf-8"))
    assert length < 18000
    if current and size + length > 18000:
        parts.append("\n".join(current))
        current, size = [], 0
    current.append(text)
    size += length
if current:
    parts.append("\n".join(current))
out = source / "expanded"
out.mkdir(exist_ok=False)
(out / "families.xml").write_bytes(packet)
selection = dict(previous, entryIds=ids, requestedForms=by_form)
selection["previousInspection"] = {
    "completeFamiliesRead": 181, "initialPartsFullyRead": 7, "firstExpansionPartsFullyRead": 1,
}
selection["limits"] = "All 181 preceding families inspected. Newly added comparison families still need full inspection; these are not automatic synonym or exclusion decisions."
(out / "selection.json").write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
for i, text in enumerate(parts, 1):
    (out / f"new-families-{i}.txt").write_bytes(text.encode("utf-8"))
print(json.dumps({
    "completeFamilies": len(ids), "newFamilies": len(new_entries),
    "newEntryIds": [entry.findtext("ent_seq") for entry in new_entries],
    "boundedParts": len(parts), "runtimePathsWritten": False,
}, ensure_ascii=False))
