"""Extend the pinned B203 packet with explicitly identified comparison families."""
from pathlib import Path
import hashlib
import json
import sys
import xml.etree.ElementTree as ET

import n1lib

ROOT, F = Path.cwd(), Path(__file__).parent
RESEARCH = F / "b203-research"
OUT = RESEARCH / "author-packet"
assert not OUT.exists(), OUT
previous = json.loads((RESEARCH / "candidate-selection.json").read_bytes())
data = n1lib.build_jmdict_cache()
forms = ["明らか", "仁", "哀れ", "検討", "遠慮", "顧みる", "論ずる",
         "把握", "気の毒", "お見舞い", "酌む", "汲む"]
ids = set(previous["entryIds"])
matches = {}
for form in forms:
    found = sorted(
        eid for eid, row in data["entries"].items()
        if form in {part[0] for part in row["k"] + row["r"]}
    )
    assert found, form
    matches[form] = found
    ids.update(found)
sys.path.insert(0, str(ROOT / "tools"))
from extract_n1_jmdict import extract, pinned_hash

ids = sorted(ids, key=int)
raw = extract((F / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), ids)
entries = {e.findtext("ent_seq"): e for e in ET.fromstring(raw)}
assert set(entries) == set(ids)
fresh = sorted(set(ids) - set(previous["entryIds"]), key=int)
parts, part = [], ""
for eid in fresh:
    text = ET.tostring(entries[eid], encoding="unicode") + "\n"
    assert len(text.encode("utf-8")) < 16000
    if part and len((part + text).encode("utf-8")) > 16000:
        parts.append(part)
        part = ""
    part += text
if part:
    parts.append(part)
OUT.mkdir()
(OUT / "families.xml").write_bytes(raw)
for i, text in enumerate(parts, 1):
    (OUT / f"additional-families-{i:02}.txt").write_bytes(text.encode("utf-8"))
record = {
    "schemaVersion": 1, "batch": "203",
    "baseCommit": previous["baseCommit"], "pin": "continuation-20261201",
    "entryIds": ids, "xmlSha256": hashlib.sha256(raw).hexdigest(),
    "previousSelectionSha256": hashlib.sha256(
        (RESEARCH / "candidate-selection.json").read_bytes()).hexdigest(),
    "additionalRequestedForms": matches, "additionalEntryIds": fresh,
    "additionalParts": len(parts),
    "limits": "Complete pinned extraction, not proof of inspection. Prior72 complete reads are recorded in author-selection.json; new families must be inspected separately.",
}
(OUT / "selection.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
print(json.dumps({"families": len(ids), "additional": len(fresh),
                  "additionalParts": len(parts), "matches": matches}, ensure_ascii=False))
