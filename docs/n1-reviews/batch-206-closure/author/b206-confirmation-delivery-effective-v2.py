"""Audit additive text and image delivery without exporting private events."""
import hashlib
import json
import sys
from pathlib import Path

F = Path(__file__).parent.resolve()
sha = lambda value: hashlib.sha256(value).hexdigest()
receipt_path = (F / sys.argv[1]).resolve()
assert receipt_path.is_relative_to(F)
receipt_raw = receipt_path.read_bytes()
receipt = json.loads(receipt_raw)
assert receipt["snapshot"] == "b53d172f397de43874395f39146358922d5bb5d0"
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
offset = receipt.get("priorEventPrefixBytes", receipt.get("initialEventPrefixBytes", 0))
prefix = receipt.get("priorEventPrefixSha256", receipt.get("initialEventPrefixSha256"))
assert offset and sha(raw[:offset]) == prefix
segment = raw[offset:offset + receipt["eventBytes"]]
assert sha(segment) == receipt["eventSha256"]
events = [json.loads(line) for line in segment.splitlines() if line.strip()]
ends = {event["data"]["toolCallId"]: event["data"] for event in events
        if event["type"] == "tool.execution_complete"}
zones = {
    "learner": F / "b206-confirm-b53d172f397d",
    "ledger": F / "b206-ledger-confirm-426eef6f49fa",
    "render": F / "b206-review-v1-render",
    "reverse": F / "b206-carried-reverse-word-review-v2",
}
text, images, seen, totals = [], [], {}, {}
directories = []
for event in events:
    if event["type"] != "tool.execution_start":
        continue
    data = event["data"]
    if data["toolName"].rsplit(".", 1)[-1] != "view":
        continue
    path = Path(data["arguments"]["path"]).resolve()
    zone = next(((name, root) for name, root in zones.items() if path.is_relative_to(root)), None)
    if zone is None:
        continue
    finish = ends[data["toolCallId"]]
    assert finish["success"], data["toolCallId"]
    label = zone[0] + "/" + path.relative_to(zone[1]).as_posix()
    if path.is_dir():
        directories.append({"source": label, "toolCallId": data["toolCallId"],
                            "scope": "Directory listing only; no file-read credit."})
        continue
    assert path.is_file(), label
    payload = path.read_bytes()
    result = finish.get("result", {})
    content = result.get("content", "")
    if path.suffix == ".png":
        blocks = [block for block in result.get("binaryResultsForLlm", [])
                  if block.get("type") == "image"]
        omission = any(marker in content.lower() for marker in
                       ("maximum image", "image limit", "image omitted", "omitted image"))
        delivered = [block for block in blocks if block.get("mimeType") == "image/png"
                     and block.get("byteLength", 0) > 0
                     and block.get("description") == "Image file at path " + data["arguments"]["path"]]
        images.append({
            "source": label, "toolCallId": data["toolCallId"], "sourceSha256": sha(payload),
            "sourceBytes": len(payload), "omissionNotice": omission,
            "imageBinaryRecords": [{key: block.get(key) for key in ("type", "mimeType", "byteLength")}
                                   for block in blocks],
            "explicitImageResultDescribesRequestedPath": len(delivered) == 1 and not omission,
            "encodedByteLengthUnchanged": len(delivered) == 1 and delivered[0]["byteLength"] == len(payload),
        })
        continue
    original = payload.decode("utf-8-sig").splitlines()
    first = (data["arguments"].get("view_range") or [1])[0]
    matched = 0
    for number, (actual, expected) in enumerate(zip(content.splitlines(), original[first - 1:]), first):
        if actual not in (expected, f"L{number}:{expected}"):
            break
        matched += 1
    seen.setdefault(label, set()).update(range(first, first + matched))
    totals[label] = len(original)
    text.append({
        "source": label, "toolCallId": data["toolCallId"], "sourceSha256": sha(payload),
        "requested": data["arguments"].get("view_range"), "first": first,
        "matchedLines": matched, "totalLines": len(original), "returnedTextSha256": sha(content.encode()),
    })

required = ["learner/learner.diff"] if receipt["facet"] == "correctness" else [
    "learner/snapshot.txt", "learner/learner.diff", "learner/articles-01.txt",
    "learner/revision-bindings.json",
]
missing = {}
for label in required:
    zone, relative = label.split("/", 1)
    count = len((zones[zone] / relative).read_text("utf-8-sig").splitlines())
    absent = sorted(set(range(1, count + 1)) - seen.get(label, set()))
    if absent:
        missing[label] = absent
image_hashes = {}
captures = json.loads((zones["learner"] / "fresh-render-captures.json").read_bytes())
for capture in captures["captures"]:
    image_hashes["render/" + capture["screenshot"]] = capture["screenshotSha256"]
    for table in capture["facts"]["tables"]:
        if "rightEdgeCapture" in table:
            image_hashes["render/" + table["rightEdgeCapture"]] = table["rightEdgeSha256"]
for row in images:
    assert row["sourceSha256"] == image_hashes[row["source"]]
delivered_images = {row["source"] for row in images if row["explicitImageResultDescribesRequestedPath"]}
record = {
    "snapshot": receipt["snapshot"], "facet": receipt["facet"], "sessionId": receipt["sessionId"],
    "receipt": receipt_path.relative_to(F).as_posix(), "receiptSha256": sha(receipt_raw),
    "priorEventPrefixBytes": offset, "priorEventPrefixSha256": prefix,
    "eventSegmentBytes": len(segment), "eventSegmentSha256": sha(segment),
    "directoryViews": directories,
    "textViews": text, "missingRequiredTextLines": missing,
    "completeTextFiles": sorted(name for name, count in totals.items() if len(seen[name]) == count),
    "partialTextFiles": {name: {"matchedLines": len(seen[name]), "totalLines": count}
                         for name, count in totals.items() if len(seen[name]) != count},
    "imageViews": images, "explicitImageBinaryResults": len(delivered_images),
    "unchangedEncodedByteLengths": sum(row["encodedByteLengthUnchanged"] for row in images),
    "missingFreshCaptures": sorted(set(image_hashes) - delivered_images)
                            if receipt["facet"] == "comprehensibility" else [],
    "limits": [
        "This additive segment is bound to the preserved prior event prefix; it does not credit earlier reads as new.",
        "Only successful direct view results are matched. Shell calculations and unmatched reads receive no line-range credit.",
        "Text delivery does not prove comprehension. Image MIME, positive byte length and requested-path description establish an explicit image result, not exact returned pixels or visual correctness.",
        "Matching encoded byte lengths do not establish pixel equality; differing lengths are not evidence that no image was delivered.",
        "The reviewer's actual stated visual scope, browser-only limits and optional dispositions remain separate.",
        "Private prompts, event transcripts and opaque image asset identifiers are not exported.",
    ],
}
target = receipt_path.parent / (receipt["facet"] + "-delivery-" + sha(segment)[:12] + ".json")
output = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
if target.exists():
    assert target.read_bytes() == output
else:
    target.write_bytes(output)
print(json.dumps({
    "facet": receipt["facet"], "missingText": {name: len(values) for name, values in missing.items()},
    "completeTextFiles": len(record["completeTextFiles"]), "images": len(delivered_images),
    "sameEncodedLength": record["unchangedEncodedByteLengths"],
    "missingImages": record["missingFreshCaptures"], "output": target.name, "sha256": sha(output),
}))
