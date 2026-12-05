"""Preserve the complete pinned word family and bounded current source observations."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
source = F / "n1-inputs" / "JMdict_e.gz"
with source.open("rb") as s:
    gzsha = hashlib.file_digest(s, "sha256").hexdigest()
assert gzsha == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
with gzip.open(source, "rb") as s:
    xmlsha = hashlib.file_digest(s, "sha256").hexdigest()
assert xmlsha == "8e1c2077467b19554cfeb6def63a7bebfca0e81fe831a13706c24fe062f03d20"
with gzip.open(source, "rb") as s:
    it = ET.iterparse(s, events=("start", "end"))
    _, root = next(it)
    for event, elem in it:
        if event != "end" or elem.tag != "entry":
            continue
        if elem.findtext("ent_seq") == "1594520":
            family = ET.tostring(elem, encoding="utf-8")
            break
        root.clear()
    else:
        raise AssertionError("Missing complete JMdict family 1594520")
out = F / "issue73-sources"
out.mkdir()
(out / "jmdict-1594520.xml").write_bytes(family)
record = {
    "sourcePin": "docs/n1-sources/continuation-20261201-inputs.json",
    "gzipSha256": gzsha,
    "xmlSha256": xmlsha,
    "family": {"id": 1594520, "sha256": hashlib.sha256(family).hexdigest(),
               "note": "Complete entry; XML entities expanded by ElementTree, not raw source bytes."},
    "freshInspections": [
        {"url": "https://www.kanjipedia.jp/kotoba/0002576700",
         "scope": "Actual 搾る entry, heading and reading; pressure-based extraction plus additional senses. Supports the lemma, not an absolute prohibition on 絞る."},
        {"url": "https://www.kanjipedia.jp/kanji/0002575900",
         "scope": "Actual 搾 character entry identifies the hand component. The proposed note concerns modern visible shape, not a new historical classification."}
    ],
    "existingEvidence": [
        "kanji/搾.md: hand radical 手 displayed as 扌, linked target word.",
        "kanji/絞.md: thread radical 糸 at left, linked target word.",
        "docs/n1-sources/batch-173-progress.json: existing spelling overlap qualification remains unchanged."
    ],
    "limits": [
        "No new corpus-frequency claim or example sentence.",
        "The inherited lemon overlap statement is not newly corpus-attested; the full dictionary's spelling preferences are not absolute sense restrictions.",
        "English and Russian refer to app UI strings; the EN corpus remains English."
    ]
}
(out / "source-record.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(family.decode())
