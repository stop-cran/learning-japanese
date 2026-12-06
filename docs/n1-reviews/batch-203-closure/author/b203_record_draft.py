"""Preserve B203's first learner draft before author corrections."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "32498175e80dfa17a5c3846d5a3c058bcd053bcd"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
OUT = F / "b203-document-round-0"
assert not OUT.exists(), OUT
names = [f"kanji/{c}.md" for c in "亮伊伍伶伽"] + [
    f"words/{word}.md" for word in ("亮察", "伊", "伶人", "伽藍")
]
retained = ["kanji/五.md", "kanji/人.md", "kanji/察.md", "kanji/藍.md", "words/五.md"]
inputs = [(name, ROOT.joinpath(*name.split("/")).read_bytes()) for name in names + retained]
OUT.mkdir()
bindings = []
for name, raw in inputs:
    dest = OUT.joinpath(*name.split("/"))
    dest.parent.mkdir(exist_ok=True)
    dest.write_bytes(raw)
    bindings.append({
        "path": name,
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "scope": "new" if name in names else "retained-bounded-edit",
    })
scorecard = {
    "schemaVersion": 1,
    "batch": "203",
    "round": 0,
    "baseCommit": BASE,
    "audience": "English-speaking Japanese learners recognizing five name-use characters and their selected lexical uses, not learning personal-name readings.",
    "targetAverage": 4.5,
    "minimumDimension": 4,
    "files": bindings,
    "scores": [
        {"dimension": "Correctness", "score": 3, "evidence": "Exact source rows and complete selected families were inspected; final source-ID binding, alternate-spelling reuse, actual quiz labels and guards remain unchecked."},
        {"dimension": "Purpose and positioning", "score": 4.5, "evidence": "Openings distinguish lexical uses from names and character-reference readings. Four new word articles and the bounded five-numeral reuse have explicit purposes."},
        {"dimension": "Readability", "score": 3, "evidence": "English explanations are bounded, but readability lint has not run. Some source and process qualifications may be too prominent."},
        {"dimension": "Structure", "score": 5, "evidence": "Nine new files follow required section order and reading-table structure. Retained articles keep their surrounding teaching."},
        {"dimension": "Time to first success", "score": 4, "evidence": "Four new word articles each have two translated sentences with kana. The added numeral example and existing example remain; recognition examples are not productive-usage attestations."},
        {"dimension": "Completeness", "score": 4, "evidence": "Five selected on-reading keys and nine source-only dispositions cover all fourteen frozen readings. Other Sanskrit-derived readings are separate from the selected word."},
        {"dimension": "Scannability and visuals", "score": 3, "evidence": "Reading tables are present; no current desktop or mobile view has been inspected."},
        {"dimension": "Economy", "score": 4, "evidence": "Related terms are selective rather than exhaustive; source-comparison and reading-selection explanations repeat in places."},
        {"dimension": "Maintainability", "score": 4, "evidence": "Primary source selection is preserved privately, but the structured batch ledger, supplemental families and final metadata reference check are pending."},
        {"dimension": "Consistency and accessibility", "score": 3, "evidence": "Consistent headings and kana support; actual links, glyphs, tables, quiz alternatives and narrow-screen access remain unchecked."},
    ],
    "status": "incomplete-draft",
    "render": {"desktop": "not yet inspected", "mobile": "not yet inspected"},
    "review": "No independent B203 review has run. Scores are author judgments, not linguistic certification.",
}
scorecard["average"] = sum(row["score"] for row in scorecard["scores"]) / 10
(OUT / "scorecard.json").write_text(
    json.dumps(scorecard, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
print(json.dumps({"newArticles": len(names), "retainedArticles": len(retained),
                  "average": scorecard["average"], "status": scorecard["status"]}))
