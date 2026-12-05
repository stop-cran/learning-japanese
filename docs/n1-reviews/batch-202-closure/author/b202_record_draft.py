"""Preserve the first B202 prose draft and an honest provisional round zero."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
OUT = F / "b202-document-round-0"
assert not OUT.exists()
OUT.mkdir()
names = [f"kanji/{c}.md" for c in "之也亘亦亨"] + [
    f"words/{word}.md" for word in ("一之宮", "也", "にわたって", "如露亦如電", "亨通")
]
bindings = []
for name in names:
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    dest = OUT.joinpath(*name.split("/"))
    dest.parent.mkdir(exist_ok=True)
    dest.write_bytes(raw)
    bindings.append({"path": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
scorecard = {
    "schemaVersion": 1,
    "batch": "202",
    "round": 0,
    "baseCommit": BASE,
    "audience": "English-speaking Japanese learners recognizing these five name-use characters and their bounded support expressions, not learning personal-name readings.",
    "targetAverage": 4.5,
    "minimumDimension": 4,
    "files": bindings,
    "scores": [
        {"dimension": "Correctness", "score": 3, "evidence": "Exact source rows and complete primary families were inspected; final source binding, new fallback labels, guards and rendered glyphs remain unchecked."},
        {"dimension": "Purpose and positioning", "score": 4.5, "evidence": "Every opening explains the character or selected expression and distinguishes historical/recognition use from everyday writing."},
        {"dimension": "Readability", "score": 3, "evidence": "English prose is bounded; the required lint has not run. Source-only and unverified-business-expression wording can be simplified."},
        {"dimension": "Structure", "score": 5, "evidence": "All ten files use their required ordered sections; each reading has one table row."},
        {"dimension": "Time to first success", "score": 4, "evidence": "Each word has two translated examples; にわたって gives attachment and attributive forms. Recognition examples do not demonstrate free productive use."},
        {"dimension": "Completeness", "score": 4, "evidence": "Five primary readings are illustrated; all 22 frozen readings are retained. Character-reference limits and alternative spellings are explicit."},
        {"dimension": "Scannability and visuals", "score": 3, "evidence": "Reading/composition tables exist, but no current desktop or mobile render has been inspected."},
        {"dimension": "Economy", "score": 4, "evidence": "Short sections avoid exhaustive classical grammar. Repeated author-process qualifications remain in places."},
        {"dimension": "Maintainability", "score": 4.5, "evidence": "Metadata comes from the frozen source and citations identify dictionary families; the draft source ledger is still pending."},
        {"dimension": "Consistency and accessibility", "score": 3, "evidence": "Section order and labels are consistent; actual link/anchor/glyph/table checks and viewport acceptance remain pending."},
    ],
    "status": "incomplete-draft",
    "render": {"desktop": "not yet inspected", "mobile": "not yet inspected"},
    "review": "No independent B202 review has run. Scores are author judgments, not linguistic certification.",
}
scorecard["average"] = sum(row["score"] for row in scorecard["scores"]) / 10
(OUT / "scorecard.json").write_text(
    json.dumps(scorecard, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
print(json.dumps({"files": len(names), "average": scorecard["average"],
                  "status": scorecard["status"]}))
