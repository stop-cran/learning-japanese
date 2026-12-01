"""Reconcile bounded prose/source corrections without rewriting reused identities."""
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
ledger_path = root / "docs/n1-sources/batch-177-progress.json"
ledger = json.loads(ledger_path.read_bytes())
initial = json.loads((files / "b177-panel-state.json").read_bytes())["snapshot"]
assert not ledger["runtimePublished"]
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(reused) == 10
for name in reused:
    original = subprocess.check_output(["git", "show", initial + ":" + name])
    assert original == (root / name).read_bytes(), name
folder = files / "b177-evidence/review-comparisons"
selection = json.loads((folder / "selection.json").read_bytes())
assert len(selection["entryIds"]) == 121 and selection["reviewAddedEntryIds"] == ["1463790"]
for source, target in (("selection.json", "batch-177-jmdict-selection.json"),
                       ("families.xml", "batch-177-jmdict.xml")):
    (root / "docs/n1-sources" / target).write_bytes((folder / source).read_bytes())
ledger["sources"]["dictionaryChecks"] = (
    "All 121 complete adopted families were read: 120 author-stage families and the complete "
    "1463790 sunrise family added for the reviewed comparison link. No readings, senses or "
    "restrictions are transferred across separate lexical identities. Unchanged historical "
    "constituent-card citations are not represented as a fresh review.")
for row in ledger["readingDispositions"]:
    if row["kanji"] == "江" and row["reading"] == "コウ":
        row["reason"] = (
            "長江 1623070 has Yangtze and generic long-river senses. Standalone 江/こう "
            "2229860 is archaic; that lexical flag is not assigned to the character in every compound.")
        row["entryIds"] = ["1623070", "2229860"]
ledger["sourceOnlyReadingExceptions"] = {
    "scope": "Qualified source-only explanations under the existing Large card expansions rule, not exceptions for selected support.",
    "rows": [
        {"kanji": "没", "reading": reading, "entryId": eid,
         "reason": "Frozen and Kanjipedia character reading retained; the ordinary modern word family does not license a 没 spelling. The learner row identifies the ordinary spelling and explicitly limits this reading to recognition."}
        for reading, eid in (("おぼ.れる", "1437560"), ("しず.む", "1431670"), ("ない", "1529520"))
    ]
}
ledger.update(status="review corrections; confirmations pending", initialSnapshot=initial)
ledger["reviewCorrections"] = {
    "changedArticles": ["kanji/江.md", "kanji/没.md", "kanji/沿.md",
                        "words/日没.md", "words/欺く.md", "words/沿う.md"],
    "runtimeMetadataUnchanged": True,
    "source": "121 complete families and named author source rechecks",
    "limits": "Original author templates remain initial-draft inputs. The actual committed review diff is the correction record; never rerender the initial templates over it."
}
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
external_path = root / "docs/n1-sources/batch-177-external-evidence.json"
external = json.loads(external_path.read_bytes())
external["reviewRechecks"] = json.loads((files / "b177-review-source-checks.json").read_bytes())
external_path.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeFamilies": 121, "unchangedReusedArticles": len(reused),
                  "changedArticles": 6, "sourceOnlyReadingExceptions": 3}))
