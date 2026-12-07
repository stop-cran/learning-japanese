"""Extract complete, hash-bound families needed to adjudicate the initial reviews."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
source = F / "n1-inputs" / "JMdict_e.gz"
out = F / "b208-review-dictionary"
assert not out.exists()
gz_hash = hashlib.sha256(source.read_bytes()).hexdigest()
assert gz_hash == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
expected = {
    "1250620", "1340940", "1349360", "1482000", "1581580",
    "1593040", "1622220", "1752170", "1882280", "2842460",
}
digest = hashlib.sha256()
families = {}
count = 0


class DigestingReader:
    def __init__(self, stream):
        self.stream = stream

    def read(self, size=-1):
        raw = self.stream.read(size)
        digest.update(raw)
        return raw


with gzip.open(source, "rb") as stream:
    for _, entry in ET.iterparse(DigestingReader(stream), events=("end",)):
        if entry.tag != "entry":
            continue
        count += 1
        eid = entry.findtext("ent_seq")
        if eid in expected or any(k.text == "粋" for k in entry.findall("k_ele/keb")):
            assert eid not in families
            families[eid] = ET.tostring(entry, encoding="utf-8")
        entry.clear()
assert count == 219335 and expected <= families.keys()
xml_hash = digest.hexdigest()
assert xml_hash == "8e1c2077467b19554cfeb6def63a7bebfca0e81fe831a13706c24fe062f03d20"
out.mkdir()
records = {}
for eid, raw in sorted(families.items()):
    (out / (eid + ".xml")).write_bytes(raw)
    records[eid] = {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}
(out / "receipt.json").write_text(json.dumps({
    "gzipSha256": gz_hash,
    "xmlSha256": xml_hash,
    "familyCount": count,
    "selection": "Ten explicit review-family IDs plus all exact 粋 spelling families.",
    "entries": records,
    "serialization": "Complete parsed family with XML entities expanded by ElementTree; not an original XML byte slice.",
    "snapshot": "fa197b9370bb546a22e550997e9005304c63e038",
    "limits": "Dictionary evidence for adjudication, not a linguistic or native-quiz verdict."
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(f"Verified {count} pinned families; retained {len(families)} complete review families.")
print("Entry IDs: " + ", ".join(sorted(families)))
