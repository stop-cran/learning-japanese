"""Record the writer's bounded baseline score and actual checkpoint pixel inspection."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
draft = (F / "b208-issue-comment.md").read_bytes()
render = json.loads((F / "b208-checkpoint-render" / "results.json").read_bytes())
assert sha(draft) == render["draftSha256"] == "dd800659190775eb10f3c0e73b73647c38be7f221cfc298ab9238c14031f9d48"
lint = (F / "b208-checkpoint-readability.txt").read_text("utf-8")
assert "2/2 checks pass" in lint
observed = ["desktop.png", "mobile-part-1.png", "mobile-part-2.png"]
images = {row["file"]: row["sha256"] for row in render["captures"]}
images.update({tile["file"]: tile["sha256"] for row in render["captures"] for tile in row["tiles"]})
for name in observed:
    assert sha((F / "b208-checkpoint-render" / name).read_bytes()) == images[name]
rows = [
    ("Correctness", 5, "Exact two delivery receipts, five identities, source counts and review acceptance; eight live API link targets checked. Unverified native UI and device behavior are explicit."),
    ("Purpose and positioning", 5, "The first screen identifies the published batch, additions and remaining scope."),
    ("Readability", 4, "Both available readability checks pass,12.4 words per sentence. Maintainer-facing terms such as Type and runtime hashes rely on established project context."),
    ("Structure", 5, "Added/progress precede delivery, review, corrections, limits and the next bounded step."),
    ("Time to first success", 4, "The reader can follow the delivered commit, receipt and current ledger; this is a checkpoint, not an installation tutorial."),
    ("Completeness", 5, "Delivery, reconciliation, initial glyph error, remaining work and nonzero diagnostics are stated without declaring the mission finished."),
    ("Scannability and visuals", 5, "Bold paragraph leads and direct links; desktop and the complete overlapping mobile tiles were inspected. No unnecessary diagram or comparison table."),
    ("Economy", 4, "One concise published checkpoint retains the consequential failure and limitations; detailed reports stay linked."),
    ("Maintainability", 5, "Historical snapshot numbers come from bound receipts, source-index counts and acceptance, with exact commit links."),
    ("Consistency and accessibility", 4, "Terminology and credit directions agree with the receipts; no clipped content or horizontal overflow at either width. Not native/phone/accessibility certification."),
]
scores = [{"dimension": name, "score": score, "evidence": evidence} for name, score, evidence in rows]
average = sum(row["score"] for row in scores) / len(scores)
assert average >= 4.5 and min(row["score"] for row in scores) >= 4
record = {
    "audience": "Repository owner/contributors tracking N1 publication; job: know what shipped and what remains.",
    "draftSha256": sha(draft), "target": {"average": 4.5, "minimum": 4},
    "roundZero": scores, "average": average, "rounds": [], "stopped": "Target met at baseline; no wording edits.",
    "readability": {"file": "b208-checkpoint-readability.txt",
                    "sha256": sha((F / "b208-checkpoint-readability.txt").read_bytes())},
    "render": {"record": "b208-checkpoint-render/results.json",
               "sha256": sha((F / "b208-checkpoint-render" / "results.json").read_bytes()),
               "actuallyInspected": [{"file": name, "sha256": images[name]} for name in observed],
               "observation": "All paragraphs and Japanese labels were visible at desktop and across the two overlapping mobile tiles. Links wrapped without clipping; no table, image or anchor failure."},
    "unresolvedRenderFailures": [], "unverifiedClaims": "Explicitly qualified native feedback, device/font behavior and exhaustive guarantees; no affirmative claim that they passed.",
    "limits": "Writer score, not the two independent editorial reviews, a comprehension study or native-app acceptance.",
}
target = F / "b208-checkpoint-document-scorecard.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"draftSha256": sha(draft), "average": average, "targetMet": True,
                  "actuallyInspected": observed, "unresolvedRenderFailures": []}))
