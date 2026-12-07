"""Bind the writer's explicit editorial decisions to the original review records."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import subprocess

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
decision_path = F / "b209-checkpoint-adjudication.json"
decision = load(decision_path)
assert decision["approved"] is True and not decision["openFindings"]
snapshot = decision["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
draft = (F / "b209-issue-comment.md").read_bytes()
assert sha(draft) == decision["draftSha256"]
packet = F / ("b209-checkpoint-review-" + snapshot[:12])
assert (packet / "01-draft.md").read_bytes() == draft
for name, row in load(packet / "inventory.json").items():
    raw = (packet / name).read_bytes()
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"]
    assert len(raw.splitlines()) == row["lines"]
stages, intervals = [], []
assert {row["facet"] for row in decision["reviews"]} == {"consistency", "comprehensibility"}
assert len(decision["reviews"]) == 2
for chosen in decision["reviews"]:
    facet = chosen["facet"]
    assert chosen["disposition"] == "accepted"
    path, = (F / "b209-checkpoint-reviews").glob(facet + "-*-receipt.json")
    receipt = load(path)
    assert receipt["snapshot"] == snapshot and receipt["maxCallsPerResponse"] == 1
    assert not receipt["overlappingCalls"] and not receipt["commonMissing"]
    assert receipt["sourceSha256"]["sources/01-draft.md"] == sha(draft)
    assert receipt["reports"] and chosen["reportSha256"] == [row["sha256"] for row in receipt["reports"]]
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
    model = chosen["actualResponseAndUsageModel"]
    assert set(responses) == set(usages) == {model} and responses[model] > 0 and usages[model] > 0
    starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
    ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
    assert starts and ends
    intervals.append({"stage": facet, "facet": facet, "start": min(starts), "end": max(ends)})
    boundary_name = "b209-checkpoint-launch-" + facet + ".json"
    assert sha((F / boundary_name).read_bytes()) == receipt["launchBoundarySha256"]
    stages.append({
        "stage": facet, "facet": facet, "receipt": path.relative_to(F).as_posix(),
        "receiptSha256": sha(path.read_bytes()), "boundary": boundary_name,
        "reviewedDraftSha256": sha(draft), "observedResponseModels": responses,
        "observedUsageModels": usages, "reportArtifacts": len(receipt["reports"]),
        "disposition": "accepted",
    })
assert [row["facet"] for row in stages] == ["consistency", "comprehensibility"]
assert intervals[0]["end"] < intervals[1]["start"]
approved = {
    "approved": True, "snapshot": snapshot, "contentCommit": decision["contentCommit"],
    "draftSha256": sha(draft), "reviews": stages, "reviewStages": stages, "reviewIntervals": intervals,
    "openFindings": [], "findings": decision["findings"], "optional": decision["optional"],
    "packets": [{"folder": packet.name, "label": "packet",
                 "inventorySha256": sha((packet / "inventory.json").read_bytes())}],
    "reviewLimits": decision["reviewLimits"],
    "writerAdjudication": {"source": decision_path.name, "sha256": sha(decision_path.read_bytes())},
}
target = F / "b209-checkpoint-review-acceptance.json"
assert not target.exists()
target.write_bytes(encode(approved))
print(json.dumps({"draftSha256": sha(draft), "stages": stages, "openFindings": [],
                  "unchangedAfterReviews": True}))
