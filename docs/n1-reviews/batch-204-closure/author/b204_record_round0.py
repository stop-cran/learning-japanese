"""Preserve the first fourteen private learner drafts before corrections."""
from pathlib import Path
import hashlib
import json
import subprocess
import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
DRAFT, OUT = F / "b204-draft-v1", F / "b204-document-round-0"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not OUT.exists()
selection = json.loads((F / "b204-research" / "author-selection.json").read_bytes())
manifest = json.loads(subprocess.check_output(["git", "show", f"{BASE}:manifest.json"]))
names = [f"kanji/{c}.md" for c in selection["members"]]
names += [row["article"] for row in selection["selections"]]
assert len(names) == len(set(names)) == 14
available = set(manifest["files"]) | set(names)
bindings, missing = [], []
for name in names:
    raw = DRAFT.joinpath(*name.split("/")).read_bytes()
    meta = yaml.safe_load(raw.decode().split("---", 2)[1])
    kind = "kanji" if name.startswith("kanji/") else "words"
    for field in ("distractors", "quiz_exclusions", "quiz_distractors"):
        for value in meta.get(field, []):
            target = f"{kind}/{value}.md"
            if target not in available:
                missing.append({"article": name, "field": field, "missing": target})
    bindings.append({"path": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
    destination = OUT.joinpath(*name.split("/"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
scorecard = {
    "schemaVersion": 1, "batch": "204", "round": 0, "baseCommit": BASE,
    "audience": "English-speaking Japanese learners recognizing seven name-use characters and their selected words; not a personal-name reading course.",
    "targetAverage": 4.5, "minimumDimension": 4, "files": bindings,
    "scores": [
        {"dimension": "Correctness", "score": 3, "evidence": "Selected complete dictionary families and named publisher sections read. The preparation guard rejected missing kanji references; complete gates and quiz proof are pending."},
        {"dimension": "Purpose and positioning", "score": 4.5, "evidence": "Openings identify help, fortune, historical designation, remembrance, correction, a fixed place name and temporal/greeting uses."},
        {"dimension": "Readability", "score": 3, "evidence": "Short English paragraphs and kana examples are present; readability lint has not run. Some source qualifications may be too prominent."},
        {"dimension": "Structure", "score": 5, "evidence": "Fourteen new files follow the required section order. Each kanji has a reading table and explicit source-only dispositions."},
        {"dimension": "Time to first success", "score": 4, "evidence": "Every new word has at least two translated examples with kana. History, recognition and model usage are distinguished, without native-speaker certification."},
        {"dimension": "Completeness", "score": 4, "evidence": "Seven selected keys and fourteen source-only dispositions cover all21 member readings. The three set-aside frontier rows are not counted as delivered."},
        {"dimension": "Scannability and visuals", "score": 3, "evidence": "Reading tables and short sections exist; neither current viewport has been inspected."},
        {"dimension": "Economy", "score": 4, "evidence": "Comparisons are bounded, but some source and spelling qualifications repeat."},
        {"dimension": "Maintainability", "score": 4, "evidence": "Exact source selection and identities are recorded privately; the ledger and eight reciprocal baseline edits are pending."},
        {"dimension": "Consistency and accessibility", "score": 3, "evidence": "Kana and consistent headings are present; full links, glyphs, quiz alternatives and narrow-screen access remain unchecked."}
    ],
    "missingReferences": missing,
    "status": "incomplete-first-draft",
    "render": {"desktop": "not inspected", "mobile": "not inspected"},
    "review": "Author scores only; no independent B204 review.",
    "preparationFailure": "b204_prepare.py stopped at its existing-card guard before strokes or production integration."
}
scorecard["average"] = sum(row["score"] for row in scorecard["scores"]) / 10
(OUT / "scorecard.json").write_text(json.dumps(scorecard, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"newArticles": len(bindings), "average": scorecard["average"], "missingReferences": missing,
                  "status": scorecard["status"]}, ensure_ascii=False))
