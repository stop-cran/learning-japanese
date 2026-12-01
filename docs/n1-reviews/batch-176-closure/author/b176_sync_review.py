"""Reconcile reviewed runtime edits and exact source evidence into the ledger."""
import difflib
import json
import subprocess
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
ledger_path = root / "docs/n1-sources/batch-176-progress.json"
ledger = json.loads(ledger_path.read_bytes())
initial = json.loads((files / "b176-panel-state.json").read_bytes())["snapshot"]
assert not ledger["runtimePublished"]
reused = list(dict.fromkeys(row["article"] for row in ledger["changedReusedPassages"]))
assert len(reused) == 7
replacements = []
for name in reused:
    old = subprocess.check_output(["git", "show", ledger["baseCommit"] + ":" + name]).decode("utf-8").replace("\r\n", "\n")
    new = (root / name).read_text("utf-8")
    old_lines, new_lines = old.splitlines(keepends=True), new.splitlines(keepends=True)
    for tag, a, b, c, d in difflib.SequenceMatcher(None, old_lines, new_lines).get_opcodes():
        if tag == "equal":
            continue
        if tag == "insert":
            assert a > 0
            a, c = a - 1, c - 1
        before, after = "".join(old_lines[a:b]), "".join(new_lines[c:d])
        assert before and old.count(before) == 1, name
        replacements.append({"article": name, "before": before, "after": after})
ledger["changedReusedPassages"] = replacements
for kind, folder, key in (("word", "words", "wordQuizAudit"), ("kanji", "kanji", "kanjiQuizAudit")):
    for row in ledger[key]["directExclusions"]:
        meta = yaml.safe_load((root / folder / (row[kind] + ".md")).read_text("utf-8").split("---", 2)[1])
        row["exclude"] = meta.get("quiz_exclusions", [])
for row in ledger["supportMappings"]:
    if row["article"] == "words/核.md":
        row["senseNumbers"] = [1, 2, 3, 4, 5]
for row in ledger["readingDispositions"]:
    if row["kanji"] == "枢" and row["reading"] == "からくり":
        row["reason"] = "Frozen character reading retained with a qualified source-only explanation. The modern mechanism/trick family does not list 枢; no exact lexical example or practice key is claimed."
ledger["sourceOnlyReadingExceptions"] = {
    "scope": "Qualified source-only explanations under the Large card expansions rule, not verified modern lexical examples or exceptions for selected support.",
    "rows": [
        {"kanji": "枢", "reading": "からくり", "reason": "Frozen reading retained; JMdict 1003010 has no 枢 spelling. Other modern spellings and the 中枢 contrast are explained without asserting a 枢 word example."},
        {"kanji": "楼", "reading": "たかどの", "reason": "Frozen and Kanjipedia character reading retained; JMdict 1809380 is 高殿, not 楼. No exact lexical example is claimed."}
    ]
}
folder = files / "b176-evidence/review-comparisons"
selection = json.loads((folder / "selection.json").read_bytes())
assert len(selection["entryIds"]) == 139
for source, target in (("selection.json", "batch-176-jmdict-selection.json"),
                       ("families.xml", "batch-176-jmdict.xml")):
    (root / "docs/n1-sources" / target).write_bytes((folder / source).read_bytes())
ledger["sources"]["dictionaryChecks"] = (
    "All 139 complete packet families were read: 119 author-stage families and twenty additional "
    "review-raised comparison/link families, including all fourteen separate 私 families. "
    "Spelling, reading, sense and register restrictions are not merged across those identities. "
    "Older unchanged constituent-card citations remain historical, not freshly certified.")
ledger["status"] = "review corrections; confirmations pending"
ledger["initialSnapshot"] = initial
ledger["wordQuizAudit"]["reviewCorrections"] = {
    "pairs": [["枠", "箱"], ["棟", "峰"], ["廃棄", "終了"], ["栽培", "育苗"]],
    "reason": "Precise displayed-label/secondary-sense overlaps, not unrestricted synonyms or transitive exclusions.",
    "verification": "Exact initial-to-correction regression checks and same-reviewer confirmation pending."
}
ledger["kanjiQuizAudit"]["reviewCorrection"] = "Removed only the mirrored 核-to-枢 declaration; 枢-to-核 still protects both directions."
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
external_path = root / "docs/n1-sources/batch-176-external-evidence.json"
external = json.loads(external_path.read_bytes())
external["reviewRechecks"] = json.loads((files / "b176-review-source-checks.json").read_bytes())
external_path.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"exactReusedPassages": len(replacements), "completeFamilies": 139,
                  "sourceOnlyReadingExceptions": 2, "initialAuthorTemplate": "b176_content.py is preserved as the initial draft input; do not rerender after review edits."}))
