"""Consolidate inspected B209 dictionary evidence without changing the frozen pin."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
OUT = F / "b209-prepared-v1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


assert not OUT.exists()
paths = {
    "b209-research": "baseline.json",
    "b209-context": "receipt.json",
    "b209-context-supplement-v2": "receipt.json",
}
records = {folder: json.loads((F / folder / name).read_bytes())
           for folder, name in paths.items()}
pin = F / "n1-inputs" / "JMdict_e.gz"
gzip_hash = sha(pin.read_bytes())
assert gzip_hash == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
expected, per_capture = {}, {}
for folder, record in records.items():
    assert record["dictionaryGzipSha256"] == gzip_hash
    assert record["entriesScanned"] == 219335
    hashes = record.get("familySha256")
    if hashes is None:
        hashes = {eid: row["sha256"] for eid, row in record["families"].items()}
    per_capture[folder] = len(hashes)
    for eid, digest in hashes.items():
        assert eid not in expected or expected[eid] == digest, (folder, eid)
        expected[eid] = digest
assert per_capture == {"b209-research": 50, "b209-context": 37,
                       "b209-context-supplement-v2": 6}
first_supplement = json.loads((F / "b209-context-supplement" / "receipt.json").read_bytes())
corrected = records["b209-context-supplement-v2"]
assert set(first_supplement["families"]) - set(corrected["families"]) == {"2853891"}
assert all(first_supplement["families"][eid] == row
           for eid, row in corrected["families"].items())
assert "2853891" not in expected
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
    "serialization": records["b209-research"]["serialization"],
    "membership": {"captures": per_capture, "distinctUnion": len(ids)},
    "entrySha256": {eid: sha(captured[eid]) for eid in ids},
    "inspection": (
        "The author read all 50 research and 37 comparison families in the original "
        "capture chunks. The six legitimate supplementary families were read in the "
        "first supplement, not reread here; the corrected capture has identical "
        "family hashes. Consolidation is byte verification, not a new linguistic review."
    ),
    "captureCorrection": (
        "The first supplemental scanner misread Kotobank URL identifier 2853891 as "
        "a JMdict citation and captured unrelated 近日公開. The scanner now removes "
        "URLs before finding citation IDs. The historical capture remains intact; "
        "the unrelated family is excluded from this consolidated evidence."
    ),
})
publisher = json.loads((F / "b209-publisher-observations.json").read_bytes())
assert set(publisher["characters"]) == set("恕悌惇惟惣慧")
save("publisher-observations.json", {
    "kind": publisher["kind"], "characters": publisher["characters"],
    "initialDraftObservations": publisher,
    "qualification": (
        "Initial pending-diagnostic wording is historical. Current native evidence "
        "is recorded separately in the author revision and does not change the "
        "headed publisher entries or the scope of their linguistic evidence."
    ),
    "limits": [
        "No fresh web fetch during consolidation; only paraphrases and short fragments.",
        "Dictionary recognition does not establish frequency, unrestricted substitution or naturalness of invented collocations.",
        "No independent review or Android/device evidence is implied.",
    ],
})
save("source-capture-bindings.json", {
    folder: {"record": name, "sha256": sha((F / folder / name).read_bytes())}
    for folder, name in paths.items()
})
print(json.dumps({"families": len(ids), "captureCounts": per_capture,
                  "packetSha256": sha(packet)}))
