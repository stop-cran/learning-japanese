"""Extract complete pinned families for the four newly reported direct pairs."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

files = Path(__file__).parent
root = Path.cwd()
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

old = json.loads((root / "docs/n1-sources/batch-186-jmdict-selection.json").read_bytes())
added = {"凝る": "1239070", "浸る": "1362570", "対立": "1410290", "溶け込む": "1546090"}
ids = sorted(set(old["entryIds"]) | set(added.values()))
assert len(old["entryIds"]) == 214 and len(ids) == 218
payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), ids)
entries = ET.fromstring(payload)
out = files / "b186-review-evidence/dictionary-expansion"
out.mkdir(exist_ok=False)
(out / "families.xml").write_bytes(payload)
new = [e for e in entries if e.findtext("ent_seq") in added.values()]
text = "\n".join(ET.tostring(e, encoding="unicode") for e in new)
assert len(new) == 4 and len(text.encode("utf-8")) < 17000
(out / "new-families.txt").write_text(text, "utf-8", newline="\n")
existing = {"1433330", "1504980", "1505010", "1505040", "1957010", "1957080"}
text = "\n".join(ET.tostring(e, encoding="unicode") for e in entries
                 if e.findtext("ent_seq") in existing)
assert len(text.encode("utf-8")) < 17000
(out / "existing-families.txt").write_text(text, "utf-8", newline="\n")
(out / "selection.json").write_text(json.dumps({
    "entryIds": ids, "newForms": {k: [v] for k, v in added.items()},
    "status": "Extracted from the current pinned source; the four new complete families still require inspection.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
dossier = json.loads((files / "b186-meaning-label-dossier.json").read_bytes())
by_id = {row["id"]: row for row in dossier["labels"]}
witnesses = []
for target, words in (("紛れる", ["溶け込む", "浸る", "凝る"]), ("紛糾", ["対立"])):
    row = next(r for r in dossier["targets"] if r["target"] == target)
    sampled = {by_id[item]["word"]: by_id[item] for item in row["sampledWords"]}
    for word in words:
        assert word in sampled, (target, word)
        witnesses.append({"target": target, "sampledLabel": sampled[word]})
(out / "sampled-witnesses.json").write_text(json.dumps({
    "snapshot": dossier["snapshot"], "witnesses": witnesses,
    "limits": "Actual initial sampled labels, not a linguistic verdict or an unsampled reverse witness.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(ids), "newFamilies": len(new),
                  "sampledWitnesses": witnesses, "runtimePathsWritten": False}, ensure_ascii=False))
