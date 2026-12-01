"""Check integrated quiz evidence against the confirmed B174 snapshot."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
review = (files / "b174-review-runs/followup-snapshot").read_text("ascii").strip()
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
rows = []
for name in ("quiz_safety", "reading_exposure", "reading_options", "meta_scan", "word_quiz", "grammar", "lint"):
    before = (files / "b174-gates-review-fixes" / (name + ".txt")).read_bytes()
    after = (files / "b174-gates-integrated-committed" / (name + ".txt")).read_bytes()
    assert before == after, name
    rows.append({"output": name, "bytes": len(after), "sha256": hashlib.sha256(after).hexdigest()})
packet = Path(json.loads((files / "b174-panel-state.json").read_bytes())["packet"])
before = json.loads((packet / "confirm-word-reading-proof.json").read_bytes())
after = json.loads((files / "b174-word-reading-proof.json").read_bytes())
assert before.pop("snapshot") == review and after.pop("snapshot") == head
assert before == after
for phase in ("review-fixes", "integrated-committed"):
    results = json.loads((files / ("b174-gates-" + phase) / "results.json").read_bytes())
    assert {name: code for name, code in results.items() if code != 0} == {"lint": 1}
record = {"reviewedSnapshot": review, "integratedSnapshot": head,
          "allComparedOutputsEqual": True, "outputs": rows,
          "exactStringWordReadingProofEqualExceptSnapshot": True,
          "finalScopedLintEqualReviewedLint": True,
          "limits": "Equality preserves the named evidence and its original limits, not native execution or semantic approval of every reverse option. Packaging and source-base audit outputs legitimately change and have separate gates."}
(files / "b174-integrated-quiz-equality.json").write_text(json.dumps(record, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
