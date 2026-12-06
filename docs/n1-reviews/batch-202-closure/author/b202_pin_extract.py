"""Extract exact pinned families for B202 evidence; capture is not inspection."""
from pathlib import Path
import hashlib
import json
import sys
import xml.etree.ElementTree as ET

import n1lib

ROOT, F = Path.cwd(), Path(__file__).parent
OUT = F / "b202-research" / "author-packet"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "tools"))
from extract_n1_jmdict import extract, pinned_hash

ids = {
    "1229350", "1277730", "1342380", "1349510", "1444680", "1469800",
    "1481670", "1524930", "1536290", "1552940", "1576570", "1578850",
    "1628530", "1874740", "1875010", "1875420", "1916660", "2013910",
    "2245240", "2413010", "2841771",
    "1272280", "1006050", "1006270", "1005130", "1008800",
}
data = n1lib.build_jmdict_cache()
extra = sys.argv[1:]
for form in extra:
    found = sorted(
        eid for eid, row in data["entries"].items()
        if form in {part[0] for part in row["k"] + row["r"]}
    )
    assert found, form
    print(form, found)
    ids.update(found)
ids = sorted(ids, key=int)
raw = extract((F / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), ids)
assert {e.findtext("ent_seq") for e in ET.fromstring(raw)} == set(ids)
destination = OUT / "families.xml"
assert not destination.exists()
destination.write_bytes(raw)
record = {
    "schemaVersion": 1,
    "batch": "202",
    "baseCommit": "301651e1f6b8dc9adce43fab0da206a3ec9a9089",
    "pin": "continuation-20261201",
    "entryIds": ids,
    "xmlSha256": hashlib.sha256(raw).hexdigest(),
    "limits": "Pinned complete-family extraction; individual inspection is recorded separately.",
}
(OUT / "selection.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
fresh = {"1272280", "1006050", "1006270", "1005130", "1008800"}
previous = set(json.loads((OUT.parent / "candidate-selection.json").read_bytes())["entryIds"])
fresh.update(set(ids) - previous)
for entry in ET.fromstring(raw):
    if entry.findtext("ent_seq") in fresh:
        print(ET.tostring(entry, encoding="unicode"))
print(json.dumps({"completeFamiliesCaptured": len(ids), "printedEntryIds": sorted(fresh)},
                 ensure_ascii=False))
