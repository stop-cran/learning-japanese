"""Freeze review-delta expectations before changing the B201 quiz declarations."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
SNAPSHOT = "39c357fdff8467546d66eb18c2460b8c25e2408a"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
out = F / "b201-review-guard-cases.json"
scorecard = F / "b201-review-readable-rounds.json"
assert not out.exists() and not scorecard.exists()
initial = json.loads(subprocess.check_output([
    "git", "show", SNAPSHOT + ":docs/n1-sources/batch-201-progress.json",
]))
word_pairs = [("霊魂", "悪霊"), ("魂", "悪霊"), ("沸騰", "発酵")]
kanji_pairs = [("魂", "鬼"), ("魂", "魅"), ("麗", "佳")]
declarations = initial["wordQuizAudit"]["directExclusions"]
for a, b in word_pairs:
    row, = [row for row in declarations if row["word"] == a]
    assert b not in row["exclude"]
    row["exclude"].append(b)
assert sum(len(row["exclude"]) for row in declarations) == 43
record = {
    "initialReviewSnapshot": SNAPSHOT,
    "beforeManifestVersion": json.loads((ROOT / "manifest.json").read_bytes())["contentVersion"],
    "newWordPairs": word_pairs, "newKanjiPairs": kanji_pairs,
    "wordQuizAudit": {"directExclusions": declarations},
    "expectation": "Literal source-adjudicated pair expectations, independent of current card declarations.",
    "limits": "The original 40 cases are retained. The three additional word and three additional kanji cases are review-delta checks, not a corpus-wide semantic certification.",
}
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
names = [f"kanji/{char}.md" for char in "騰髄魂麗麻"]
baseline = {
    "scope": names,
    "audience": "English-speaking Japanese learner recognizing the five kanji, their readings and useful words.",
    "job": "Understand the meanings, distinguish practice from recognition, and follow the selected examples without authoring-pipeline knowledge.",
    "targetAverage": 4.5, "minimumDimension": 4,
    "beforeManifestVersion": record["beforeManifestVersion"],
    "beforeFiles": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in names},
    "rounds": [{
        "round": 0, "scores": [4, 5, 3, 5, 4, 4, 4, 4, 5, 4], "average": 4.2,
        "evidence": [
            "Correctness: source-grounded current drafts; independent review corrections and confirmation remain open.",
            "Purpose: each first screen names a meaning and useful linked words.",
            "Readability: 麗 and 麻 still expose priority tags, pinned/frozen terminology and batch internals; 騰 has unexplained search-only; 髄 lacks a なずき gloss.",
            "Structure: established meaning, reading, common-word and notes sequence.",
            "First success: selected reading examples are linked and recognition rows are labeled.",
            "Completeness: full source readings are retained; the archaic なずき explanation needs a short gloss.",
            "Scannability: original 1280/390 article pairs and table-edge sheets were inspected; 騰's intermediate correction has fresh inspected captures.",
            "Economy: priority explanations repeat in table cells and notes.",
            "Maintainability: detailed source decisions live in source records; the manifest is generated.",
            "Accessibility: original rendered rows and intermediate 騰 table remain reachable; any next revision needs fresh render evidence.",
        ],
        "decision": "Baseline recorded before this review-delta edit; preserve the earlier 騰-only scorecard separately.",
    }],
    "status": "Baseline only; no corrected render or independent acceptance claimed.",
}
scorecard.write_text(json.dumps(baseline, ensure_ascii=False, indent=2) + "\n",
                     "utf-8", newline="\n")
print(json.dumps({"wordCases": 43, "newWordPairs": word_pairs,
                  "newKanjiPairs": kanji_pairs, "baselineAverage": 4.2}, ensure_ascii=False))
