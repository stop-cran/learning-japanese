"""Freeze final B173 source families and generate pinned strokes off runtime paths."""
from pathlib import Path
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET

import n1lib
from b173_content import BASE, MEMBERS, cards, words

root = Path.cwd()
files = Path(__file__).parent
out = files / "b173-evidence" / "final"
previous = json.loads((files / "b173-evidence" / "expanded" / "selection.json").read_bytes())
data = n1lib.build_jmdict_cache()
forms = set(previous["requestedForms"]) | {"指す", "示す"}
for value in words.values():
    forms.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", value[7]))
for value in cards.values():
    forms.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", " ".join(value[4:7])))
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in sorted(forms)
}
assert {k for k, v in by_form.items() if not v} == {"摂める", "摂ねる"}
ids = sorted({eid for values in by_form.values() for eid in values})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash
import generate_strokes

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
out.mkdir(exist_ok=False)
(out / "selection.json").write_text(json.dumps({
    "schemaVersion": 1, "batch": "173", "entryIds": ids, "requestedForms": by_form,
    "limits": "No-match forms are search observations only; no such spelling is taught."
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
(out / "families.xml").write_bytes(packet)
new_entries = [e for e in ET.fromstring(packet) if e.findtext("ent_seq") not in previous["entryIds"]]
supplement = "\n".join(ET.tostring(e, encoding="unicode") for e in new_entries)
assert len(supplement.encode("utf-8")) < 18000
(out / "new-families.txt").write_bytes(supplement.encode("utf-8"))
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
print(json.dumps(dict(base=BASE, completeFamilies=len(ids), newFamilies=len(new_entries),
                     pinnedStrokes=len(stroke_evidence), runtimePathsWritten=False), ensure_ascii=False))
