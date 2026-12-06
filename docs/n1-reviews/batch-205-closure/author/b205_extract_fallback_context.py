"""Bind complete comparison families before deciding any extra semantic guards."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
OUT = F / "b205-fallback-context-v1"
assert not OUT.exists()
pin = F / "n1-inputs" / "JMdict_e.gz"
digest = hashlib.sha256(pin.read_bytes()).hexdigest()
assert digest == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
peers = {
    "与える": "1544730", "実る": "1320850", "爽快": "1399530",
    "允可": "1627840", "許諾": "1232900", "肯定": "1281180",
    "可決": "1190810", "完成": "1211490", "満足": "1526860", "承認": "1349520",
}
focal = {"叶える": "1208880", "叶う": "1208870", "快哉": "1200030", "嘉納": "1617650"}
wanted = {**peers, **focal}
existing_packet = ROOT / "docs" / "n1-sources" / "batch-205-jmdict.xml"
existing = {e.findtext("ent_seq"): ET.tostring(e, encoding="unicode")
            for e in ET.parse(existing_packet).getroot().findall("entry")}
families = {}
matches = {word: [] for word in wanted}
with gzip.open(pin, "rb") as stream:
    for event, entry in ET.iterparse(stream, events=("end",)):
        if entry.tag != "entry":
            continue
        spellings = set(entry.findall("k_ele/keb"))
        matched = {e.text for e in spellings} & wanted.keys()
        if matched:
            identity = entry.findtext("ent_seq")
            families[identity] = ET.tostring(entry, encoding="unicode")
            for word in matched:
                matches[word].append(identity)
        entry.clear()
OUT.mkdir()
manifest = json.loads((ROOT / "manifest.json").read_bytes())
articles = []
for word, primary in wanted.items():
    assert primary in matches[word], (word, primary, matches[word])
    name = "words/" + word + ".md"
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    normalized = raw.replace(b"\r\n", b"\n")
    assert hashlib.sha256(normalized).hexdigest() == manifest["files"][name]
    meta = yaml.safe_load(normalized.decode("utf-8-sig").split("---", 2)[1])
    family = ET.fromstring(families[primary])
    assert any(r.findtext("reb") == meta["reading"] for r in family.findall("r_ele"))
    path = OUT / (word + ".md")
    path.write_bytes(raw)
    articles.append({"article": name, "word": word, "reading": meta["reading"],
                     "title": meta["title"], "role": "comparison" if word in peers else "focal-recheck",
                     "primaryFamily": primary, "completeMatchingFamilies": matches[word],
                     "rawSha256": hashlib.sha256(raw).hexdigest(),
                     "runtimeSha256": hashlib.sha256(normalized).hexdigest(),
                     "lines": len(raw.decode("utf-8").splitlines())})
for identity, text in families.items():
    (OUT / (identity + ".xml")).write_text(text, "utf-8", newline="\n")
new_ids = sorted(set(families) - set(existing), key=int)
for identity in set(families) & set(existing):
    assert ET.canonicalize(families[identity], strip_text=True) == ET.canonicalize(existing[identity], strip_text=True)
packet = "<JMdict>\n" + "\n".join(families[i].strip() for i in sorted(families, key=int)) + "\n</JMdict>\n"
(OUT / "complete-families.xml").write_text(packet, "utf-8", newline="\n")
record = {"pinGzipSha256": digest, "basePacketSha256": hashlib.sha256(existing_packet.read_bytes()).hexdigest(),
          "articles": articles, "completeFamilies": len(families), "additionalFamilyIds": new_ids,
          "reusedFamilyCheck": "XML canonical equality with strip_text=True; the original packet bytes are not rewritten.",
          "sourceScope": "Every complete pinned family matching these written forms, not gloss fragments.",
          "reviewScope": "Evidence preparation only. Extraction does not establish a semantic guard or count as reading."}
(OUT / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"articles": len(articles), "completeFamilies": len(families),
                  "additionalFamilyIds": new_ids,
                  "xmlLines": len(packet.splitlines()), "output": str(OUT)}, ensure_ascii=False))
