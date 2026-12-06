"""Capture remaining literal guard evidence without declaring semantic approval."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
OUT = F / "b204-research-v3" / "guard-context"
PRIMARY = {
    "恩恵": "1183140", "おかげ": "1001640", "幸運": "1592930",
    "運": "1172610", "邦人": "1518250", "思い出す": "1309260",
    "思い付く": "1589330", "覚える": "1206050", "慕う": "1514910",
    "矯正": "1237800", "訂正": "1436710", "改正": "1200930",
    "改める": "1200750", "直す": "1599390", "改善": "1200960",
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
        if eid in PRIMARY.values():
            assert eid not in families
            families[eid] = ET.tostring(entry, encoding="utf-8")
        entry.clear()
assert count == 219335 and set(families) == set(PRIMARY.values())
articles, packets = [], []
for word, eid in PRIMARY.items():
    name = f"words/{word}.md"
    raw = subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)
    assert ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n") == raw.replace(b"\r\n", b"\n")
    meta = yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])
    entry = ET.fromstring(families[eid])
    written = [e.findtext("keb") for e in entry.findall("k_ele")]
    matches = [r for r in entry.findall("r_ele") if r.findtext("reb") == meta["reading"]]
    assert len(matches) == 1
    restrictions = [e.text for e in matches[0].findall("re_restr")]
    if word != meta["reading"]:
        assert word in written and (not restrictions or word in restrictions), word
    else:
        assert word == "おかげ" and not meta["kanji"] and not restrictions
    articles.append({
        "article": name, "gitSha256": sha(raw), "primaryEntryId": eid,
        "primaryReading": meta["reading"], "metadata": meta,
    })
    destination = OUT / "articles" / (word + ".md")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    packets.append(
        f"ARTICLE {name} at {BASE}\n{raw.decode('utf-8')}\n"
        f"COMPLETE FAMILY {eid}\n{families[eid].decode('utf-8')}\n"
    )
for eid, raw in families.items():
    (OUT / f"{eid}.xml").write_bytes(raw)
for offset in range(0, len(packets), 5):
    (OUT / f"review-packet-{offset // 5 + 1}.txt").write_text(
        "\n".join(packets[offset:offset + 5]), "utf-8", newline="\n"
    )
record = {
    "baseCommit": BASE, "dictionaryGzipSha256": digest, "entriesScanned": count,
    "familyBindings": {
        eid: {"sha256": sha(raw), "bytes": len(raw)} for eid, raw in families.items()
    },
    "articles": articles,
    "inspection": "Exact full-family and unchanged-base article capture. Mechanical compatibility is not semantic identity, a human read, guard approval or native execution.",
}
(OUT / "inventory.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
print(json.dumps({
    "familiesCaptured": len(families), "articlesCaptured": len(articles),
    "entriesScanned": count, "readerPackets": 3, "semanticApproval": False,
}))
