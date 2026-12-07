"""Record the checkpoint rubric only after explicitly named images are inspected."""
from pathlib import Path
import hashlib
import json
import sys

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
draft = (F / "b210-issue-comment.md").read_bytes()
render_path = F / "b210-checkpoint-render/results.json"
render = json.loads(render_path.read_bytes())
assert sha(draft) == render["draftSha256"]
lint_path = F / "b210-checkpoint-readability.txt"
assert "2/2 checks pass" in lint_path.read_text("utf-8")
observed = sys.argv[1:]
expected = ["desktop.png"] + [tile["file"] for row in render["captures"] for tile in row["tiles"]]
assert observed == expected, "Name the desktop image and every actually inspected mobile tile."
images = {row["file"]: row["sha256"] for row in render["captures"]}
images.update({tile["file"]: tile["sha256"] for row in render["captures"] for tile in row["tiles"]})
for name in observed:
    assert sha((render_path.parent / name).read_bytes()) == images[name]
rows = [
    ("Correctness", 5, "Both delivery receipts, all seven signatures, source accounting and accepted reviews checked; all public links resolved to the asserted objects."),
    ("Purpose and positioning", 5, "First screen identifies the delivered batch, additions and remaining work for issue60 readers."),
    ("Readability", 4, "Both actual lint checks pass; necessary source-policy and finite-test qualifications remain explicit."),
    ("Structure", 5, "Additions and progress precede delivery, review, corrections, qualifications, evidence limits and next work."),
    ("Time to first success", 4, "Delivery, automated-check, closure and ledger links are available; this is a progress checkpoint, not a setup tutorial."),
    ("Completeness", 5, "Publication, all six corrections, policy caveats, read/process limits, nonzero diagnostics and remaining font work are explicit."),
    ("Scannability and visuals", 5, "Bold paragraph leads and links; all desktop/mobile text visually inspected. A diagram would add no information."),
    ("Economy", 4, "Long reports remain linked; the checkpoint includes material qualifications without reproducing the archive."),
    ("Maintainability", 5, "Counts identify historical commits, frozen source membership and machine-readable receipts."),
    ("Consistency and accessibility", 4, "Counts/terms match receipts and links/text wrap without clipping; no native phone or accessibility certification."),
]
scores = [{"dimension": name, "score": score, "evidence": evidence} for name, score, evidence in rows]
average = sum(row["score"] for row in scores) / len(scores)
assert average >= 4.5 and min(row["score"] for row in scores) >= 4
record = {
    "audience": "Owner/contributors tracking N1 delivery; job: see what shipped and what remains.",
    "draftSha256": sha(draft), "target": {"average": 4.5, "minimum": 4},
    "roundZero": scores, "average": average, "rounds": [],
    "stopped": "Target met at baseline; no post-baseline wording edit.",
    "readability": {"file": lint_path.name, "sha256": sha(lint_path.read_bytes())},
    "render": {
        "record": "b210-checkpoint-render/results.json", "sha256": sha(render_path.read_bytes()),
        "actuallyInspected": [{"file": name, "sha256": images[name]} for name in observed],
        "observation": "All paragraphs and Japanese labels were inspected at1280px desktop and in the named overlapping390px mobile tiles. Text and links wrap without clipping; no unresolved layout failure.",
    },
    "unresolvedRenderFailures": [],
    "unverifiedClaims": "Exhaustive linguistic/runtime behavior and Android/phone/font acceptance remain expressly unverified.",
    "limits": "Writer rubric/pixel record, not another independent review or learner test.",
}
target = F / "b210-checkpoint-document-scorecard.json"
assert not target.exists()
target.write_bytes((json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode())
print(json.dumps({"draftSha256": sha(draft), "average": average, "targetMet": True,
                  "actuallyInspected": observed, "unresolvedRenderFailures": []}))
