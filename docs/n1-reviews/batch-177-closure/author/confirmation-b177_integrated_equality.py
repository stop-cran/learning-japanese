"""Compare B177's committed final checks to the exact corrected evidence."""
import hashlib
import json
import subprocess
from pathlib import Path

from b177_gate_equality import compare_initial, names

files = Path(__file__).parent
review = (files / "b177-review-runs/followup-snapshot").read_text("ascii").strip()
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
rows = []
for name in names:
    before = (files / "b177-gates-review-fixes" / (name + ".txt")).read_bytes()
    after = (files / "b177-gates-integrated-committed" / (name + ".txt")).read_bytes()
    if name == "lint":
        assert sorted(before.decode().splitlines()) == sorted(after.decode().splitlines())
    else:
        assert before == after, name
    rows.append({"output": name, "bytes": len(after), "sha256": hashlib.sha256(after).hexdigest(),
                 "comparison": "identical diagnostic multiset" if name == "lint" else "byte-identical"})
before = json.loads((files / "b177-confirmed-word-reading-proof.json").read_bytes())
after = json.loads((files / "b177-word-reading-proof.json").read_bytes())
assert before.pop("snapshot") == review and after.pop("snapshot") == head
assert before == after
for phase in ("review-fixes", "integrated-committed"):
    results = json.loads((files / ("b177-gates-" + phase) / "results.json").read_bytes())
    assert {name: code for name, code in results.items() if code != 0} == {"lint": 1}
record = {
    "reviewedSnapshot": review, "integratedSnapshot": head,
    "allComparedOutputsEqual": True, "outputs": rows,
    "exactStringWordReadingProofEqualExceptSnapshot": True, "finalScopedLintEqualReviewedLint": True,
    "initialToCorrectionDiagnosticDifferences": compare_initial(),
    "limits": "The corrected and final diagnostics agree, allowing only lint print order. The original-to-correction note-location and substring observations remain explicit. No native execution, arbitrary-pool safety or fresh linguistic review is inferred."
}
out = files / "b177-integrated-quiz-equality.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": head, "comparedOutputs": len(rows), "allComparedOutputsEqual": True}))
