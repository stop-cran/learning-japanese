"""Extract two complete pinned contextual families for metadata adjudication."""
from pathlib import Path
import hashlib
import json
import sys
import xml.etree.ElementTree as ET

ROOT, F = Path.cwd(), Path(__file__).parent
sys.path.insert(0, str(ROOT / "tools"))
from extract_n1_jmdict import extract, pinned_hash

IDS = ["1197870", "2845155"]
source = F / "n1-inputs" / "JMdict_e.gz"
out = F / "b203-context-families"
out.mkdir(exist_ok=False)
raw = extract(source.read_bytes(), pinned_hash("continuation-20261201"), IDS)
entries = ET.fromstring(raw).findall("entry")
assert [entry.findtext("ent_seq") for entry in entries] == IDS
(out / "families.xml").write_bytes(raw)
record = {
    "pin": "continuation-20261201", "entryIds": IDS,
    "compressedPinSha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "xmlSha256": hashlib.sha256(raw).hexdigest(),
    "scope": "Additional complete context families, separate from the84 primary/candidate/comparison families; no extra selected support, practice reading or publication.",
}
(out / "selection.json").write_text(json.dumps(record, indent=2) + "\n", "utf-8")
for entry in entries:
    print(ET.tostring(entry, encoding="unicode"))
