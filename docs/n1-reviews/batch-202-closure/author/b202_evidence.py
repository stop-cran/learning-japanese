"""Capture bounded name-use sources off runtime paths; inspection follows capture."""
from pathlib import Path
import hashlib
import importlib.util
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b202-research"
BASE = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
MEMBERS = "之也亘亦亨"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
window = json.loads((OUT / "investigation-window.json").read_bytes())
assert window["baseCommit"] == BASE
assert "".join(row["kanji"] for row in window["lookupRows"]) == MEMBERS

if sys.argv[1] == "characters":
    output = OUT / "kanjipedia-readings.json"
    assert not output.exists()
    path = ROOT / "docs" / "n1-handoffs" / "2026-11-25" / "code" / "lean" / "kanjipedia.py"
    spec = importlib.util.spec_from_file_location("kanjipedia", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.CACHE = OUT / "kanjipedia-cache"
    module.main(["--json", str(output), MEMBERS])
elif sys.argv[1] == "families":
    import n1lib

    assert not (OUT / "candidate-families.xml").exists()
    data = n1lib.build_jmdict_cache()
    forms = set("""一宮 一之宮 一の宮 宮 社格 神社 二之宮 承知之助 合点承知之助 熊之実 之字運動
これ この 之 の ゆく 行く 是 也 なり 成り たり か また
亘る 亙る 渡る に亘って にわたって に亘り 長きに亘る 亘古 連亘 求める もとめる
亦 又 如露亦如電 心頭を滅却すれば火も亦涼し 亦然
亨 亨る とおる 通る 亨通 亨運 万事亨通 順調 繁栄 好調 円滑 隆盛 順風 満帆""".split())
    ids = {row["entryId"] for result in window["results"].values()
           for row in result["nameUseSpellingReadingPairs"]}
    ids.update(row["entryId"] for rows in window["familyReuseCandidates"].values() for row in rows)
    by_form = {form: [] for form in sorted(forms)}
    for eid, entry in data["entries"].items():
        matched = forms.intersection(part[0] for part in entry["k"] + entry["r"])
        for form in matched:
            by_form[form].append(eid)
            ids.add(eid)
    ids = sorted(ids, key=int)
    sys.path.insert(0, str(ROOT / "tools"))
    from extract_n1_jmdict import extract, pinned_hash

    packet = extract((F / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                     pinned_hash("continuation-20261201"), ids)
    (OUT / "candidate-families.xml").write_bytes(packet)
    parts, current, size = [], [], 0
    for entry in ET.fromstring(packet):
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
    for number, text in enumerate(parts, 1):
        (OUT / f"families-{number:02}.txt").write_bytes(text.encode("utf-8"))
    record = {
        "baseCommit": BASE,
        "investigation": list(MEMBERS),
        "pin": "continuation-20261201",
        "entryIds": ids,
        "requestedForms": by_form,
        "familiesSha256": hashlib.sha256(packet).hexdigest(),
        "parts": len(parts),
        "limits": "Complete family capture, not completed inspection or support selection. Discovery includes rejected and outside-scope alternatives."
    }
    (OUT / "candidate-selection.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
    print(json.dumps({"families": len(ids), "parts": len(parts),
                      "formsAbsentFromPin": [form for form, values in by_form.items() if not values]},
                     ensure_ascii=False))
else:
    raise ValueError(sys.argv[1])
