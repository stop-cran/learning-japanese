"""Consolidate the pinned B207 families without re-labelling prior captures."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
OUT = F / "b207-prepared-v1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


assert not OUT.exists()
research = json.loads((F / "b207-research" / "baseline.json").read_bytes())
context = json.loads((F / "b207-context" / "receipt.json").read_bytes())
pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == research["dictionaryGzipSha256"] == context["dictionaryGzipSha256"]
expected = dict(research["familySha256"])
for eid, row in context["families"].items():
    assert eid not in expected or expected[eid] == row["sha256"]
    expected[eid] = row["sha256"]
wanted = set(expected) | {"1217050"}
captured, count = {}, 0


def capture(entry):
    global count
    count += 1
    eid = entry.findtext("ent_seq")
    if eid in wanted:
        raw = ET.tostring(entry, encoding="utf-8")
        assert eid not in captured
        assert eid not in expected or sha(raw) == expected[eid], eid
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
assert count == 219335 and set(captured) == wanted
ids = sorted(captured, key=int)
packet = b'<?xml version="1.0" encoding="utf-8"?>\n<JMdict>\n'
packet += b"".join(captured[eid] for eid in ids) + b"</JMdict>\n"
assert [e.findtext("ent_seq") for e in ET.fromstring(packet)] == ids
OUT.mkdir()
(OUT / "families.xml").write_bytes(packet)
(OUT / "1217050.xml").write_bytes(captured["1217050"])
save("lexical-selection.json", {
    "dictionaryPin": "continuation-20261201",
    "sourceGzipSha256": sha(pin.read_bytes()), "entryIds": ids,
    "xmlSha256": sha(packet), "entriesScanned": count,
    "serialization": research["serialization"],
    "membership": {
        "targetResearch": len(research["familySha256"]),
        "comparisonContext": len(context["families"]),
        "overlap": len(set(research["familySha256"]) & set(context["families"])),
        "additionalComparison": ["1217050"], "distinctUnion": len(ids),
    },
    "entrySha256": {eid: sha(captured[eid]) for eid in ids},
    "inspection": (
        "Complete families retained, not snippets. The author inspected selected support families, "
        "reference-reading families, and the captured comparison families, including restrictions "
        "and sense-local flags. Capturing all nine investigated rows does not certify every unused "
        "family or establish naturalness for an invented collocation."
    ),
})
save("publisher-observations.json", {
    "kind": "Author observations; paraphrases and short identifying fragments, not full scraped entries.",
    "characters": {
        "尭": {"url": "https://www.kanjipedia.jp/kanji/0001561900",
              "observation": "Shinjigen describes height/nobility and the legendary Chinese ruler. Older 堯 combines 兀 and sound component 垚; modern 尭 is abbreviated.",
              "qualifiedUse": "Historical components need not all be visible in the abbreviated glyph. No personal-name reading is selected."},
        "峻": {"url": "https://www.kanjipedia.jp/kanji/0003235100",
              "observation": "山 plus sound component 夋; steep/high, severe/strict and large/great senses. The phonetic is an image, directly inspected.",
              "phoneticImageSha256": "dcb9effe2da59899476d03603f558d50890c3110b5bfb704722166295ce13603",
              "additionalRecognizedReadings": ["きびしい", "おおきい"],
              "qualifiedUse": "Supplemental recognition readings inform conservative safety probes, not changes to the frozen metadata."},
        "嵩": {"url": "https://www.kanjipedia.jp/kanji/0003781100",
              "observation": "Meaning compound 山 plus 高, connected to mountain height; bulk/amount and increasing quantity. Both スウ and シュウ are listed.",
              "qualifiedUse": "No modern example of an unselected on reading is manufactured. Full frozen reading arrays stay intact."},
        "嶺": {"url": "https://www.kanjipedia.jp/kanji/0007267500",
              "observation": "山 plus 領 as sound component; mountain summit/ridge. レイ, リョウ and みね are listed.",
              "qualifiedUse": "The selected 分水嶺 uses レイ, not an unrestricted substitution of the two on readings."},
        "巌": {"url": "https://www.kanjipedia.jp/kanji/0001173600",
              "observation": "Older 巖 is 山 plus sound component 嚴; modern 巌 is abbreviated. Rock/crag, steepness and cliff senses.",
              "additionalRecognizedReadings": ["がけ"],
              "qualifiedUse": "がけ is conservative recognition evidence outside the frozen inventory; no invented new frozen reading."},
    },
    "words": [
        {"url": "https://www.kanjipedia.jp/kotoba/0001562300", "heading": "尭尭",
         "observation": "ぎょうぎょう, something very high such as a mountain; recognition evidence, not a frequency ranking."},
        {"url": "https://www.kanjipedia.jp/kotoba/0001562600", "heading": "尭い",
         "observation": "たかい, height or nobility. Recognition of the spelling does not justify a made-up model sentence."},
        {"url": "https://www.kanjipedia.jp/kotoba/0003236100", "heading": "峻別",
         "observation": "Strict distinction; supports the selected meaning, not interchangeability with every discrimination word."},
        {"url": "https://www.kanjipedia.jp/kotoba/0003781600", "heading": "嵩",
         "observation": "かさ, bulk/volume/quantity; supports the amount or bulk sense and water-quantity comparison."},
        {"url": "https://www.kanjipedia.jp/kotoba/0003782000", "heading": "嵩む",
         "observation": "かさむ, an amount becoming greater; expense/debt collocations support the authored ordinary constructions."},
        {"url": "https://www.kanjipedia.jp/kotoba/0001174000", "heading": "巌",
         "observation": "いわお, massive rock. This valid literary noun is retained as reference only after the new word quiz failed."},
        {"url": "https://www.kanjipedia.jp/kotoba/0001174500", "heading": "巌壁",
         "observation": "がんぺき, a wall-like rock face. Does not prove 巌壁 is more frequent than 岩壁."},
        {"url": "https://www.kanjipedia.jp/kotoba/0001174600", "heading": "巌しい",
         "observation": "けわしい, steeply rising cliff-like rock; used for spelling recognition, not a recommended replacement for 険しい."},
        {"url": "https://kotobank.jp/word/%E5%88%86%E6%B0%B4%E5%B6%BA-623339",
         "heading": "Digital Daijisen: 分水嶺",
         "observation": "A ridge separating drainage basins and, figuratively, a decisive dividing point. The ridge is not the whole drainage basin."},
        {"url": "https://kotobank.jp/word/%E5%B0%AD%E5%B0%AD-2807466",
         "heading": "字通: 尭尭", "shortAttestedFragment": "堯堯たらず",
         "observation": "Classical Mozi citation supplies an attested negative fragment. The preceding unresolved gaiji is not copied or explained."},
        {"url": "https://kotobank.jp/word/%E5%90%9B%E3%81%8C%E4%BB%A3-51600",
         "heading": "Digital Daijisen: 君が代", "shortAttestedFragment": "巌となりて",
         "observation": "Read いわおとなりて. Only the initial fetched passage was inspected, not the entire multi-dictionary page."},
        {"url": "https://www.weblio.jp/content/%E5%B3%B0",
         "heading": "Digital Daijisen: ね【▽峰／×嶺】",
         "observation": "The actual entry lists ね as a mountain-summit noun written 峰 or 嶺. This is lexical evidence, independent of a nanori list.",
         "inspection": "Freshly read the ね entry and neighboring みね entry, source output lines 19-87. The earlier お entry names 峰/丘, not 嶺; no new frozen metadata is inferred."},
    ],
    "unavailable": [{"url": "https://www.kanjipedia.jp/kotoba/0003236300",
                     "observed": "HTTP 500; not inspected, no successful word-entry claim for 峻い."}],
    "limits": [
        "Observations preserve the precise checked heading/sense; they are not publisher endorsements of every authored example.",
        "Plain recognition forms and inflections are distinguished from quoted complete sentences.",
        "Secondary spelling recognition is not frequency evidence or a license to replace ordinary spellings everywhere.",
    ],
})
print(json.dumps({"families": len(ids), "additionalEntry": "1217050",
                  "membership": json.loads((OUT / "lexical-selection.json").read_bytes())["membership"]}))
