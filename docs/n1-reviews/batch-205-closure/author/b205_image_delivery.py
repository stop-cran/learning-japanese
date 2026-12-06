"""Audit retained image-result records without exporting opaque asset identifiers."""
import hashlib
import json
import sys
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt_path = F / sys.argv[1]
assert receipt_path.resolve().is_relative_to(F.resolve())
receipt = json.loads(receipt_path.read_bytes())
events_raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
offset = receipt.get("initialEventPrefixBytes", 0)
if offset:
    assert sha(events_raw[:offset]) == receipt["initialEventPrefixSha256"]
segment = events_raw[offset:offset + receipt["eventBytes"]]
assert sha(segment) == receipt["eventSha256"]
events = [json.loads(line) for line in segment.splitlines() if line.strip()]
starts = {event["data"]["toolCallId"]: event for event in events
          if event["type"] == "tool.execution_start"}
ends = {event["data"]["toolCallId"]: event for event in events
        if event["type"] == "tool.execution_complete"}
rows = []
for view in receipt["views"]:
    if not view.get("imageRequest"):
        continue
    key = view["toolCallId"]
    start, finish = starts[key]["data"], ends[key]["data"]
    assert finish["success"]
    path = Path(start["arguments"]["path"]).resolve()
    assert path.is_relative_to(F.resolve())
    raw = path.read_bytes()
    assert sha(raw) == view["sha256"]
    blocks = finish["result"].get("binaryResultsForLlm", [])
    images = [{field: block.get(field) for field in ("type", "mimeType", "byteLength")}
              for block in blocks if block.get("type") == "image"]
    matched = [image for image in images if image["mimeType"] == "image/png"
               and image["byteLength"] == len(raw)]
    rows.append({
        "source": path.relative_to(F).as_posix(), "toolCallId": key,
        "sha256": sha(raw), "sourceBytes": len(raw), "imageResultRecords": images,
        "omissionNotice": view["omissionNoticeInResult"],
        "matchingImageBinaryRecord": len(matched) == 1 and not view["omissionNoticeInResult"],
    })
record = {
    "schemaVersion": 1, "snapshot": receipt["snapshot"], "facet": receipt["facet"],
    "sessionId": receipt["sessionId"],
    "receipt": receipt_path.relative_to(F).as_posix(),
    "receiptSha256": sha(receipt_path.read_bytes()),
    "eventSegmentBytes": len(segment), "eventSegmentSha256": sha(segment),
    "imageRequestsAudited": len(rows),
    "matchingImageBinaryRecords": sum(row["matchingImageBinaryRecord"] for row in rows),
    "images": rows,
    "limits": [
        "This checks successful view results' explicit binaryResultsForLlm records, MIME, byte length, retained source hash and omission notices; an invocation alone receives no credit.",
        "Opaque asset identifiers, private prompts and raw event transcripts are not exported.",
        "Delivery metadata is not proof of comprehension, visual correctness, native Android behavior or physical-device testing. Preserve the reviewer's actual stated image scope.",
    ],
}
target = receipt_path.parent / (receipt["facet"] + "-image-delivery-" + sha(segment)[:12] + ".json")
payload = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
print(json.dumps({
    "images": len(rows), "matchingBinaryRecords": record["matchingImageBinaryRecords"],
    "unverified": [row["source"] for row in rows if not row["matchingImageBinaryRecord"]],
    "output": target.name, "sha256": sha(payload),
}))
