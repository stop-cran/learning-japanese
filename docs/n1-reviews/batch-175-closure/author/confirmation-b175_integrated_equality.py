"""Compare final B175 checks with the exact evidence supplied for confirmation."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
review = (files / "b175-review-runs" / "followup-snapshot").read_text("ascii").strip()
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
rows = []
for name in ("quiz_safety", "reading_exposure", "reading_options", "meta_scan", "word_quiz", "grammar", "lint"):
    phase = "review-final" if name in {"lint", "meta_scan"} else "review-fixes"
    before = (files / ("b175-gates-" + phase) / (name + ".txt")).read_bytes()
    after = (files / "b175-gates-integrated-committed" / (name + ".txt")).read_bytes()
    assert before == after, name
    rows.append({"output": name, "bytes": len(after), "sha256": hashlib.sha256(after).hexdigest(),
                 "comparisonPhase": phase})
packet = Path(json.loads((files / "b175-panel-state.json").read_bytes())["packet"])
before = json.loads((packet / "confirm-word-reading-proof.json").read_bytes())
after = json.loads((files / "b175-word-reading-proof.json").read_bytes())
assert before.pop("snapshot") == review and after.pop("snapshot") == head
assert before == after
for phase in ("review-fixes", "integrated-committed"):
    results = json.loads((files / ("b175-gates-" + phase) / "results.json").read_bytes())
    assert {name: code for name, code in results.items() if code != 0} == {"reading_options": 1, "lint": 1}
record = {
    "reviewedSnapshot": review, "integratedSnapshot": head,
    "allComparedOutputsEqual": True, "outputs": rows,
    "exactStringWordReadingProofEqualExceptSnapshot": True, "finalScopedLintEqualReviewedLint": True,
    "limits": "Equality preserves the named evidence and its original limits, including the static reading-options superset and pre-existing lint. No native execution, arbitrary-pool safety or fresh linguistic review is inferred."
}
out = files / "b175-integrated-quiz-equality.json"
assert not out.exists()
out.write_text(json.dumps(record, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
