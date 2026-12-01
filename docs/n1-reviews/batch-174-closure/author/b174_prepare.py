"""Verify B174 references, freeze complete families, and convert pinned strokes."""
from pathlib import Path
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET

import n1lib
from b174_content import ADDITIONAL_FORMS, ADDITIONAL_IDS, BASE, MEMBERS, cards, words

root = Path.cwd()
files = Path(__file__).parent
out = files / "b174-evidence" / "final"
previous = json.loads((files / "b174-evidence" / "candidate-selection.json").read_bytes())
data = n1lib.build_jmdict_cache()
kc, wc = n1lib.load_cards()
missing_k = sorted({x for v in cards.values() for x in v[1] + v[2]} - set(kc) - set(MEMBERS))
missing_w = sorted({x for v in words.values() for x in v[6]} - set(wc) - set(words))
print(json.dumps({"missingKanjiReferences": missing_k, "missingWordReferences": missing_w}, ensure_ascii=False))
assert not missing_k and not missing_w
forms = set(previous["requestedForms"])
for v in words.values():
    forms.update(v[6])
    forms.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", v[7]))
for v in cards.values():
    forms.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", " ".join(v[4:7])))
for values in ADDITIONAL_FORMS.values():
    forms.update(values)
forms.update({"なぐる", "鈍感", "升"})
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in sorted(forms)
}
no_match = {k for k, v in by_form.items() if not v}
print(json.dumps({"unmatchedForms": sorted(no_match),
                  "additionalForms": {k: by_form[k] for v in ADDITIONAL_FORMS.values() for k in v}},
                 ensure_ascii=False))
assert {"敢う", "敢えず"} <= no_match <= {"敢う", "敢えず", "模擬面接"}, no_match
ids = sorted({eid for values in by_form.values() for eid in values}
             | {eid for values in ADDITIONAL_IDS.values() for eid in values})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash
import generate_strokes

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
out.mkdir(exist_ok=False)
(out / "selection.json").write_text(json.dumps({
    "schemaVersion": 1, "batch": "174", "entryIds": ids, "requestedForms": by_form,
    "limits": "Candidate and comparison families. No-match forms are not asserted as dictionary headwords; "
              "a nonempty match must still be checked for spelling, reading and sense restrictions."
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(out / "families.xml").write_bytes(packet)
parts, current, size = [], [], 0
new_entries = [e for e in ET.fromstring(packet) if e.findtext("ent_seq") not in previous["entryIds"]]
for entry in new_entries:
    text = ET.tostring(entry, encoding="unicode")
    length = len(text.encode("utf-8"))
    assert length < 18000
    if current and size + length > 18000:
        parts.append("\n".join(current))
        current, size = [], 0
    current.append(text)
    size += length
if current:
    parts.append("\n".join(current))
for i, text in enumerate(parts, 1):
    (out / f"new-families-{i}.txt").write_bytes(text.encode("utf-8"))
index = {row["kanji"]: row for row in json.loads((root / "docs/n1-sources/source-index.json").read_bytes())}
variants = json.loads((root / "tools/order_variants.json").read_bytes())
stroke_dir = out / "strokes"
stroke_dir.mkdir()
stroke_evidence = []
converter = Path(generate_strokes.__file__).read_bytes().replace(b"\r\n", b"\n")
for ch in MEMBERS:
    svg = generate_strokes.fetch_svg(ch).encode("utf-8")
    inventory = index[ch]["kanjivgInventory"]
    blob = hashlib.sha1(b"blob " + str(len(svg)).encode("ascii") + b"\0" + svg).hexdigest()
    assert blob == inventory["sha"] and len(svg) == inventory["size"], ch
    converted = generate_strokes.convert(ch, svg.decode("utf-8"))
    if ch in variants:
        converted["orderVariants"] = variants[ch]
    assert converted["strokeCount"] == len(converted["strokes"]) == index[ch]["metadata"]["strokes"], ch
    assert all(len(s["points"]) == generate_strokes.POINTS_PER_STROKE for s in converted["strokes"]), ch
    (stroke_dir / f"{ord(ch):05x}.svg").write_bytes(svg)
    payload = (json.dumps(converted, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
    (stroke_dir / f"{ch}.json").write_bytes(payload)
    stroke_evidence.append(dict(
        kanji=ch, revision=generate_strokes.KANJIVG_REVISION, gitBlob=blob, bytes=len(svg),
        sha256=hashlib.sha256(svg).hexdigest(), runtimeSha256=hashlib.sha256(payload).hexdigest(),
        dictionaryStrokeCount=index[ch]["metadata"]["strokes"], sourceStrokePaths=converted["strokeCount"],
        converterNormalizedSha256=hashlib.sha256(converter).hexdigest(), pointsPerStroke=generate_strokes.POINTS_PER_STROKE,
    ))
(out / "stroke-evidence.json").write_text(json.dumps(stroke_evidence, ensure_ascii=False, indent=2) + "\n", "utf-8")
labels = {
    ch: {"title": v[0], "distractors": {c: cards[c][0] if c in cards else kc[c][0]["title"] for c in v[1]},
         "exclusions": {c: cards[c][0] if c in cards else kc[c][0]["title"] for c in v[2]}}
    for ch, v in cards.items()
}
(out / "draft-kanji-options.json").write_text(json.dumps(labels, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(dict(base=BASE, completeFamilies=len(ids), newFamilies=len(new_entries),
                     boundedNewParts=len(parts), pinnedStrokes=len(stroke_evidence),
                     runtimePathsWritten=False), ensure_ascii=False))
