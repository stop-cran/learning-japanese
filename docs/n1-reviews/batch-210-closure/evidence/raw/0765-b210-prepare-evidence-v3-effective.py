"""Consolidate the inspected B210 families without changing the dictionary pin."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
OUT = F / "b210-prepared-v3"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


assert not OUT.exists()
paths = {"b210-research": "baseline.json", "b210-context": "receipt.json",
         "b210-context-supplement": "receipt.json", "b210-source-completion-v1": "receipt.json", "b210-peer-sources-v1": "receipt.json", "b210-peer-comparisons-v2": "receipt.json"}
records = {folder: json.loads((F / folder / name).read_bytes()) for folder, name in paths.items()}
pin = F / "n1-inputs" / "JMdict_e.gz"
gzip_hash = sha(pin.read_bytes())
assert gzip_hash == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
expected, per_capture = {}, {}
for folder, record in records.items():
    assert record["dictionaryGzipSha256"] == gzip_hash and record["entriesScanned"] == 219335
    hashes = record.get("familySha256")
    if hashes is None:
        hashes = {eid: row["sha256"] for eid, row in record["families"].items()}
    per_capture[folder] = len(hashes)
    for eid, digest in hashes.items():
        assert eid not in expected or expected[eid] == digest, (folder, eid)
        expected[eid] = digest
assert per_capture["b210-research"] == 83 and per_capture["b210-context"] == 30
inspection = json.loads((F / "b210-source-inspection-complete.json").read_bytes())
inspection["subsequentCompleteFamilyRead"] = {
    "entryId": "2085080", "bytes": 372,
    "sha256": "f933004e7c2c685eba6bc38b96cef520027b709c5f58bf3ccbae4dd94e691b5f",
    "observation": "The complete capture output was read: adverb ああ, like that/so, for something distant from both speaker and listener; no written 於 spelling and no interjection sense.",
    "scope": "Supports the precise distinction from interjection 1565440; not a new selected 於 reading or reuse of the demonstrative article."
}
assert records["b210-source-completion-v1"]["families"]["2085080"]["sha256"] == inspection["subsequentCompleteFamilyRead"]["sha256"]
assert inspection["supplementalFamilyIds"] == sorted(records["b210-context-supplement"]["families"], key=int)
inspection["reviewCorrectionFamilyReads"] = {
    "1343640": "署名: one noun/suru sense, signature/autograph; exact complete family printed and read.",
    "1168390": "印象: one noun sense, impression; retained article teaches the mental impression.",
    "1223210": "記号: one noun sense, sign/symbol/mark; complete family and retained representational-mark article read.",
    "1488700": "標識: sign/mark/marker/beacon and a separate linguistic marker sense; complete family and article read.",
    "1497710": "符号: sign/mark/symbol/code and a separate mathematical sign sense; complete family and article read.",
    "1535300": "目印: identifying mark/sign, landmark/guide, and archaic Edo-period trademark; complete family and article read."
}
captured, count = {}, 0


def capture(entry):
    global count
    count += 1
    eid = entry.findtext("ent_seq")
    if eid in expected:
        raw = ET.tostring(entry, encoding="utf-8")
        assert eid not in captured and sha(raw) == expected[eid], eid
        captured[eid] = raw


pending = None
with gzip.open(pin, "rb") as stream:
    for _, node in ET.iterparse(stream, events=("end",)):
        if pending is not None:
            capture(pending)
            pending.clear()
            pending = None
        if node.tag == "entry":
            pending = node
    if pending is not None:
        capture(pending)
assert count == 219335 and set(captured) == set(expected)
ids = sorted(captured, key=int)
packet = b'<?xml version="1.0" encoding="utf-8"?>\n<JMdict>\n'
packet += b"".join(captured[eid] for eid in ids) + b"</JMdict>\n"
assert [entry.findtext("ent_seq") for entry in ET.fromstring(packet)] == ids
OUT.mkdir()
(OUT / "families.xml").write_bytes(packet)
save("lexical-selection.json", {
    "dictionaryPin": "continuation-20261201", "sourceGzipSha256": gzip_hash,
    "entryIds": ids, "xmlSha256": sha(packet), "entriesScanned": count,
    "serialization": records["b210-research"]["serialization"],
    "membership": {"captures": per_capture, "distinctUnion": len(ids)},
    "entrySha256": {eid: sha(captured[eid]) for eid in ids},
    "inspection": inspection,
    "boundary": "Consolidation verifies previously inspected expanded ElementTree entries including parsed tails; it is not original XML byte slicing or a new linguistic review.",
})
publisher = json.loads((F / "b210-publisher-observations.json").read_bytes())
assert set(publisher["characters"]) == set("捷捺敦斐於")
publisher["reviewSealPeers"] = json.loads((F / "b210-peer-sources-v1" / "publisher-observations.json").read_bytes())
save("publisher-observations.json", publisher)
save("source-capture-bindings.json", {
    folder: {"record": name, "sha256": sha((F / folder / name).read_bytes())}
    for folder, name in paths.items()
})
print(json.dumps({"families": len(ids), "captureCounts": per_capture,
                  "packetSha256": sha(packet)}))
