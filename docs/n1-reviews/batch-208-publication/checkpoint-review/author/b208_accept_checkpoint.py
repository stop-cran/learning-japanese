"""Bind the writer's editorial adjudication to the four serial checkpoint stages."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess

F = Path(__file__).parent
SNAPSHOT = "11b6608ff3a9f4323d45205699b7cfc57a3a3184"
CONTENT = "7148334d9b60997e6d32bea79c70f1ac9140b965"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
draft = (F / "b208-issue-comment.md").read_bytes()
assert sha(draft) == "0daa145001aac7c0a57b8d2f155fd98d718ece822b87572ec465afac03fea617"
packet = F / ("b208-checkpoint-review-" + SNAPSHOT[:12] + "-v3")
assert (packet / "01-draft.md").read_bytes() == draft
for name, row in load(packet / "inventory.json").items():
    raw = (packet / name).read_bytes()
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"]
    assert len(raw.splitlines()) == row["lines"]
correction = load(F / "b208-checkpoint-correction.json")
original = (F / ("b208-checkpoint-review-" + SNAPSHOT[:12]) / "01-draft.md").read_bytes()
assert sha(original) == correction["originalDraftSha256"]
text = original.decode()
for change in correction["changes"]:
    assert text.count(change["before"]) == 1
    text = text.replace(change["before"], change["after"])
second = (F / ("b208-checkpoint-review-" + SNAPSHOT[:12] + "-v2") / "01-draft.md").read_bytes()
assert text.encode() == second and correction["revisedDraftSha256"] == sha(second)
clarity = load(F / "b208-checkpoint-clarity-implementation.json")
assert clarity["originalDraftSha256"] == sha(second)
assert second.decode().count(clarity["before"]) == 1
assert second.decode().replace(clarity["before"], clarity["after"]).encode() == draft
assert clarity["revisedDraftSha256"] == sha(draft)
stages, intervals, final_reviews = [], [], []
for stage, facet, folder, boundary_name, model, expected_draft in (
    ("consistency-initial", "consistency", "b208-checkpoint-reviews",
     "b208-checkpoint-launch-consistency.json", "gpt-6.2-sol", sha(original)),
    ("consistency-confirmation", "consistency", "b208-checkpoint-confirm-reviews",
     "b208-checkpoint-confirm-launch-consistency.json", "gpt-6.2-sol", sha(second)),
    ("comprehensibility-initial", "comprehensibility", "b208-checkpoint-reviews",
     "b208-checkpoint-launch-comprehensibility.json", "gemini-4-neon", sha(second)),
    ("comprehensibility-confirmation", "comprehensibility", "b208-checkpoint-clarity-reviews",
     "b208-checkpoint-clarity-launch-comprehensibility.json", "gemini-4-neon", sha(draft)),
):
    path, = (F / folder).glob(facet + "-*-receipt.json")
    receipt = load(path)
    assert receipt["snapshot"] == SNAPSHOT and receipt["maxCallsPerResponse"] == 1
    assert not receipt["overlappingCalls"] and not receipt["commonMissing"]
    assert receipt["sourceSha256"]["sources/01-draft.md"] == expected_draft
    assert receipt["reports"]
    for number, row in enumerate(receipt["reports"], 1):
        assert sha((path.parent / f"{facet}-report-{number}.md").read_bytes()) == row["sha256"]
    log = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
    offset = receipt["initialEventPrefixBytes"]
    assert sha(log[:offset]) == receipt["initialEventPrefixSha256"]
    segment = log[offset:offset + receipt["eventBytes"]]
    assert sha(segment) == receipt["eventSha256"]
    events = [json.loads(line) for line in segment.splitlines()]
    responses = dict(Counter(e["data"].get("model") for e in events if e["type"] == "assistant.message"))
    usages = dict(Counter(e["data"]["usage"].get("model") for e in events if e["type"] == "session.usage_record"))
    assert responses == receipt["observedResponseModels"]
    assert set(responses) == set(usages) == {model} and responses[model] > 0 and usages[model] > 0
    starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
    ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
    assert starts and ends
    intervals.append({"stage": stage, "facet": facet, "start": min(starts), "end": max(ends)})
    assert sha((F / boundary_name).read_bytes()) == receipt["launchBoundarySha256"]
    row = {
        "stage": stage, "facet": facet, "receipt": path.relative_to(F).as_posix(),
        "receiptSha256": sha(path.read_bytes()), "boundary": boundary_name,
        "reviewedDraftSha256": expected_draft, "observedResponseModels": responses,
        "observedUsageModels": usages, "reportArtifacts": len(receipt["reports"]),
        "disposition": "accepted after correction" if stage.endswith("initial") else "accepted",
    }
    stages.append(row)
    if stage.endswith("confirmation"):
        final_reviews.append({**row, "disposition": "accepted"})
assert all(before["end"] < after["start"] for before, after in zip(intervals, intervals[1:]))
assert {row["facet"] for row in final_reviews} == {"consistency", "comprehensibility"}
assert len(final_reviews) == 2
clarity_proof = {
    "originalDraftSha256": sha(second), "revisedDraftSha256": sha(draft),
    "disposition": "resolved", "otherBytesUnchanged": True,
    "before": clarity["before"], "after": clarity["after"],
    "implementationSha256": sha((F / "b208-checkpoint-clarity-implementation.json").read_bytes()),
    "confirmation": stages[-1],
    "consistencyScope": "C2 approved v2 and had already distinguished the earlier total from the current N1-only subtotal. The writer verified this sole literal clarification against that same evidence. C2 did not reread v3.",
}
proof_path = F / "b208-checkpoint-clarity-correction.json"
if proof_path.exists():
    assert proof_path.read_bytes() == encode(clarity_proof)
else:
    proof_path.write_bytes(encode(clarity_proof))
final_reviews[0]["correction"] = proof_path.name
final_reviews[0]["correctionSha256"] = sha(proof_path.read_bytes())
approved = {
    "approved": True, "snapshot": SNAPSHOT, "contentCommit": CONTENT,
    "draftSha256": sha(draft), "reviews": final_reviews, "reviewStages": stages,
    "openFindings": [],
    "findings": [
        {"id": "checkpoint-C2-F1", "status": "resolved",
         "evidence": "Original reviewer confirms separate valid-signature and author/committer facts in the final draft."},
        {"id": "checkpoint-C2-F2", "status": "resolved",
         "evidence": "Background accounting aside and next-batch status claim removed; sequencing explicitly presented as a plan."},
        {"id": "checkpoint-C3-F1", "status": "resolved",
         "evidence": "The historical1065/163 figures explicitly predate B208's six new kanji. Original clarity reviewer confirmed the one-parenthetical fix."},
    ],
    "optional": [
        {"facet": "consistency", "topic": "Retained-passage and confirmation-round scope", "disposition": "applied and confirmed"},
        {"facet": "consistency", "topic": "Written Alternative versus matched KanaOnly input", "disposition": "applied and confirmed"},
        {"facet": "comprehensibility", "topic": "Spell out the five commit roles", "disposition": "optional; unchanged", "reason": "The five identities and two linked publication endpoints are accurate; not an actionable defect."},
        {"facet": "comprehensibility", "topic": "Repeat俊足 before runner prompt", "disposition": "optional; unchanged", "reason": "The preceding sentence identifies the word and preserves the correct one-way distinction."},
    ],
    "reviewIntervals": intervals,
    "correction": {"path": "b208-checkpoint-correction.json",
                   "sha256": sha((F / "b208-checkpoint-correction.json").read_bytes()),
                   "disposition": "resolved by original reviewer; initial implementation record preserved"},
    "reviewLimits": (
        "Two editorial facets across four serial stages, not new learner-content review. "
        "Consistency read all nine v1 packet/inventory files, then all five narrow confirmation files; "
        "seven unchanged evidence files carry their original reads. Comprehensibility read the complete "
        "v2 packet independently of the other editorial reports, then all five narrow v3 confirmation files. "
        "C2 approved v2; the writer verified the sole historical-count parenthetical against its already-read "
        "evidence, and C3 confirmed v3. No C2 reread of v3 is claimed. Response and usage labels are checked "
        "separately. Original reports and all three drafts remain. "
        "Hash/read extents establish delivery, not comprehension, hidden backend identity or physical process exit."
    ),
}
target = F / "b208-checkpoint-review-acceptance.json"
assert not target.exists()
target.write_bytes(encode(approved))
print(json.dumps({"draftSha256": sha(draft), "stages": stages,
                  "openFindings": [], "unchangedAfterLastConfirmation": True}))
