"""Separate actual image delivery from unchanged encoded-byte length."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
audit_path = F / "b206-comprehensibility-image-delivery.json"
audit = json.loads(audit_path.read_bytes())
receipt = json.loads((F / audit["receipt"]).read_bytes())
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()[:receipt["eventBytes"]]
assert sha(raw) == receipt["eventSha256"]
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
starts = {e["data"]["toolCallId"]: e["data"] for e in events if e["type"] == "tool.execution_start"}
ends = {e["data"]["toolCallId"]: e["data"] for e in events if e["type"] == "tool.execution_complete"}
rows = []
for row in audit["images"]:
    start, end = starts[row["toolCallId"]], ends[row["toolCallId"]]
    blocks = [b for b in end["result"].get("binaryResultsForLlm", []) if b.get("type") == "image"]
    assert len(blocks) == 1 and end["success"] and not row["omissionNotice"]
    block = blocks[0]
    assert block["mimeType"] == "image/png" and block["byteLength"] > 0
    assert block["description"] == "Image file at path " + start["arguments"]["path"]
    rows.append({
        "plate": row["plate"], "sourceSha256": row["sha256"],
        "sourceBytes": row["sourceBytes"], "returnedImageBytes": block["byteLength"],
        "imageResultDescribesRequestedPath": True,
        "encodedByteLengthUnchanged": block["byteLength"] == row["sourceBytes"],
    })
record = {
    "snapshot": audit["snapshot"], "auditSha256": sha(audit_path.read_bytes()),
    "actualImageBinaryResults": len(rows),
    "unchangedEncodedByteLengths": sum(r["encodedByteLengthUnchanged"] for r in rows),
    "images": rows,
    "clarification": "All 12 successful calls returned an explicit PNG image binary result described as the requested plate. Five returned byte lengths equal their saved files; seven differ. The original matchingImageBinaryRecord count of 5 means byte-length matches, not that only five images were delivered.",
    "limits": [
        "The cause of the seven changed encoded lengths was not established. Do not claim exact returned-image byte or pixel equality for them.",
        "The saved plates' 31 lossless source-capture checks remain independent of any view-tool processing.",
        "Actual rendering comprehension is the reviewer's reported observation, not proved by delivery metadata. Later rolling-history image eviction is not evidence that these successful image-result calls failed.",
    ],
}
target = F / "b206-comprehensibility-image-clarification.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"actualImageBinaryResults": len(rows), "sameEncodedLength": record["unchangedEncodedByteLengths"],
                  "sha256": sha(target.read_bytes())}))
