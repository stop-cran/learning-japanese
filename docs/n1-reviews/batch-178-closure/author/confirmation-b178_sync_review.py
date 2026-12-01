"""Adopt inspected comparison evidence and exact review corrections."""
import json
import subprocess
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
ledger_path = root / "docs/n1-sources/batch-178-progress.json"
ledger = json.loads(ledger_path.read_bytes())
initial = json.loads((files / "b178-panel-state.json").read_bytes())["snapshot"]
assert not ledger["runtimePublished"]
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(reused) == 9
for name in reused:
    assert subprocess.check_output(["git", "show", initial + ":" + name]) == (root / name).read_bytes(), name
folder = files / "b178-evidence/review-comparisons"
selection = json.loads((folder / "selection.json").read_bytes())
assert len(selection["entryIds"]) == 137
assert selection["reviewAddedEntryIds"] == ["1239060", "1239070", "1431680", "1594250"]
assert selection["reviewAddedInspection"].startswith("All four complete")
for source, target in (("selection.json", "batch-178-jmdict-selection.json"),
                       ("families.xml", "batch-178-jmdict.xml")):
    (root / "docs/n1-sources" / target).write_bytes((folder / source).read_bytes())
ledger["sources"]["dictionaryChecks"] = (
    "All 137 complete adopted families were read: 133 author-stage families and four "
    "review-added 凝る/沈める families, including all readings, spelling restrictions and senses. "
    "Only 凝る/こる 1239070 sense 2 and 沈める/しずめる 1431680 sense 1 support the new comparisons. "
    "Unchanged historical constituent-card citations are not represented as a fresh review.")
narrow = {
    ("泌", "ヒ"): ["1583810", "1602070"],
    ("洞", "ほら"): ["1453850"],
    ("津", "シン"): ["1591690"],
    ("浄", "きよ.い"): ["1378140"],
    ("浸", "シン"): ["1362630"],
}
for row in ledger["readingDispositions"]:
    key = row["kanji"], row["reading"]
    if key in narrow:
        assert set(narrow[key]) <= set(row["entryIds"])
        row["entryIds"] = narrow[key]
for row in ledger["wordQuizAudit"]["directExclusions"]:
    fm = yaml.safe_load((root / "words" / (row["word"] + ".md")).read_text("utf-8").split("---", 2)[1])
    row["exclude"] = fm.get("quiz_exclusions", [])
ledger["wordQuizAudit"]["evidence"] = (
    "29 direct pairs, including reviewed 浸る/凝る and 浸す/沈める. "
    "Exact full-pool and four-word partial-pool regressions are retained in the closure; "
    "the two review additions are also compared with the actual initial snapshot, not only a counterfactual.")
ledger.update(status="review corrections; confirmations pending", initialSnapshot=initial)
ledger["reviewCorrections"] = {
    "changedArticles": ["kanji/浜.md", "kanji/浪.md", "words/浜.md", "words/浦.md",
                        "words/浄化.md", "words/浸す.md", "words/浸る.md"],
    "metadataChanges": {"words/浸る.md": {"quiz_exclusionsAdded": ["凝る"]},
                        "words/浸す.md": {"quiz_exclusionsAdded": ["沈める"]}},
    "unchangedMetadata": "All identities, titles, readings, levels, tags, kanji arrays and kanji quiz metadata; all prior direct exclusions retained.",
    "source": "137 complete families and six named author Daijisen rechecks with bounded short clauses.",
    "preciseEvidenceScope": "Five source-only disposition rows now list only entries supporting that reading, not other whole-card notes. Complete families and whole-card citations are retained.",
    "limits": "Initial author templates remain draft inputs; the actual review diff records corrections. Never rerender the initial templates over it. Author fresh accesses do not erase reviewer access failures."
}
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
external_path = root / "docs/n1-sources/batch-178-external-evidence.json"
external = json.loads(external_path.read_bytes())
external["reviewRechecks"] = json.loads((files / "b178-review-source-checks.json").read_bytes())
external_path.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": 137, "unchangedReusedArticles": len(reused),
                  "changedArticles": 7, "wordMeaningPairs": 29}))
