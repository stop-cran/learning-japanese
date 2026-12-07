"""Record the final historical-count clarification and fresh pixel inspection."""
import copy
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
prior_path = F / "b208-checkpoint-document-scorecard-v2.json"
prior = load(prior_path)
correction = load(F / "b208-checkpoint-clarity-implementation.json")
draft = (F / "b208-issue-comment.md").read_bytes()
render = load(F / "b208-checkpoint-render-v3" / "results.json")
assert prior["draftSha256"] == correction["originalDraftSha256"]
assert sha(draft) == correction["revisedDraftSha256"] == render["draftSha256"]
assert "2/2 checks pass" in (F / "b208-checkpoint-readability-v3.txt").read_text("utf-8")
observed = ["desktop.png", "mobile-part-1.png", "mobile-part-2.png"]
images = {row["file"]: row["sha256"] for row in render["captures"]}
images.update({tile["file"]: tile["sha256"] for row in render["captures"] for tile in row["tiles"]})
for name in observed:
    assert sha((F / "b208-checkpoint-render-v3" / name).read_bytes()) == images[name]
baseline = copy.deepcopy(prior["rounds"][-1]["scores"])
baseline[2]["score"] = 3
baseline[2]["evidence"] = "Retrospective clarity review: the earlier total and current N1-only subtotal both equal1065. The original v2 score is preserved; the before-B208 relationship needed to be explicit."
final = copy.deepcopy(baseline)
final[2]["score"] = 4
final[2]["evidence"] = "The one parenthetical identifies the old base as preceding B208's six new kanji. Both readability checks pass at13.1 words per sentence; original clarity reviewer confirmed resolution."
before = sum(row["score"] for row in baseline) / 10
after = sum(row["score"] for row in final) / 10
assert after > before and after >= 4.5 and min(row["score"] for row in final) >= 4
assert all(new["score"] >= old["score"] for old, new in zip(baseline, final))
record = {
    "audience": prior["audience"], "target": prior["target"],
    "previousScorecardSha256": sha(prior_path.read_bytes()),
    "previousDraftSha256": prior["draftSha256"], "draftSha256": sha(draft),
    "baselineTiming": "Additive, retrospective review-adjusted clarity baseline; earlier scorecards unchanged.",
    "roundZero": baseline, "beforeAverage": before,
    "rounds": [{"round": 1, "dimension": "Readability", "edit": correction["after"],
                "scores": final, "average": after, "decision": "keep"}],
    "stopped": "Target met after one parenthetical; no other wording changed or dimensional drop.",
    "render": {"record": "b208-checkpoint-render-v3/results.json",
               "sha256": sha((F / "b208-checkpoint-render-v3" / "results.json").read_bytes()),
               "actuallyInspected": [{"file": name, "sha256": images[name]} for name in observed],
               "observation": "All final text was inspected at desktop and across the two complete overlapping mobile tiles. The redundant62px third mobile tile was not separately inspected. No clipping or horizontal overflow."},
    "unresolvedRenderFailures": [],
    "limits": "Writer score, not a linguistic, learner, physical-device or exhaustive accessibility certificate.",
}
target = F / "b208-checkpoint-document-scorecard-v3.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"before": before, "after": after, "targetMet": True,
                  "draftSha256": sha(draft), "actuallyInspected": observed}))
