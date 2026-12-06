"""Capture complete pinned families for B204's inspected comparison articles."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
OUT = F / "b204-research-v2" / "additional-context"
PRIMARY = {
    "知恵": "1420530", "知能": "1420680", "頭脳": "1450900",
    "知識": "1420590", "頭": "1582310", "脳": "1470380",
    "理解": "1549910", "援助": "1176660", "修正": "1332130",
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


assert not OUT.exists()
pin = F / "n1-inputs" / "JMdict_e.gz"
digest = sha(pin.read_bytes())
assert digest == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
families, count = {}, 0
with gzip.open(pin, "rb") as stream:
    for _, entry in ET.iterparse(stream, events=("end",)):
        if entry.tag != "entry":
            continue
        count += 1
        eid = entry.findtext("ent_seq")
        if eid in set(PRIMARY.values()):
            assert eid not in families
            families[eid] = ET.tostring(entry, encoding="utf-8")
        entry.clear()
assert count == 219335 and set(families) == set(PRIMARY.values())
articles = []
for word, eid in PRIMARY.items():
    name = f"words/{word}.md"
    raw = subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)
    meta = yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])
    entry = ET.fromstring(families[eid])
    written = [e.findtext("keb") for e in entry.findall("k_ele")]
    readings = [e.findtext("reb") for e in entry.findall("r_ele")]
    assert meta["word"] in written and meta["reading"] in readings, (word, eid)
    reading = next(e for e in entry.findall("r_ele") if e.findtext("reb") == meta["reading"])
    restricted = [e.text for e in reading.findall("re_restr")]
    assert not restricted or word in restricted, (word, restricted)
    articles.append({"article": name, "gitSha256": sha(raw), "primaryEntryId": eid,
                     "primaryReading": meta["reading"], "metadata": meta})
OUT.mkdir()
for eid, raw in families.items():
    (OUT / f"{eid}.xml").write_bytes(raw)
record = {
    "baseCommit": BASE, "dictionaryGzipSha256": digest, "entriesScanned": count,
    "familyBindings": {eid: {"sha256": sha(raw), "bytes": len(raw)}
                       for eid, raw in families.items()},
    "articles": articles,
    "inspection": "Full comparison articles read before capture; this mechanical capture is not itself a full-family reading or semantic approval.",
}
(OUT / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"completeFamiliesCaptured": len(families), "entriesScanned": count,
                  "primaryIdentitiesVerified": len(articles)}, ensure_ascii=False))
