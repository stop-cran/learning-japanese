"""Preserve bounded evidence for the initial spelling and collocation findings."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

F = Path(__file__).parent
snapshot = "39c357fdff8467546d66eb18c2460b8c25e2408a"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda name: subprocess.check_output(["git", "show", snapshot + ":" + name])
dictionary_raw = git("docs/n1-sources/batch-201-jmdict.xml")
dictionary = ET.fromstring(dictionary_raw)
families = {entry.findtext("ent_seq"): entry for entry in dictionary}
agaru, futtou = families["1352290"], families["1501720"]
assert agaru.findall("sense")[5].findtext("s_inf") == "occ. as 騰る in ref. to money"
assert "soaring (of prices)" in [e.text for e in futtou.findall("sense")[2].findall("gloss")]
external_raw = git("docs/n1-sources/batch-201-external-evidence.json")


def rows(value):
    if isinstance(value, dict):
        yield value
        for nested in value.values():
            yield from rows(nested)
    elif isinstance(value, list):
        for nested in value:
            yield from rows(nested)


inspection, = (
    row for row in rows(json.loads(external_raw))
    if row.get("form") == "沸騰" and "inspectionTextSha256" in row
)
prepared = F / "b201-evidence" / "usage" / "沸騰-inspection.txt"
prepared_raw = prepared.read_bytes()
assert sha(prepared_raw) == inspection["inspectionTextSha256"]
lines = prepared_raw.decode("utf-8").splitlines()
quote = "株価が沸騰する"
assert lines[0] == "デジタル大辞泉" and quote in lines[6]
assert inspection["inspection"]["linesRead"] == [1, 38]
out = F / ("b201-correctness-evidence-" + snapshot[:12])
assert not out.exists()
out.mkdir()
family_root = ET.Element("JMdict")
family_root.extend([agaru, futtou])
payloads = {
    "families.xml": ET.tostring(family_root, encoding="utf-8", xml_declaration=True) + b"\n",
    "source-evidence.json": (json.dumps({
        "snapshot": snapshot,
        "dictionarySourcePath": "docs/n1-sources/batch-201-jmdict.xml",
        "dictionarySourceSha256": sha(dictionary_raw),
        "completeFamilies": ["1352290", "1501720"],
        "spellingEvidence": {
            "entry": "1352290", "sense": 6,
            "reading": "あがる", "senseNote": agaru.findall("sense")[5].findtext("s_inf"),
            "distinction": "The k_ele spelling 騰がる has the rarely-used-kanji-form flag. Separately, sense 6's note explicitly attests occasional 騰る for money. The latter is not an unrestricted new k_ele spelling or permission to replace every 上がる use.",
        },
        "collocationEvidence": {
            "dictionary": "Digital Daijisen via Kotobank",
            "url": inspection["url"], "heading": "ふっ‐とう【沸騰】", "sense": 3,
            "shortAttestedExample": quote,
            "originalRetrieval": inspection["retrievedAt"],
            "originalResponseSha256": inspection["responseSha256"],
            "preparedTextSha256": sha(prepared_raw),
            "preparedTextExampleLine": 7,
            "originalInspectedRange": [1, 38],
            "freshRecheck": "On 2026-12-05 the writer re-read prepared lines 1-38 and fetched the canonical URL with functions.web_fetch (max_length 12000). The complete headed Digital Daijisen entry in the returned prefix contains this exact example in sense 3. The multi-dictionary page was truncated later; no claim to a fresh complete-page read.",
            "implication": "The exact predicate collocation is dictionary-attested, not inferred merely from the soaring-price sense. This establishes recognition/natural dictionary use, not frequency, defaultness or a corpus comparison with 高騰.",
        },
        "limits": [
            "Prepared proprietary dictionary text and the full fetched page are not copied into this packet; only one short cited example is retained.",
            "This is writer evidence for later same-reviewer confirmation, not a second independent review or a replacement for the initial report.",
            "No learner text or quiz/header fields were changed while producing this evidence."
        ],
    }, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
}
for name, raw in payloads.items():
    (out / name).write_bytes(raw)
inventory = {
    name: {"sha256": sha(raw), "bytes": len(raw), "lines": len(raw.decode().splitlines())}
    for name, raw in payloads.items()
}
(out / "inventory.json").write_text(json.dumps(inventory, indent=2) + "\n", "utf-8")
print(json.dumps({
    "snapshot": snapshot, "completeFamilies": 2, "shortExample": quote,
    "preparedTextExampleLine": 7, "inventorySha256": sha((out / "inventory.json").read_bytes()),
}, ensure_ascii=False))
