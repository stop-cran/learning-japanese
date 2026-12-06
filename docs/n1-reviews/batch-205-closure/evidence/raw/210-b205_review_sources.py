"""Extract two complete review-context families without rewriting the initial packet."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b205-review-context-v1"
assert not OUT.exists(), OUT
pin = F / "n1-inputs" / "JMdict_e.gz"
digest = hashlib.sha256(pin.read_bytes()).hexdigest()
assert digest == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
original = ROOT / "docs" / "n1-sources" / "batch-205-jmdict.xml"
original_ids = {e.findtext("ent_seq") for e in ET.parse(original).getroot().findall("entry")}
assert len(original_ids) == 130
expected = {
    "1486250": {"written": {"琵琶"}, "reading": "びわ"},
    "1586930": {"written": {"杏", "杏子"}, "reading": "あんず"},
}
assert not set(expected) & original_ids
families = {}
with gzip.open(pin, "rb") as stream:
    for _, entry in ET.iterparse(stream, events=("end",)):
        if entry.tag != "entry":
            continue
        identity = entry.findtext("ent_seq")
        if identity in expected:
            assert identity not in families, identity
            wanted = expected[identity]
            assert {e.text for e in entry.findall("k_ele/keb")} == wanted["written"]
            assert wanted["reading"] in {e.text for e in entry.findall("r_ele/reb")}
            families[identity] = ET.tostring(entry, encoding="unicode")
        entry.clear()
assert set(families) == set(expected)
OUT.mkdir()
rows = []
for identity, text in sorted(families.items(), key=lambda p: int(p[0])):
    raw = text.encode("utf-8")
    (OUT / f"{identity}.xml").write_bytes(raw)
    rows.append({"entryId": identity, "sha256": hashlib.sha256(raw).hexdigest(),
                 "bytes": len(raw), "lines": len(text.splitlines()),
                 "serialization": "Complete ElementTree entry with resolved entities and original trailing whitespace."})
packet = ("<JMdict>\n" + "\n".join(families[i].strip() for i in sorted(families, key=int))
          + "\n</JMdict>\n").encode("utf-8")
repo_packet = ROOT / "docs" / "n1-sources" / "batch-205-review-jmdict.xml"
assert not repo_packet.exists(), repo_packet
repo_packet.write_bytes(packet)
(OUT / "complete-families.xml").write_bytes(packet)
record = {
    "pinGzipSha256": digest,
    "originalPacket": "docs/n1-sources/batch-205-jmdict.xml",
    "originalPacketSha256": hashlib.sha256(original.read_bytes()).hexdigest(),
    "originalFamilies": 130,
    "supplementPacket": "docs/n1-sources/batch-205-review-jmdict.xml",
    "supplementSha256": hashlib.sha256(packet).hexdigest(),
    "additionalFamilies": 2,
    "availableFamiliesAcrossBothPackets": 132,
    "entries": rows,
    "scope": "Two complete families for the biwa gloss and apricot/tree comparison. Not additional target-spelling selection, independent review, or evidence that all 132 families were freshly read.",
}
(OUT / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
