"""Extend B191's exact source record without changing its original families."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml

root, files = Path.cwd(), Path(__file__).parent
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == "6addb7535f4eed4299e389316620d6cf31bc8fec"
folder = root / "docs/n1-sources"
selection_path = folder / "batch-191-jmdict-selection.json"
xml_path = folder / "batch-191-jmdict.xml"
ledger_path = folder / "batch-191-progress.json"
selection = json.loads(selection_path.read_bytes())
ledger = json.loads(ledger_path.read_bytes())
assert len(selection["entryIds"]) == 172
additions = {"気": "1221520", "叩く": "1416170", "突く": "1456890"}
assert not set(additions.values()) & set(selection["entryIds"])
ids = sorted(selection["entryIds"] + list(additions.values()))
new_xml = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), ids)
old_entries = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(xml_path.read_bytes())}
new_entries = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(new_xml)}
assert len(new_entries) == 175
for entry_id, old in old_entries.items():
    assert ET.tostring(old) == ET.tostring(new_entries[entry_id]), entry_id
supplement = ET.fromstring((files / "b191-semantic-followup-families.xml").read_bytes())
for entry in supplement:
    expected = new_entries[entry.findtext("ent_seq")]
    assert ET.tostring(entry).rstrip() == ET.tostring(expected).rstrip()

red = json.loads((files / "b191-semantic-pairs-red.json").read_bytes())
assert red["head"] == head and not any(red["directExclusions"].values())
assert all(row["currentHits"] == 100 for row in red["cases"] if row["pool"] == "partial")
for word, extra in {"襲う": ["叩く", "突く"], "胸襟": ["気"]}.items():
    path = root / "words" / (word + ".md")
    current = yaml.safe_load(path.read_text("utf-8").split("---", 2)[1])
    recorded = next(row for row in ledger["wordQuizAudit"]["directExclusions"] if row["word"] == word)
    assert current["quiz_exclusions"] == recorded["exclude"] + extra
    recorded["exclude"] = current["quiz_exclusions"]
for word in additions:
    name = f"words/{word}.md"
    base = subprocess.check_output(["git", "show", ledger["baseCommit"] + ":" + name])
    assert base == subprocess.check_output(["git", "show", head + ":" + name])
    ledger["sources"]["baselineInspectionHashes"][name] = hashlib.sha256(base).hexdigest()
ledger["sources"]["baselineWordsInspected"] = sorted(set(
    ledger["sources"]["baselineWordsInspected"] + list(additions)))
assert len(ledger["sources"]["baselineWordsInspected"]) == 55
ledger["sources"]["dictionaryChecks"] += (
    " The narrowed semantic review added complete inspections of 気/1221520, "
    "叩く/1416170 and 突く/1456890 from the same December 1 pin. "
    "All three complete entries and baseline articles were then independently inspected by the author: "
    "175 recorded families and 55 baseline word articles in total."
)
ledger["sources"]["semanticReviewCorrection"] = {
    "initialReviewedSnapshot": head,
    "report": "gpt-semantic-addendum-1.md",
    "reportSha256": "2f7360e48b00e295cc8b29a178384e23a391c72e624decd51014ad6ed257eda0",
    "pairs": [
        {"words": ["襲う", "叩く"], "entries": ["1333330", "1416170"],
         "claim": "The unqualified attack gloss overlaps 叩く's documented attack/criticism sense."},
        {"words": ["襲う", "突く"], "entries": ["1333330", "1456890"],
         "claim": "突く sense 4 explicitly permits attack without a different-spelling restriction."},
        {"words": ["胸襟", "気"], "entries": ["1237860", "1221520"],
         "claim": "The unqualified feelings component overlaps 気 sense 4; idiom substitution is not claimed."},
    ],
    "remedy": "Only add the three direct exclusions to the two new cards. Keep every title, reading, example, teaching passage and earlier exclusion unchanged.",
    "status": "Applied after reproduced failures; correction confirmation pending.",
    "redEvidence": {
        "partialHitsPerDirection": 100, "drawsPerDirection": 100,
        "fullPoolHits": [
            {"target": row["target"], "forbidden": row["forbidden"], "hits": row["currentHits"]}
            for row in red["cases"] if row["pool"] == "full"
        ],
        "neutralCoPlacementHitsPerPair": 100,
    },
    "limits": "Bounded native-order Python-port evidence, not native execution or unrestricted substitution. The separate 叩く/突く exclusion is not treated as transitive protection.",
}
selection["entryIds"] = ids
selection["requestedForms"].update({word: [entry_id] for word, entry_id in additions.items()})
selection["requestedForms"] = dict(sorted(selection["requestedForms"].items()))
selection["limits"] = selection["limits"].replace("All 172", "All 175")
selection["inspection"]["completeFamiliesRead"] = 175
selection["inspection"]["semanticReviewSupplementRead"] = sorted(additions.values())
for path, value in ((selection_path, selection), (ledger_path, ledger)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
xml_path.write_bytes(new_xml)
print(json.dumps({"preservedOriginalFamilies": 172, "completeFamilies": 175,
                  "baselineWordArticles": 55, "addedDirectPairs": 3,
                  "runtimeBodyChanges": 0}))
