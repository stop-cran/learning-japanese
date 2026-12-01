"""Reconcile generated B174 evidence with the bounded, separately reviewed corrections."""
import json
import sys
from pathlib import Path
import n1lib

root = Path.cwd()
files = Path(__file__).parent
source_dir = root / "docs/n1-sources"
selection_path = source_dir / "batch-174-jmdict-selection.json"
selection = json.loads(selection_path.read_bytes())
assert len(selection["entryIds"]) == 87
for folder in ("b174-review-sources", "b174-quiz-comparison-sources"):
    additional = json.loads((files / folder / "selection.json").read_bytes())
    selection["entryIds"] = sorted(set(selection["entryIds"]) | set(additional["entryIds"]))
    selection["requestedForms"].update(additional["requestedForms"])
assert len(selection["entryIds"]) == 97
selection["reviewExtension"] = (
    "Ten complete pinned families for seven comparison forms, including separate 枚/ひら, "
    "rare ateji 枚/びら and 一枚/ひとひら identities. The bread-slice comparison uses 枚/まい "
    "and 一枚/いちまい, not these alternate identities. 敢えて now also teaches sense 2.")
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash
payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), selection["entryIds"])
selection_path.write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(source_dir / "batch-174-jmdict.xml").write_bytes(payload)

ledger_path = source_dir / "batch-174-progress.json"
ledger = json.loads(ledger_path.read_bytes())
kc, wc = n1lib.load_cards()
new_words = list(dict.fromkeys(r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]))
ledger["wordQuizAudit"]["directExclusions"] = [
    {"word": word, "exclude": wc[word][0].get("quiz_exclusions", [])} for word in new_words
]
ledger["wordQuizAudit"]["evidence"] = (
    "Initial reports retain two actual All-stack word conflicts. Five direct pairs now cover "
    "擁護/警備, 旺盛/健康 and 敢えて with 必ずしも/別に/大して. The three negative-use pairs "
    "are supplementary partial-pool safeguards, not claimed initial full-pool hits.")
ledger["kanjiQuizAudit"]["directExclusions"] = [
    {"kanji": ch, "exclude": kc[ch][0].get("quiz_exclusions", [])} for ch in ledger["membership"]
]
for ch in ledger["membership"]:
    fm = kc[ch][0]
    ledger["quizAudit"][ch] = {
        "title": fm["title"], "distractors": fm["distractors"],
        "labels": [kc[other][0]["title"] for other in fm["distractors"]]}
for mapping in ledger["supportMappings"]:
    if mapping["article"] == "words/敢えて.md":
        assert mapping["senseNumbers"] == [1]
        mapping["senseNumbers"] = [1, 2]
change = {
    "article": "kanji/盛.md",
    "before": "| セイ | on | [旺盛](../words/旺盛.md) おうせい — vigorous; brimming with energy; retained for recognition, not selected for questions here |",
    "after": "| セイ | on | [旺盛](../words/旺盛.md) おうせい — vigorous; brimming with energy; the reading セイ is retained for recognition, not selected for questions on this card |",
}
assert change not in ledger["changedReusedPassages"]
ledger["changedReusedPassages"].append(change)
ledger["sources"]["dictionaryChecks"] = (
    "All 97 complete packet families were read: the original 87 plus ten review-comparison families. "
    "Reading/spelling restrictions and sense-local flags were inspected; not every historical "
    "claim in unchanged constituent articles is represented as freshly reviewed.")
ledger["status"] = "initial reviews complete; bounded corrections await confirmation"
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(selection["entryIds"]),
                  "reusedEdits": len(ledger["changedReusedPassages"]),
                  "newWords": len(new_words), "runtimePublished": ledger["runtimePublished"]}))
