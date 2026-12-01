"""Keep corrected and committed final diagnostics exactly accountable."""
import hashlib
import json
import subprocess
from pathlib import Path

from b178_gate_equality import compare_initial

files = Path(__file__).parent
review = (files / "b178-review-runs/followup-snapshot").read_text("ascii").strip()
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
rows = []
for name in ("quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "word_quiz", "grammar", "lint"):
    before = (files / "b178-gates-review-fixes" / (name + ".txt")).read_bytes()
    after = (files / "b178-gates-integrated-committed" / (name + ".txt")).read_bytes()
    assert before == after, name
    rows.append({"output": name, "bytes": len(after), "sha256": hashlib.sha256(after).hexdigest(),
                 "comparison": "byte-identical"})
before = json.loads((files / "b178-confirmed-word-reading-proof.json").read_bytes())
after = json.loads((files / "b178-word-reading-proof.json").read_bytes())
assert before.pop("snapshot") == review and after.pop("snapshot") == head
assert before == after
for phase in ("review-fixes", "integrated-committed"):
    results = json.loads((files / ("b178-gates-" + phase) / "results.json").read_bytes())
    assert {name: code for name, code in results.items() if code != 0} == {"reading_options": 1, "lint": 1}
record = {
    "reviewedSnapshot": review, "integratedSnapshot": head,
    "allComparedOutputsEqual": True, "outputs": rows,
    "exactStringWordReadingProofEqualExceptSnapshot": True, "finalScopedLintEqualReviewedLint": True,
    "initialToCorrectionDiagnosticDifferences": compare_initial(),
    "limits": "Nine inherited errors and 39 warnings remain. The older かす superset flag is resolved only for the exact tested pools; the printed 香水 flag predates the batch. No native or arbitrary-pool acceptance is inferred."
}
out = files / "b178-integrated-quiz-equality.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": head, "comparedOutputs": len(rows), "allComparedOutputsEqual": True}))
