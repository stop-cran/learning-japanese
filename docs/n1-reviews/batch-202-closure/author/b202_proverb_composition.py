"""Capture complete pinned families for the proverb's lexical parts."""
from pathlib import Path
import hashlib
import json
import sys
import xml.etree.ElementTree as ET

import n1lib

root, files = Path.cwd(), Path(__file__).parent
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

data = n1lib.build_jmdict_cache()
matches = {}
for form in ("心頭", "心頭滅却", "滅却", "涼しい"):
    matches[form] = sorted(
        eid for eid, row in data["entries"].items()
        if form in {part[0] for part in row["k"] + row["r"]}
    )
    assert matches[form], form
ids = sorted({eid for values in matches.values() for eid in values}, key=int)
raw = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), ids)
assert [entry.findtext("ent_seq") for entry in ET.fromstring(raw)] == ids
out = files / "b202-research" / "proverb-composition"
out.mkdir(exist_ok=False)
(out / "families.xml").write_bytes(raw)
(out / "selection.json").write_text(json.dumps({
    "schemaVersion": 1, "batch": "202", "pin": "continuation-20261201",
    "baseCommit": "301651e1f6b8dc9adce43fab0da206a3ec9a9089",
    "entryIds": ids, "xmlSha256": hashlib.sha256(raw).hexdigest(),
    "matches": matches, "limits": "Capture only; full inspection and author decisions are recorded separately.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(raw.decode("utf-8"))
