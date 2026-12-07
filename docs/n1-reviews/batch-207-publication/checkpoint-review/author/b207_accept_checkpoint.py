"""Accept the unchanged checkpoint after both serial editorial reviews."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess

F = Path(__file__).parent
SNAPSHOT = "ec37f37789fa2a1b8139c2335d933fefb6ae8743"
CONTENT = "8865769a9a0403e1c1f6f9a9dda16710352b0c83"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
packet = F / ("b207-checkpoint-review-" + SNAPSHOT[:12])
draft = (F / "b207-issue-comment.md").read_bytes()
assert draft == (packet / "01-draft.md").read_bytes()
assert sha(draft) == "68b48af0bb419793a69746d318b433335161b1ca6949a32a1ba55da0ec91fc77"
inventory_raw = (packet / "inventory.json").read_bytes()
assert sha(inventory_raw) == "c53697e4037837544d9536461f261fe8c5b77700a3c5d57dc5fc2a60670d7f94"
for name, row in json.loads(inventory_raw).items():
    raw = (packet / name).read_bytes()
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"]
    assert len(raw.splitlines()) == row["lines"]
reviews, intervals, records = [], [], {}
for facet, model, count in (
    ("consistency", "gpt-6.2-sol", 14),
    ("comprehensibility", "gemini-4-neon", 10),
):
    path, = (F / "b207-checkpoint-reviews").glob(facet + "-*-receipt.json")
    receipt = load(path)
    assert receipt["snapshot"] == SNAPSHOT and receipt["maxCallsPerResponse"] == 1
    assert not receipt["overlappingCalls"] and not receipt["commonMissing"]
    assert receipt["sourceSha256"]["sources/01-draft.md"] == sha(draft)
    assert receipt["observedResponseModels"] == {model: count}
    assert len(receipt["reports"]) == 2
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
    assert responses == usages == receipt["observedResponseModels"]
    starts = [e["timestamp"] for e in events if e["type"] == "assistant.turn_start"]
    ends = [e["timestamp"] for e in events if e["type"] == "assistant.turn_end"]
    assert starts and ends
    intervals.append({"facet": facet, "start": min(starts), "end": max(ends)})
    records[facet] = receipt
    reviews.append({
        "facet": facet, "receipt": path.relative_to(F).as_posix(),
        "receiptSha256": sha(path.read_bytes()), "reviewedDraftSha256": sha(draft),
        "observedResponseModels": responses, "observedUsageModels": usages,
        "disposition": "accepted",
    })
assert intervals[0]["end"] < intervals[1]["start"]
view, = [row for row in records["comprehensibility"]["views"]
         if row["source"] == "sources/inventory.json"]
actual_lines = len(inventory_raw.splitlines())
assert view["first"] == 1 and view["matched"] == actual_lines
assert view["outputSha256"] == sha(inventory_raw)
erratum = {
    "scope": "Writer verification of the inventory citation; original report remains unchanged.",
    "file": "inventory.json", "reportedFinalLine": 38, "actualDeliveredFinalLine": actual_lines,
    "needsCorrection": actual_lines != 38,
    "exactFullOutputSha256": view["outputSha256"],
    "limit": "Exact complete returned text establishes delivery, not comprehension.",
}
erratum_path = F / "b207-checkpoint-citation-verification.json"
assert not erratum_path.exists()
erratum_path.write_bytes(encode(erratum))
approved = {
    "approved": True, "snapshot": SNAPSHOT, "contentCommit": CONTENT,
    "draftSha256": sha(draft), "reviews": reviews, "openFindings": [],
    "findings": {
        "consistency": "No actionable factual, count, link or scope defect established.",
        "comprehensibility": "No actionable comprehensibility, tone or scope-separation defect established.",
    },
    "optional": [
        {"facet": "comprehensibility", "topic": "List the four retained kanji cards explicitly",
         "disposition": "optional; unchanged", "reason": "Existing scope and linked ledger are accurate; not a defect in the bounded checkpoint."},
        {"facet": "comprehensibility", "topic": "Name initial/correction/closure/receipt commit roles",
         "disposition": "optional; unchanged", "reason": "Four-commit claim is verified and the two delivery endpoints are correctly identified."},
        {"facet": "comprehensibility", "topic": "Mention the removed note's dangling-reference aspect",
         "disposition": "optional; unchanged", "reason": "The source-dependent inference and its removal are accurately summarized; both facets remain in the linked closure."},
    ],
    "reviewIntervals": intervals,
    "citationVerification": {"file": erratum_path.name, "sha256": sha(erratum_path.read_bytes())},
    "reviewLimits": (
        "Two sequential editorial facets reviewed the exact unchanged final draft, not a new learner-content review. "
        "GPT freshly checked named Git objects and the open Android issue endpoint; delivery and model claims "
        "still rest on the recorded exact-run receipts. Gemini used the supplied packet without fresh URL/hash "
        "or pixel checks. All seven source files were delivered completely to both. Response and usage labels "
        "match; no hidden backend dispatch identity or physical CLI exit is inferred. Original reports and optional "
        "suggestions remain preserved. No post-review draft edits were made."
    ),
}
target = F / "b207-checkpoint-review-acceptance.json"
assert not target.exists()
target.write_bytes(encode(approved))
print(json.dumps({"draftSha256": sha(draft), "models": {
    row["facet"]: row["observedResponseModels"] for row in reviews},
    "openFindings": [], "unchangedAfterReviews": True, "citationVerification": erratum}))
