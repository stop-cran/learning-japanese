"""Adopt complete comparison evidence and synchronize exact review corrections."""
import json
import subprocess
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
ledger_path = root / "docs/n1-sources/batch-179-progress.json"
ledger = json.loads(ledger_path.read_bytes())
initial = json.loads((files / "b179-panel-state.json").read_bytes())["snapshot"]
assert not ledger["runtimePublished"]
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(reused) == 14
for name in reused:
    assert subprocess.check_output(["git", "show", initial + ":" + name]) == (root / name).read_bytes(), name
folder = files / "b179-evidence/review-comparisons"
selection = json.loads((folder / "selection.json").read_bytes())
assert len(selection["entryIds"]) == 145
assert selection["reviewAddedEntryIds"] == ["1216060", "1226160", "1369400"]
assert selection["reviewAddedInspection"].startswith("All three complete")
for source, target in (("selection.json", "batch-179-jmdict-selection.json"),
                       ("families.xml", "batch-179-jmdict.xml")):
    (root / "docs/n1-sources" / target).write_bytes((folder / source).read_bytes())
ledger["sources"]["dictionaryChecks"] = (
    "All 145 adopted complete families were read: 142 author-stage families and three "
    "review-added 関連/議論/人命 families, including all spelling restrictions, readings and senses. "
    "Their sense 1 entries 1216060, 1226160 and 1369400 support the new comparisons. "
    "Unchanged historical citations are not represented as a fresh review.")
for row in ledger["wordQuizAudit"]["directExclusions"]:
    fm = yaml.safe_load((root / "words" / (row["word"] + ".md")).read_text("utf-8").split("---", 2)[1])
    row["exclude"] = fm.get("quiz_exclusions", [])
pairs = {tuple(sorted((row["word"], other)))
         for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]}
assert len(pairs) == 46
ledger["wordQuizAudit"]["evidence"] = (
    "46 direct pairs, including reviewed 生涯/人命, 交渉/関連 and 交渉/議論. "
    "Full-pool and four-word partial-pool regressions are retained in the closure. "
    "The three review additions also use the actual initial metadata, including 生涯's old title.")
ledger.update(status="review corrections; confirmations pending", initialSnapshot=initial)
ledger["reviewCorrections"] = {
    "changedArticles": ["kanji/添.md", "kanji/漂.md", "kanji/漆.md", "words/生涯.md",
                        "words/交渉.md", "words/淑女.md", "words/漂流.md"],
    "metadataChanges": {
        "words/生涯.md": {"quiz_exclusionsAdded": ["人命"],
                         "titleBefore": "life; lifetime",
                         "titleAfter": "a person's whole lifetime"},
        "words/交渉.md": {"quiz_exclusionsAdded": ["関連", "議論"]}
    },
    "unchangedMetadata": "All stable identities, readings, levels, tags, kanji arrays and kanji quiz metadata; all prior direct exclusions retained. Only the two listed word exclusion lists and one new-word title change.",
    "source": "145 complete pinned families and five named actual Daijisen rechecks with bounded short clauses. 添's one-line citation now includes 1440810.",
    "limits": "The original common packet remains byte-identical for all blind initial reviewers. Initial author templates are not the corrected runtime. Author fresh source access does not erase reviewers' denied fetches."
}
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
external_path = root / "docs/n1-sources/batch-179-external-evidence.json"
external = json.loads(external_path.read_bytes())
external["reviewRechecks"] = json.loads((files / "b179-review-source-checks.json").read_bytes())
external["completeFamilyInspection"]["reviewAdditions"] = {
    "additionalFamilies": 3, "entryIds": selection["reviewAddedEntryIds"],
    "file": "review-comparisons/new-families.txt", "ranges": ["1-EOF"]
}
external["completeFamilyInspection"]["totalFamiliesRead"] = 145
external_path.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": 145, "unchangedReusedArticles": len(reused),
                  "changedArticles": 7, "wordMeaningPairs": len(pairs)}))
