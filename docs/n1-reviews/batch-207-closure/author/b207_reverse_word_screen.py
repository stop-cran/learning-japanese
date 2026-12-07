"""Screen all retained word identities for the six new reading donors."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"
OUT = F / "b207-reverse-word-screen.json"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import lexical_pair, metadata_and_hint

sha = lambda raw: hashlib.sha256(raw).hexdigest()


def kana(value):
    return "".join(chr(ord(c)-0x60) if "\u30a1" <= c <= "\u30f6" else c
                   for c in unicodedata.normalize("NFKC", value))


assert not OUT.exists()
before = json.loads(subprocess.check_output(["git", "show", BASE + ":manifest.json"]))
current_raw = (ROOT / "manifest.json").read_bytes()
current = json.loads(current_raw)
all_words = {}
for name, digest in current["files"].items():
    if name.startswith("words/") and name.endswith(".md"):
        raw = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        assert sha(raw) == digest
        meta, _ = metadata_and_hint(raw.decode())
        all_words[meta["word"]] = {"article": name, "reading": meta["reading"], "sha256": digest}
assert len(all_words) == 5818
retained = {w: r for w, r in all_words.items() if r["article"] in before["files"]}
added = {w: r for w, r in all_words.items() if r["article"] not in before["files"]}
assert len(retained) == 5812 and len(added) == 6
donors = {kana(r["reading"]) for r in added.values()}
pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
scanned, relevant_families, cases = 0, [], []
with gzip.open(pin, "rb") as stream:
    for _, entry in ET.iterparse(stream, events=("end",)):
        if entry.tag != "entry":
            continue
        scanned += 1
        readings = {r.text for r in entry.findall("r_ele/reb")}
        overlap = {r for r in readings if kana(r) in donors}
        if overlap:
            relevant_families.append(entry.findtext("ent_seq"))
            for written in entry.findall("k_ele/keb"):
                if written.text not in retained:
                    continue
                row = retained[written.text]
                if not lexical_pair(entry, written.text, row["reading"]):
                    continue
                for alternative in sorted(overlap):
                    if kana(alternative) != kana(row["reading"]) and lexical_pair(entry, written.text, alternative):
                        cases.append({"word": written.text, "primaryReading": row["reading"],
                                      "candidateWrongReading": alternative, "entryId": entry.findtext("ent_seq")})
        entry.clear()
assert scanned == 219335
report = {
    "baseCommit": BASE, "contentVersion": current["contentVersion"],
    "currentManifestSha256": sha(current_raw), "dictionaryGzipSha256": sha(pin.read_bytes()),
    "dictionaryEntriesScanned": scanned, "retainedWords": len(retained),
    "newWords": added, "newDonorReadingKeys": sorted(donors),
    "matchedFamilyIds": relevant_families, "potentialRetainedTargets": cases,
    "method": "Join every new normalized whole-word reading against all complete pinned families, then check both the retained primary spelling/reading and alternative reading under form restrictions. Do not discard a family just because it has search-only or sense-local flags.",
    "limits": [
        "A source-screening result, not a new JVM execution or independent linguistic review.",
        "Only newly added whole-word reading donors and the 5812 retained primary identities. This does not clear existing 峰/ね, sources outside the pin, kana-primary reinterpretations or arbitrary semantic ambiguities.",
        "If a potential target is found, its complete family and actual native options require investigation before acceptance.",
    ],
}
OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"retainedWords": len(retained), "newReadings": len(donors),
                  "matchedFamilies": len(relevant_families), "potentialTargets": cases}, ensure_ascii=False))
assert not cases, "Investigate the newly introduced candidate readings"
