"""Capture complete pinned families for the new reverse signal and two contrasts."""
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

ids = ["1335830", "1433030", "2671670"]
raw = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), ids)
assert [entry.findtext("ent_seq") for entry in ET.fromstring(raw)] == ids
out = files / "b202-research" / "guard-sources"
out.mkdir(exist_ok=False)
(out / "families.xml").write_bytes(raw)
(out / "selection.json").write_text(json.dumps({
    "schemaVersion": 1, "batch": "202", "pin": "continuation-20261201",
    "baseCommit": "301651e1f6b8dc9adce43fab0da206a3ec9a9089",
    "entryIds": ids, "xmlSha256": hashlib.sha256(raw).hexdigest(),
    "limits": "Complete pinned-family capture; not an inspection or review claim.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
before = files / "b202-reverse-kanji-initial.json"
assert not before.exists()
before.write_bytes((files / "b202-reverse-kanji.json").read_bytes())
print(raw.decode("utf-8"))
