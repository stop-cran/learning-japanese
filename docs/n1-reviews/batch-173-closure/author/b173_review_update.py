"""Extend source records and the exact reuse ledger for the bounded review fixes."""
import json
import sys
from pathlib import Path
import n1lib

root = Path.cwd()
files = Path(__file__).parent
source_dir = root / "docs/n1-sources"
selection_path = source_dir / "batch-173-jmdict-selection.json"
selection = json.loads(selection_path.read_bytes())
additional = json.loads((files / "b173-review-sources/selection.json").read_bytes())
assert len(selection["entryIds"]) == 51
selection["entryIds"] = sorted(set(selection["entryIds"]) | set(additional["entryIds"]))
assert len(selection["entryIds"]) == 57
selection["requestedForms"].update(additional["requestedForms"])
selection["reviewExtension"] = "Six complete pinned families for five existing comparison forms, including the separate bound がわり family. No new support identity, primary sense, reading selection or JLPT level."
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash
payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), selection["entryIds"])
selection_path.write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(source_dir / "batch-173-jmdict.xml").write_bytes(payload)

ledger_path = source_dir / "batch-173-progress.json"
ledger = json.loads(ledger_path.read_bytes())
kc, wc = n1lib.load_cards()
new_words = list(dict.fromkeys(r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]))
ledger["wordQuizAudit"]["directExclusions"] = [
    {"word": word, "exclude": wc[word][0].get("quiz_exclusions", [])} for word in new_words
]
ledger["wordQuizAudit"]["evidence"] = "Original options and blind findings retained in batch-173-closure. Five direct word pairs added after source inspection; fresh modeled options and original-reviewer confirmation are separate."
change = {
    "article": "words/絞る.md",
    "before": "- レモンを搾って、汁を加えます。",
    "after": '\nThe next example deliberately uses the liquid-extraction spelling **搾る** (しぼる):\n\n- レモンを搾って、汁を加えます。',
}
assert change not in ledger["changedReusedPassages"]
ledger["changedReusedPassages"].append(change)
ledger["sources"]["dictionaryChecks"] = "All 57 complete packet families were read: the original 51 plus six review-comparison families. Full spelling/reading/sense restrictions, including the separate がわり suffix family, were inspected. Older unchanged constituent-card citations are preserved, not represented as a fresh review of every historical claim."
ledger["status"] = "initial reviews archived; bounded corrections await confirmation"
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(selection["entryIds"]), "reusedEdits": len(ledger["changedReusedPassages"]),
                  "newWords": len(new_words), "runtimePublished": ledger["runtimePublished"]}))
