"""Supplement the unmodified text receipt with explicit plate-image delivery."""
import hashlib
import json
import sys
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
path = (F / sys.argv[1]).resolve()
assert path.is_relative_to(F.resolve())
receipt = json.loads(path.read_bytes())
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
segment = raw[:receipt["eventBytes"]]
assert sha(segment) == receipt["eventSha256"]
events = [json.loads(line) for line in segment.splitlines() if line.strip()]
ends = {e["data"]["toolCallId"]: e["data"] for e in events
        if e["type"] == "tool.execution_complete"}
folder = F / "b206-review-plates-27f0c05ca057"
inventory_raw = (folder / "inventory.json").read_bytes()
inventory = json.loads(inventory_raw)
assert inventory["snapshot"] == receipt["snapshot"]
plates = {row["plate"]: row for row in inventory["plates"]}
assert set(plates) == {f"article-{i:02}.png" for i in range(12)}
rows = []
for event in events:
    if event["type"] != "tool.execution_start":
        continue
    data = event["data"]
    if data["toolName"].rsplit(".", 1)[-1] != "view":
        continue
    image = Path(data["arguments"]["path"]).resolve()
    if image.parent != folder.resolve() or image.suffix != ".png":
        continue
    plate = plates[image.name]
    source = image.read_bytes()
    assert sha(source) == plate["plateSha256"]
    finish = ends[data["toolCallId"]]
    result = finish.get("result", {})
    images = [{key: block.get(key) for key in ("type", "mimeType", "byteLength")}
              for block in result.get("binaryResultsForLlm", []) if block.get("type") == "image"]
    matches = [item for item in images if item["mimeType"] == "image/png"
               and item["byteLength"] == len(source)]
    text = result.get("content", "").lower()
    omission = any(marker in text for marker in
                   ("maximum image", "image limit", "image omitted", "omitted image"))
    rows.append({
        "article": plate["article"], "plate": image.name, "toolCallId": data["toolCallId"],
        "sha256": sha(source), "sourceBytes": len(source), "sourceCaptures": len(plate["inputs"]),
        "success": finish["success"], "imageResultRecords": images, "omissionNotice": omission,
        "matchingImageBinaryRecord": finish["success"] and len(matches) == 1 and not omission,
    })
record = {
    "snapshot": receipt["snapshot"], "facet": receipt["facet"], "sessionId": receipt["sessionId"],
    "receipt": path.relative_to(F.resolve()).as_posix(), "receiptSha256": sha(path.read_bytes()),
    "eventSegmentBytes": len(segment), "eventSegmentSha256": sha(segment),
    "plateInventorySha256": sha(inventory_raw), "images": rows,
    "distinctPlatesRequested": len({row["plate"] for row in rows}),
    "matchingImageBinaryRecords": sum(row["matchingImageBinaryRecord"] for row in rows),
    "limits": [
        "The unmodified initial receipt audits text and serial/model behavior; this separate supplement recognizes the new plate folder.",
        "Successful binaryResultsForLlm image records, MIME, byte length, retained source hashes and omission notices are checked, not just invocation.",
        "Delivery metadata is not proof of comprehension or native Android behavior. The reviewer's actual reported pixel observations and later rolling-history image evictions remain separately qualified.",
        "Opaque asset identifiers, private prompts and raw event transcripts are not exported.",
    ],
}
target = F / "b206-comprehensibility-image-delivery.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"plates": record["distinctPlatesRequested"],
                  "matchingBinaryRecords": record["matchingImageBinaryRecords"],
                  "sha256": sha(target.read_bytes())}))
