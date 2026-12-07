"""Record the checkpoint's writer baseline and actual desktop/mobile inspection."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
draft = (F / "b209-issue-comment.md").read_bytes()
render_path = F / "b209-checkpoint-render" / "results.json"
render = json.loads(render_path.read_bytes())
assert sha(draft) == render["draftSha256"] == "a65c14d39be77776e8d99fbc945e42a6b753598dded34187c3cbc1f93658bbe8"
lint_path = F / "b209-checkpoint-readability.txt"
assert "2/2 checks pass" in lint_path.read_text("utf-8")
observed = ["desktop.png", "mobile-part-1.png", "mobile-part-2.png", "mobile-part-3.png"]
images = {row["file"]: row["sha256"] for row in render["captures"]}
images.update({tile["file"]: tile["sha256"] for row in render["captures"] for tile in row["tiles"]})
for name in observed:
    assert sha((render_path.parent / name).read_bytes()) == images[name]
rows = [
    ("Correctness", 5, "Both delivery receipts, all five identities, source accounting and accepted reviews checked. Eight public link targets resolve to the asserted objects."),
    ("Purpose and positioning", 5, "First screen identifies the delivered batch, additions and remaining work for issue60 readers."),
    ("Readability", 4, "Both lint checks pass,13.2 words per sentence. Technical parser and evidence terms remain appropriate to this maintainer checkpoint."),
    ("Structure", 5, "Additions/progress precede delivery, review, corrections, evidence limits and the next-step plan."),
    ("Time to first success", 4, "The reader can follow delivery, automated-check and ledger links. This is a progress checkpoint, not a setup tutorial."),
    ("Completeness", 5, "Publication, parser correction, grading-control scope, nonzero legacy lint, deferred content and font work are explicit."),
    ("Scannability and visuals", 5, "Bold paragraph leads and links; all desktop and mobile content visually inspected. A diagram would add no information."),
    ("Economy", 4, "Detailed reports remain linked; the checkpoint preserves material corrections and qualifications without reproducing the review archive."),
    ("Maintainability", 5, "Numbers are bound to identified historical commits, source membership and machine-readable receipts rather than mutable inventory claims."),
    ("Consistency and accessibility", 4, "Numbers and terms match the receipts; no clipping or horizontal overflow in either viewport. Not native/phone/accessibility certification."),
]
scores = [{"dimension": name, "score": score, "evidence": evidence} for name, score, evidence in rows]
average = sum(row["score"] for row in scores) / len(scores)
assert average >= 4.5 and min(row["score"] for row in scores) >= 4
record = {
    "audience": "Repository owner/contributors tracking N1 delivery; job: see what shipped and what remains.",
    "draftSha256": sha(draft), "target": {"average": 4.5, "minimum": 4},
    "roundZero": scores, "average": average, "rounds": [],
    "stopped": "Target met at baseline; no post-baseline wording edit.",
    "readability": {"file": lint_path.name, "sha256": sha(lint_path.read_bytes())},
    "render": {
        "record": "b209-checkpoint-render/results.json", "sha256": sha(render_path.read_bytes()),
        "actuallyInspected": [{"file": name, "sha256": images[name]} for name in observed],
        "observation": "Every paragraph and Japanese label was visible in the1280px desktop image "
                       "and three overlapping390px mobile tiles. Links and code identifiers wrap "
                       "without clipping. No table, image or anchor layout failure.",
    },
    "unresolvedRenderFailures": [],
    "unverifiedClaims": "Native UI/device/font behavior and exhaustive guarantees remain expressly unverified.",
    "limits": "Writer rubric score and pixel inspection, not independent editorial review or learner testing.",
}
target = F / "b209-checkpoint-document-scorecard.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"draftSha256": sha(draft), "average": average, "targetMet": True,
                  "actuallyInspected": observed, "unresolvedRenderFailures": []}))
