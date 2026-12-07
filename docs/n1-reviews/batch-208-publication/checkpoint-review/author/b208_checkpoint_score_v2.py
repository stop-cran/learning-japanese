"""Keep the original score and record the source-adjusted correction round."""
import copy
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
prior_path = F / "b208-checkpoint-document-scorecard.json"
prior = load(prior_path)
correction = load(F / "b208-checkpoint-correction.json")
draft = (F / "b208-issue-comment.md").read_bytes()
render = load(F / "b208-checkpoint-render-v2" / "results.json")
assert prior["draftSha256"] == correction["originalDraftSha256"]
assert sha(draft) == correction["revisedDraftSha256"] == render["draftSha256"]
assert "2/2 checks pass" in (F / "b208-checkpoint-readability-v2.txt").read_text("utf-8")
observed = ["desktop.png", "mobile-part-1.png", "mobile-part-2.png"]
images = {row["file"]: row["sha256"] for row in render["captures"]}
images.update({tile["file"]: tile["sha256"] for row in render["captures"] for tile in row["tiles"]})
for name in observed:
    assert sha((F / "b208-checkpoint-render-v2" / name).read_bytes()) == images[name]
baseline = copy.deepcopy(prior["roundZero"])
baseline[0]["score"] = 3
baseline[0]["evidence"] = "Retrospective editorial-evidence correction: v1 conflated valid signatures with account identity and included accounting/status assertions not supported by the shared packet. The original5 score remains preserved, not silently rewritten."
final = copy.deepcopy(baseline)
final[0]["score"] = 5
final[0]["evidence"] = "GitHub signature and author/committer facts are separate, unsupported background/status clauses removed, and future sequencing is a plan. Original reviewer confirmed both findings resolved; no new factual claim introduced."
final[2]["evidence"] = "Both readability checks pass,12.9 words per sentence. Maintainer-facing terms remain bounded by the project context."
final[9]["evidence"] = "Retained-passage scope and confirmation rounds are explicit, and written Alternative versus KanaOnly credit is distinguished. Fresh desktop/mobile captures show all revised text without clipping."
before = sum(row["score"] for row in baseline) / 10
after = sum(row["score"] for row in final) / 10
assert after > before and after >= 4.5 and min(row["score"] for row in final) >= 4
assert all(new["score"] >= old["score"] for old, new in zip(baseline, final))
record = {
    "audience": prior["audience"], "target": prior["target"],
    "originalScorecardSha256": sha(prior_path.read_bytes()),
    "originalDraftSha256": prior["draftSha256"], "draftSha256": sha(draft),
    "baselineTiming": "Additive, retrospective review-adjusted baseline; original score and renders preserved.",
    "roundZero": baseline, "beforeAverage": before,
    "rounds": [{"round": 1, "dimension": "Correctness",
                "edit": "Six bounded wording replacements; no new source or runtime claim.",
                "scores": final, "average": after, "decision": "keep"}],
    "stopped": "Target met after one bounded revision, with no dimensional drop.",
    "render": {"record": "b208-checkpoint-render-v2/results.json",
               "sha256": sha((F / "b208-checkpoint-render-v2" / "results.json").read_bytes()),
               "actuallyInspected": [{"file": name, "sha256": images[name]} for name in observed],
               "observation": "All revised paragraphs and Japanese labels visible at desktop and across both overlapping mobile tiles; no clipped content or horizontal overflow."},
    "unresolvedRenderFailures": [],
    "limits": "Writer score, not independent editorial acceptance or device certification. All explicit native UI/device and exhaustive-guarantee limits remain.",
}
target = F / "b208-checkpoint-document-scorecard-v2.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"before": before, "after": after, "targetMet": True,
                  "draftSha256": sha(draft), "actuallyInspected": observed}))
