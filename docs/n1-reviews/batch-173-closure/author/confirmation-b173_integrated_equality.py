"""Verify that unrelated integration did not change reviewed quiz behavior."""
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
review = (files / "b173-review-runs/followup-snapshot").read_text("ascii").strip()
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
rows = []
for name in ("quiz_safety", "reading_exposure", "reading_options", "meta_scan", "word_quiz", "grammar"):
    before = (files / "b173-gates-review-fixes" / (name + ".txt")).read_bytes()
    after = (files / "b173-gates-integrated" / (name + ".txt")).read_bytes()
    assert before == after, name
    rows.append({"output": name, "bytes": len(after), "sha256": hashlib.sha256(after).hexdigest()})
packet = Path(json.loads((files / "b173-panel-state.json").read_bytes())["packet"])
before = json.loads((packet / "confirm-word-reading-proof.json").read_bytes())
after = json.loads((files / "b173-word-reading-proof.json").read_bytes())
assert before.pop("snapshot") == review and after.pop("snapshot") == head
assert before == after
for phase in ("review-fixes", "integrated", "integrated-committed"):
    results = json.loads((files / ("b173-gates-" + phase) / "results.json").read_bytes())
    assert {name: code for name, code in results.items() if code != 0} == {"lint": 1}
assert (files / "b173-gates-review-fixes/lint.txt").read_bytes() == (files / "b173-gates-integrated-committed/lint.txt").read_bytes()
record = {"reviewedSnapshot": review, "integratedSnapshot": head,
          "allComparedOutputsEqual": True, "outputs": rows,
          "exactStringWordReadingProofEqualExceptSnapshot": True,
          "finalScopedLintEqualReviewedLint": True,
          "limits": "Equality preserves the named evidence and its original limits, not native execution or semantic approval of every reverse option. Pre-commit lint included unrelated upstream staged cards and is retained separately."}
(files / "b173-integrated-quiz-equality.json").write_text(json.dumps(record, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
