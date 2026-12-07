"""Preserve the newly needed signing comparison and short publisher observations."""
from datetime import datetime, timezone
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
OUT = F / "b210-peer-sources-v1"
pin = F / "n1-inputs" / "JMdict_e.gz"
digest = lambda raw: hashlib.sha256(raw).hexdigest()
expected = "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
assert not OUT.exists() and digest(pin.read_bytes()) == expected
pending, captured, count = None, [], 0


def inspect(entry):
    global count
    count += 1
    if entry.findtext("ent_seq") == "1343640":
        captured.append(ET.tostring(entry, encoding="utf-8"))


with gzip.open(pin, "rb") as stream:
    for _, node in ET.iterparse(stream, events=("end",)):
        if pending is not None:
            inspect(pending)
            pending.clear()
            pending = None
        if node.tag == "entry":
            pending = node
    if pending is not None:
        inspect(pending)
assert count == 219335 and len(captured) == 1
raw, = captured
OUT.mkdir()
(OUT / "1343640.xml").write_bytes(raw)
record = {
    "dictionaryGzipSha256": expected, "entriesScanned": count,
    "families": {"1343640": {"sha256": digest(raw), "bytes": len(raw)}},
    "reason": "The two proposed seal peers use the dictionary's signing-and-stamping example and compare the actual retained 署名 article. Its full family was not in the initial 114-family packet.",
    "serialization": "Complete expanded ElementTree entry with its parsed tail, not an original XML byte slice.",
    "existingPeerFamilies": {
        "1180480": "Already captured and read in the initial packet: 押印, おういん, news2/nf32 on the spelling and reading, one action sense; no spelling/reading flags.",
        "1459700": "Already captured and read in the initial packet: 捺印, なついん, untagged and unflagged, one JMdict action sense, cross-reference to 押印.",
    },
    "inspection": "New capture is printed in full below for inspection; this record is not an independent review.",
}
(OUT / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                 "utf-8", newline="\n")
observations = {
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "method": "Fresh direct web_fetch of the actual headed Kotobank pages; notes paraphrase the definitions and retain only short cited examples, not full publisher entries or pages.",
    "entries": [
        {
            "word": "押印", "reading": "おういん",
            "url": "https://kotobank.jp/word/%E6%8A%BC%E5%8D%B0-448724",
            "heading": "Digital Daijisen: おう‐いん〔アフ‐〕【押印】",
            "observations": [
                "The noun/suru entry describes pressing a seal and points to 捺印.",
                "The attested example follows signing. It is not evidence that 押印 excludes a handwritten signature.",
                "A historical note relates the term's adoption to the standard-use-kanji changes; no procedural or frequency rule is inferred.",
                "Nihon Kokugo Daijiten separately defines the same seal-pressing action.",
            ],
            "shortAttestedExample": "署名して押印する",
        },
        {
            "word": "捺印", "reading": "なついん",
            "url": "https://kotobank.jp/word/%E6%8D%BA%E5%8D%B0-588908",
            "heading": "Digital Daijisen: なつ‐いん【×捺印】",
            "observations": [
                "The noun/suru entry describes pressing a seal and also the resulting impression; it cross-refers to 押印.",
                "The new card's practice label can select the action without denying the separate recognition sense.",
                "Nihon Kokugo Daijiten also includes the act and resulting mark.",
                "The heading's character-list marker is not a new JMdict rare-form flag or a measured frequency statement.",
            ],
            "shortAttestedExample": "契約書に捺印する",
        },
    ],
    "limits": "Current headed source observations, not pinned publisher pages, legal advice, naturalness certification of new original examples, or independent approval.",
}
(OUT / "publisher-observations.json").write_text(
    json.dumps(observations, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(raw.decode(), end="")
print(json.dumps({"entryId": "1343640", "sha256": digest(raw), "bytes": len(raw)}))
