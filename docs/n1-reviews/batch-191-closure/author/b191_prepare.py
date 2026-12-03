"""Expand B191's complete families and verify pinned strokes off runtime."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import n1lib
from b191_content import (
    ADDITIONAL_FORMS, ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, MEMBERS,
    ORIGINS, REUSES, WORD_EXTRA_FORMS, cards, words,
)

root = Path.cwd()
files = Path(__file__).parent
out = files / "b191-evidence" / "final"
previous = json.loads((files / "b191-evidence" / "candidate-selection.json").read_bytes())
assert len(previous["entryIds"]) == 126
data = n1lib.build_jmdict_cache()
kc, wc = n1lib.load_cards()
missing_k = sorted({x for v in cards.values() for x in v[1] + v[2]} - set(kc) - set(MEMBERS))
missing_w = sorted({x for v in words.values() for x in v[6]} - set(wc) - set(words))
print(json.dumps({"missingKanjiReferences": missing_k, "missingWordReferences": missing_w}, ensure_ascii=False))
assert not missing_k and not missing_w
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
forms = {form for form in previous["requestedForms"] if not form.startswith("rejected-reuse:")}
referenced_words = set(REUSES)
for value in words.values():
    referenced_words.update(value[6])
    referenced_words.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", value[7]))
for value in cards.values():
    referenced_words.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", " ".join(value[4:7])))
    for text, _ in value[7].values():
        referenced_words.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", text))
assert referenced_words <= set(wc) | set(words)
forms.update(referenced_words)
for collection in (ADDITIONAL_FORMS, CARD_EXTRA_FORMS, WORD_EXTRA_FORMS):
    for values in collection.values():
        forms.update(values)
forms.update(REUSES)
forms.update(row["spelling"] for row in REUSES.values())
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in sorted(forms)
}
no_match = {key for key, value in by_form.items() if not value}
allowed_no_match = {form for form, ids in previous["requestedForms"].items() if not ids}
print(json.dumps({"unmatchedForms": sorted(no_match),
                  "additionalForms": {key: by_form[key] for values in ADDITIONAL_FORMS.values() for key in values}},
                 ensure_ascii=False))
assert no_match <= allowed_no_match, no_match - allowed_no_match
ids = sorted(set(previous["entryIds"]) | {eid for values in by_form.values() for eid in values}
             | {eid for values in ADDITIONAL_IDS.values() for eid in values}
             | {eid for value in cards.values() for _, entries in value[7].values() for eid in entries})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash
import generate_strokes

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
out.mkdir(exist_ok=False)
(out / "selection.json").write_text(json.dumps({
    "schemaVersion": 1, "batch": "191", "entryIds": ids, "requestedForms": by_form,
    "previousInspection": {"completeFamiliesRead": 126, "boundedParts": 6},
    "newNoMatch": {},
    "limits": "The 126 complete initial families were inspected; added families still require full reads. "
              "No-match forms are not asserted as dictionary headwords. Nonempty matches still require "
              "spelling, reading, sense and restriction inspection."
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(out / "families.xml").write_bytes(packet)
parts, current, size = [], [], 0
new_entries = [entry for entry in ET.fromstring(packet) if entry.findtext("ent_seq") not in previous["entryIds"]]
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
index = {row["kanji"]: row for row in json.loads((root / "docs" / "n1-sources" / "source-index.json").read_bytes())}
variants = json.loads((root / "tools" / "order_variants.json").read_bytes())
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
    assert all(len(stroke["points"]) == generate_strokes.POINTS_PER_STROKE for stroke in converted["strokes"]), ch
    (stroke_dir / f"{ord(ch):05x}.svg").write_bytes(svg)
    payload = (json.dumps(converted, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
    (stroke_dir / f"{ch}.json").write_bytes(payload)
    stroke_evidence.append(dict(
        kanji=ch, revision=generate_strokes.KANJIVG_REVISION, gitBlob=blob, bytes=len(svg),
        sha256=hashlib.sha256(svg).hexdigest(), runtimeSha256=hashlib.sha256(payload).hexdigest(),
        dictionaryStrokeCount=index[ch]["metadata"]["strokes"], sourceStrokePaths=converted["strokeCount"],
        converterNormalizedSha256=hashlib.sha256(converter).hexdigest(),
        pointsPerStroke=generate_strokes.POINTS_PER_STROKE,
    ))
(out / "stroke-evidence.json").write_text(json.dumps(stroke_evidence, ensure_ascii=False, indent=2) + "\n",
                                         "utf-8", newline="\n")
labels = {
    ch: {"title": value[0],
         "distractors": {c: cards[c][0] if c in cards else kc[c][0]["title"] for c in value[1]},
         "exclusions": {c: cards[c][0] if c in cards else kc[c][0]["title"] for c in value[2]}}
    for ch, value in cards.items()
}
(out / "draft-kanji-options.json").write_text(json.dumps(labels, ensure_ascii=False, indent=2) + "\n",
                                             "utf-8", newline="\n")
needed = {c for word in words for c in re.findall("[一-鿿]", word)}
needed.update(c for row in REUSES.values() for c in re.findall("[一-鿿]", row["spelling"]))
needed.update(c for word in REUSES for c in wc[word][0]["kanji"])
needed.update(c for row in cards.values() for c in row[1] + row[2])
needed.update(c for row in words.values() for c in re.findall(r"@([一-鿿])", row[7]))
needed.update(c for row in cards.values() for c in re.findall(r"@([一-鿿])", " ".join(row[4:7])))
needed.update(c for row in ORIGINS.values() for c in re.findall(r"@([一-鿿])", row[2]))
assert needed - set(MEMBERS) <= kc.keys()
(out / "affected-baseline-kanji.json").write_text(json.dumps(sorted(needed - set(MEMBERS)), ensure_ascii=False) + "\n", "utf-8")
(out / "referenced-baseline-words.json").write_text(json.dumps(sorted(referenced_words - set(words)), ensure_ascii=False) + "\n", "utf-8")
print(json.dumps(dict(base=BASE, completeFamilies=len(ids), newFamilies=len(new_entries),
                     boundedNewParts=len(parts), pinnedStrokes=len(stroke_evidence),
                     baselineKanji=sorted(needed - set(MEMBERS)),
                     baselineWords=sorted(referenced_words - set(words)),
                     runtimePathsWritten=False), ensure_ascii=False))
