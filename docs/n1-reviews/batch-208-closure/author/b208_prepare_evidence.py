"""Consolidate the already inspected B208 source families under the unchanged pin."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
OUT = F / "b208-prepared-v1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


assert not OUT.exists()
records = {
    name: json.loads((F / name / file).read_bytes())
    for name, file in [
        ("b208-research", "baseline.json"), ("b208-context", "receipt.json"),
        ("b208-context-supplement", "receipt.json"), ("b208-additional-sources", "receipt.json"),
    ]
}
pin = F / "n1-inputs" / "JMdict_e.gz"
gzip_hash = sha(pin.read_bytes())
expected, per_capture = {}, {}
for name, record in records.items():
    assert record.get("dictionaryGzipSha256", record.get("gzipSha256")) == gzip_hash
    assert record["entriesScanned"] == 219335
    hashes = record.get("familySha256")
    if hashes is None:
        hashes = {eid: row["sha256"] for eid, row in record["families"].items()}
    per_capture[name] = len(hashes)
    for eid, digest in hashes.items():
        assert eid not in expected or expected[eid] == digest, (name, eid)
        expected[eid] = digest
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
    "serialization": records["b208-research"]["serialization"],
    "membership": {"captures": per_capture, "distinctUnion": len(ids)},
    "entrySha256": {eid: sha(captured[eid]) for eid in ids},
    "inspection": (
        "The author read the complete captured research, comparison, supplemental and "
        "correction families. All four original capture records remain intact. "
        "This consolidated hash-bound packet is not independent linguistic review "
        "and does not establish naturalness for an invented collocation."
    ),
})
original = json.loads((F / "b208-publisher-observations.json").read_bytes())
correction = json.loads((F / "b208-publisher-observations-correction.json").read_bytes())
characters = {}
for row in original["observations"]:
    if "/kanji/" in row.get("url", ""):
        characters[row["subject"]] = {
            **row,
            "qualifiedUse": "Attributed publisher account, not a universal historical classification or a source of personal-name readings.",
        }
assert set(characters) == set("巴巽庄弘彦彬")
save("publisher-observations.json", {
    "kind": "Author observations: paraphrases and short identifying fragments, not full scraped entries.",
    "characters": characters, "original": original, "correction": correction,
    "limits": [
        "Publisher observations refer to the actual headed entries read during B208 source work, not a fresh fetch during consolidation.",
        "Recognized spellings/readings do not prove frequency, independent-word use, or unrestricted substitution.",
        "彦's competing formation accounts remain explicitly attributed; the uninspected gaiji quotation is not used.",
    ],
})
save("source-capture-bindings.json", {
    name: {"record": "baseline.json" if name == "b208-research" else "receipt.json",
           "sha256": sha((F / name / ("baseline.json" if name == "b208-research" else "receipt.json")).read_bytes())}
    for name in records
})
print(json.dumps({"families": len(ids), "captureCounts": per_capture,
                  "packetSha256": sha(packet)}))
