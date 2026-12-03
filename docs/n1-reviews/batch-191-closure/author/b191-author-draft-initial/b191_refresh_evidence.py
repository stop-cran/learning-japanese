"""Preserve the preparation snapshot and refresh only inspected draft evidence."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import yaml

from b191_content import BASE, MEMBERS, ORIGINS, REUSES, cards, words

root = Path.cwd()
files = Path(__file__).parent
evidence = files / "b191-evidence" / "final"
archive = evidence.parent / "pre-render"
assert not archive.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
selection = json.loads((evidence / "selection.json").read_bytes())
assert len(selection["entryIds"]) == 171 and "1251750" not in selection["entryIds"]
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

ids = sorted(selection["entryIds"] + ["1251750"])
packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
entries = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert len(entries) == 172
family = entries["1251750"]
assert family.findtext("k_ele/keb") == "継ぐ"
rare = next(row for row in family.findall("k_ele") if row.findtext("keb") == "襲ぐ")
assert [node.text for node in rare.findall("ke_inf")] == ["rarely used kanji form"]
assert family.findtext("r_ele/reb") == "つぐ"
assert not family.findall("sense")[0].findall("stagk")
assert all([node.text for node in sense.findall("stagk")] == ["継ぐ"]
           for sense in family.findall("sense")[1:])

def meta(folder, name):
    return yaml.safe_load((root / folder / (name + ".md")).read_text("utf-8").split("---", 2)[1])

needed = {c for word in words for c in re.findall("[一-鿿]", word)}
needed.update(c for row in REUSES.values() for c in re.findall("[一-鿿]", row["spelling"]))
needed.update(c for word in REUSES for c in meta("words", word)["kanji"])
needed.update(c for row in cards.values() for c in row[1] + row[2])
needed.update(c for row in words.values() for c in re.findall(r"@([一-鿿])", row[7]))
needed.update(c for row in cards.values() for c in re.findall(r"@([一-鿿])", " ".join(row[4:7])))
needed.update(c for row in ORIGINS.values() for c in re.findall(r"@([一-鿿])", row[2]))
current = needed - set(MEMBERS)
old = set(json.loads((evidence / "affected-baseline-kanji.json").read_bytes()))
assert len(old) == 76 and len(current) == 78
assert current - old == {"雪", "打", "灯"} and old - current == {"森"}
labels = {
    ch: {"title": row[0],
         "distractors": {c: cards[c][0] if c in cards else meta("kanji", c)["title"] for c in row[1]},
         "exclusions": {c: cards[c][0] if c in cards else meta("kanji", c)["title"] for c in row[2]}}
    for ch, row in cards.items()
}
archive.mkdir()
preserved = {}
for name in ["selection.json", "families.xml", "draft-kanji-options.json", "affected-baseline-kanji.json"]:
    payload = (evidence / name).read_bytes()
    (archive / name).write_bytes(payload)
    preserved[name] = hashlib.sha256(payload).hexdigest()
selection["entryIds"] = ids
selection["requestedForms"].update({"継ぐ": ["1251750"], "襲ぐ": ["1251750"]})
selection["finalSupplement"] = {
    "entryId": "1251750", "completeEntryRead": True,
    "reason": "Verify the rare 襲ぐ spelling and its succession-only scope before a supplementary reading-safety claim.",
}
selection["limits"] = (
    "All 172 complete families inspected: 126 initial, 45 in the three expansion files, "
    "and 1251750 read completely from the hash-verified pin. No-match forms are discovery limits."
)
for name, value in [("selection.json", selection), ("draft-kanji-options.json", labels),
                    ("affected-baseline-kanji.json", sorted(current))]:
    (evidence / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(evidence / "families.xml").write_bytes(packet)
(evidence / "final-supplement-1251750.txt").write_text(
    ET.tostring(family, encoding="unicode"), "utf-8", newline="\n")
(archive / "preserved-hashes.json").write_text(
    json.dumps(preserved, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(entries), "currentBaselineKanji": len(current),
                  "completeAuthorReads": len(old | current), "preservedBeforeRefresh": preserved,
                  "runtimePathsWritten": False}, ensure_ascii=False))
