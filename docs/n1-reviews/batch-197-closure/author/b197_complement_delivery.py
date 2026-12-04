"""Verify the finite complement using only the already-frozen initial event prefix."""
import hashlib
import json
from pathlib import Path

f = Path(__file__).parent
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())
receipt = f / "b197-review-runs/consistency-67ff295319fb-receipt.json"
r = load(receipt)
assert r["snapshot"] == "76d44067bd16201e0c3f82b95dd9c040790925aa"
assert r["maxCallsPerResponse"] == 1 and not r["overlappingCalls"]
raw = (f.parent.parent / r["sessionId"] / "events.jsonl").read_bytes()[:r["eventBytes"]]
assert sha(raw) == r["eventSha256"]
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
finished = {e["data"]["toolCallId"]: e["data"] for e in events if e["type"] == "tool.execution_complete"}
packet = f / "b197-remaining-counterparts-76d44067bd16"
inventory = load(packet / "inventory.json")
seen, calls, missing = {}, [], {}
for e in events:
    if e["type"] != "tool.execution_start" or e["data"]["toolName"] != "view":
        continue
    data = e["data"]
    path = Path(data["arguments"]["path"])
    if path.parent != packet or path.suffix != ".txt":
        continue
    done = finished[data["toolCallId"]]
    assert done["success"]
    first = (data["arguments"].get("view_range") or [1])[0]
    rows = path.read_text("utf-8-sig").splitlines()
    output = done["result"]["content"].splitlines()
    count = 0
    for i, (actual, wanted) in enumerate(zip(output, rows[first-1:]), first):
        if actual not in (wanted, f"L{i}:{wanted}"):
            break
        count += 1
    seen.setdefault(path.name, set()).update(range(first, first+count))
    calls.append(dict(file=path.name, toolCallId=data["toolCallId"], first=first, matched=count))
for part in inventory["parts"]:
    b = (packet / part["file"]).read_bytes()
    assert sha(b) == part["sha256"] and len(b) == part["bytes"]
    assert len(b.decode().splitlines()) == part["lines"]
    absent = sorted(set(range(1, part["lines"]+1)) - seen.get(part["file"], set()))
    if absent:
        missing[part["file"]] = absent
required = set(inventory["requiredArticles"])
prior = set(inventory["priorReportedCompleteArticles"])
remaining = {row["article"] for row in inventory["remainingArticles"]}
assert remaining == required - prior and len(remaining) == 88
assert not missing, missing
result = dict(snapshot=r["snapshot"], initialEventBytes=r["eventBytes"],
              initialEventSha256=r["eventSha256"], receiptSha256=sha(receipt.read_bytes()),
              requiredArticles=len(required), previouslyReportedInRoster=len(required & prior),
              remainingArticles=len(remaining), fullyDeliveredParts=len(inventory["parts"]),
              matchedLines=sum(len(v) for v in seen.values()), calls=calls, missing=missing,
              limits="Verifies actual delivered complement lines at the immutable initial prefix, not later confirmation "
                     "events or comprehension. Earlier75 reported bodies include22 outside the141-body roster;53 are in it.")
payload = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode()
out = f / "b197-complement-delivery-67ff295319fb.json"
if out.exists():
    assert out.read_bytes() == payload
else:
    out.write_bytes(payload)
print(json.dumps({k: v for k, v in result.items() if k != "calls"}, ensure_ascii=False))
