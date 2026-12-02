"""Bind final committed diagnostics to the already confirmed selector inputs."""
import hashlib
import json
import subprocess
from pathlib import Path

from b180_gate_equality import compare_initial

files = Path(__file__).parent
review = (files / "b180-review-runs" / "final-snapshot").read_text("ascii").strip()
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == review
rows = []
for name in ("quiz_safety", "reading_exposure", "reading_options", "meta_scan",
             "word_quiz", "grammar", "lint"):
    before = (files / "b180-gates-review-fixes" / (name + ".txt")).read_bytes()
    after = (files / "b180-gates-final-committed" / (name + ".txt")).read_bytes()
    assert before == after, name
    rows.append({"output": name, "bytes": len(after), "sha256": hashlib.sha256(after).hexdigest(),
                 "comparison": "byte-identical"})
before = json.loads((files / "b180-confirmed-word-reading-proof.json").read_bytes())
after = json.loads((files / "b180-word-reading-proof.json").read_bytes())
previous = (files / "b180-review-runs" / "followup-snapshot").read_text("ascii").strip()
assert before.pop("snapshot") == previous and after.pop("snapshot") == head
assert before == after
for phase in ("review-fixes", "final-committed"):
    results = json.loads((files / ("b180-gates-" + phase) / "results.json").read_bytes())
    assert {name: code for name, code in results.items() if code != 0} == {"reading_options": 1, "lint": 1}
record = {
    "previousCorrection": previous, "reviewedSnapshot": review, "integratedSnapshot": head,
    "allComparedOutputsEqual": True, "outputs": rows,
    "exactStringWordReadingProofEqualExceptSnapshot": True, "finalScopedLintEqualReviewedLint": True,
    "initialToCorrectionDiagnosticDifferences": compare_initial(),
    "limits": "Eleven inherited errors and 45 warnings remain. The conservative 漸/ざん inventory is distinct from nondrawability in the exact tested pools. The final change is prose-only; all selector inputs remain the same. No native or arbitrary-pool acceptance is inferred.",
}
out = files / "b180-final-quiz-equality.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": head, "comparedOutputs": len(rows), "allComparedOutputsEqual": True}))
