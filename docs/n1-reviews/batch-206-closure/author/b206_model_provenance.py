"""Bind response and usage labels to explicitly completed review segments."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
parser = argparse.ArgumentParser()
parser.add_argument("facet", choices=("correctness", "consistency", "comprehensibility"))
parser.add_argument("receipts", nargs="+")
parser.add_argument("--output", required=True)
args = parser.parse_args()
target = F / args.output
assert target.parent == F and not target.exists()
rows, previous_end = [], None
for name in args.receipts:
    path = (F / name).resolve()
    assert path.is_relative_to(F.resolve())
    receipt_raw = path.read_bytes()
    receipt = json.loads(receipt_raw)
    assert receipt["facet"] == args.facet
    assert receipt["snapshot"] == "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"
    log_path = F.parent.parent / receipt["sessionId"] / "events.jsonl"
    offset = receipt.get("priorEventPrefixBytes", 0)
    raw = log_path.read_bytes()[offset:offset + receipt["eventBytes"]]
    assert sha(raw) == receipt["eventSha256"]
    events = [json.loads(line) for line in raw.splitlines() if line.strip()]
    responses = Counter(e["data"].get("model") for e in events if e["type"] == "assistant.message")
    usages = Counter(e["data"]["usage"].get("model") for e in events if e["type"] == "session.usage_record")
    assert dict(responses) == receipt["observedResponseModels"]
    assert responses and usages and None not in responses and None not in usages
    start = min(row["start"] for row in receipt["timings"])
    end = max(row["end"] for row in receipt["timings"])
    assert previous_end is None or start >= previous_end
    previous_end = end
    rows.append({
        "stage": receipt.get("stage", "initial"), "sessionId": receipt["sessionId"],
        "receipt": path.relative_to(F.resolve()).as_posix(), "receiptSha256": sha(receipt_raw),
        "requestedModel": receipt["requestedModel"], "selectedModel": receipt["selectedModel"],
        "responseModels": dict(responses), "usageModels": dict(usages),
        "toolSurfaceModels": receipt["toolSurfaceModels"],
        "toolExecutionStartModels": receipt["toolExecutionStartModels"],
        "maxCallsPerResponse": receipt["maxCallsPerResponse"],
        "overlappingCalls": receipt["overlappingCalls"], "batchWrapperCalls": receipt["batchWrapperCalls"],
        "firstToolStart": start, "lastToolEnd": end,
    })
labels = set()
for row in rows:
    labels.update(row["responseModels"])
    labels.update(row["usageModels"])
families = set()
for label in labels:
    family = next((name for prefix, name in (
        ("claude-", "Anthropic"), ("gpt-", "OpenAI"), ("gemini-", "Google"),
    ) if label.startswith(prefix)), "unverified")
    families.add(family)
record = {
    "snapshot": "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e", "facet": args.facet,
    "segments": rows, "responseAndUsageLabels": sorted(labels), "families": sorted(families),
    "singleVerifiedLabelAndFamily": len(labels) == len(families) == 1 and "unverified" not in families,
    "limits": "Selected/launch, tool, response and runtime usage labels are recorded separately. Matching response and usage labels establish the recorded family, not an undisclosed provider dispatch identity. Token/cost/account data and private transcripts are not retained.",
}
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"facet": args.facet, "segments": len(rows), "models": sorted(labels),
                  "families": sorted(families), "sha256": sha(target.read_bytes())}))
