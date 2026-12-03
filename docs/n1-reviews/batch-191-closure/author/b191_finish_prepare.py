"""Finish only the B191 inventories after the missing 龍 link was corrected."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import n1lib
from b191_content import BASE, MEMBERS, ORIGINS, REUSES, cards, words

root = Path.cwd()
files = Path(__file__).parent
out = files / "b191-evidence" / "final"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not (out / "affected-baseline-kanji.json").exists()
assert not (out / "referenced-baseline-words.json").exists()
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

selection = json.loads((out / "selection.json").read_bytes())
packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), selection["entryIds"])
assert packet == (out / "families.xml").read_bytes()
assert len(ET.fromstring(packet)) == len(selection["entryIds"]) == 171
index = {row["kanji"]: row for row in json.loads(
    (root / "docs" / "n1-sources" / "source-index.json").read_bytes())}
external = json.loads((files / "b191-external-observations.json").read_bytes())
assert external["componentReadings"]["龍"]["reading"] == "りゅう"
strokes = json.loads((out / "stroke-evidence.json").read_bytes())
assert [row["kanji"] for row in strokes] == MEMBERS
for row in strokes:
    ch = row["kanji"]
    svg = (out / "strokes" / f"{ord(ch):05x}.svg").read_bytes()
    payload = (out / "strokes" / f"{ch}.json").read_bytes()
    assert hashlib.sha256(svg).hexdigest() == row["sha256"]
    assert hashlib.sha256(payload).hexdigest() == row["runtimeSha256"]
    assert hashlib.sha1(b"blob " + str(len(svg)).encode() + b"\0" + svg).hexdigest() == index[ch]["kanjivgInventory"]["sha"]
    assert len(svg) == index[ch]["kanjivgInventory"]["size"]
    converted = json.loads(payload)
    assert converted["strokeCount"] == len(converted["strokes"]) == index[ch]["metadata"]["strokes"]
    assert all(len(s["points"]) == row["pointsPerStroke"] for s in converted["strokes"])
    assert not (root / "kanji" / f"{ch}.md").exists()

kc, wc = n1lib.load_cards()
needed = {c for word in words for c in re.findall("[一-鿿]", word)}
needed.update(c for row in REUSES.values() for c in re.findall("[一-鿿]", row["spelling"]))
needed.update(c for word in REUSES for c in wc[word][0]["kanji"])
needed.update(c for row in cards.values() for c in row[1] + row[2])
needed.update(c for row in words.values() for c in re.findall(r"@([一-鿿])", row[7]))
needed.update(c for row in cards.values() for c in re.findall(r"@([一-鿿])", " ".join(row[4:7])))
needed.update(c for row in ORIGINS.values() for c in re.findall(r"@([一-鿿])", row[2]))
assert needed - set(MEMBERS) <= kc.keys()
referenced = set(REUSES)
for row in words.values():
    referenced.update(row[6])
    referenced.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", row[7]))
for row in cards.values():
    referenced.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", " ".join(row[4:7])))
    for text, _ in row[7].values():
        referenced.update(re.findall(r"&([ぁ-ヿ一-鿿]+)", text))
assert referenced <= set(wc) | set(words)
baseline_kanji = sorted(needed - set(MEMBERS))
baseline_words = sorted(referenced - set(words))
for name, data in [("affected-baseline-kanji", baseline_kanji), ("referenced-baseline-words", baseline_words)]:
    (out / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False) + "\n", "utf-8")
print(json.dumps(dict(base=BASE, completeFamilies=171, addedFamiliesRead=45,
                     verifiedStrokes=len(strokes), baselineKanji=baseline_kanji,
                     baselineWords=baseline_words, runtimePathsWritten=False), ensure_ascii=False))
