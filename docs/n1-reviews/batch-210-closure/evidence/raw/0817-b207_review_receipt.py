"""Record only review deliverables, model labels and auditable read coverage."""
import argparse
import hashlib
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

F = Path(__file__).parent
sha = lambda data: hashlib.sha256(data).hexdigest()
parser = argparse.ArgumentParser()
parser.add_argument("session")
parser.add_argument("facet", choices=("correctness", "consistency", "comprehensibility"))
parser.add_argument("requested_model")
parser.add_argument("--stage", default="initial")
parser.add_argument("--prior")
parser.add_argument("--snapshot", default="832e38bf973109d7bbac23b803214bafc272ffe8")
parser.add_argument("--save", action="store_true")
args = parser.parse_args()
assert len(args.session) == 36 and set(args.session) <= set("0123456789abcdef-")
assert set(args.stage) <= set("abcdefghijklmnopqrstuvwxyz0123456789-")
log = (F.parent.parent / args.session / "events.jsonl").read_bytes()
selected = json.loads(log.splitlines()[0])["data"].get("selectedModel")
offset = 0
if args.prior:
    prior_path = F / args.prior
    assert prior_path.resolve().is_relative_to(F.resolve())
    prior = json.loads(prior_path.read_bytes())
    assert prior["sessionId"] == args.session
    offset = prior["cumulativeEventPrefixBytes"]
    assert sha(log[:offset]) == prior["cumulativeEventPrefixSha256"]
segment = log[offset:]
events = [json.loads(line) for line in segment.splitlines() if line.strip()]
messages = [e for e in events if e["type"] == "assistant.message"]
responses = Counter(e["data"].get("model") for e in messages)
usages = Counter(e["data"]["usage"].get("model") for e in events if e["type"] == "session.usage_record")
finished = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_complete"}
zones = {
    "common": F / "b207-packet-832e38bf9731",
    "mechanical": F / "b207-mechanical-832e38bf9731",
    "render-v3": F / "b207-author-v3-render",
    "render-final": F / "b207-author-final-render",
}
inventory = json.loads((zones["common"] / "inventory.json").read_bytes())
expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]
timings, overlap, views, reports, seen, line_counts = [], [], [], [], {}, {}
last_end = None
for event in (e for e in events if e["type"] == "tool.execution_start"):
    data = event["data"]
    key, tool, arguments = data["toolCallId"], data["toolName"], data["arguments"]
    assert key in finished, ("unfinished tool", key)
    finish = finished[key]
    start, end = datetime.fromisoformat(event["timestamp"]), datetime.fromisoformat(finish["timestamp"])
    assert end >= start
    if last_end and start < last_end:
        overlap.append(key)
    last_end = max(last_end, end) if last_end else end
    short = tool.rsplit(".", 1)[-1]
    success = finish["data"]["success"]
    timings.append({"tool": tool, "id": key, "start": event["timestamp"],
                    "end": finish["timestamp"], "success": success})
    report = None
    if short == "send_session_message" and arguments.get("session_id") == F.parent.name and success:
        report = arguments.get("message")
    elif short == "task_complete" and success:
        report = arguments.get("summary")
    if isinstance(report, str) and len(report) >= 500 and "verdict" in report.lower():
        reports.append({"toolCallId": key, "text": report})
    if short != "view" or not success:
        continue
    path = Path(arguments["path"])
    zone = next(((name, folder) for name, folder in zones.items() if path.is_relative_to(folder)), None)
    if zone is None or not path.is_file():
        continue
    label = zone[0] + "/" + path.relative_to(zone[1]).as_posix()
    raw = path.read_bytes()
    result = finish["data"].get("result", {}).get("content", "")
    assert isinstance(result, str), ("unrecognized result shape", key)
    if path.suffix.lower() == ".png":
        views.append({
            "source": label, "toolCallId": key, "sha256": sha(raw), "imageRequest": True,
            "omissionNoticeInResult": any(s in result.lower() for s in (
                "maximum image", "image limit", "image omitted", "omitted image")),
            "pixelExposureVerified": False,
        })
        continue
    original = raw.decode("utf-8-sig").splitlines()
    if zone[0] == "common" and path.name in inventory:
        assert sha(raw) == inventory[path.name]["sha256"]
    first = (arguments.get("view_range") or [1])[0]
    count = 0
    for i, (actual, wanted) in enumerate(zip(result.splitlines(), original[first - 1:]), first):
        if actual not in (wanted, f"L{i}:{wanted}"):
            break
        count += 1
    views.append({"source": label, "toolCallId": key, "requested": arguments.get("view_range"),
                  "first": first, "matched": count, "outputSha256": sha(result.encode("utf-8"))})
    seen.setdefault(label, set()).update(range(first, first + count))
    line_counts[label] = len(original)
if not reports:
    candidates = [e for e in messages if e["data"].get("phase") == "final_answer"
                  and not e["data"].get("toolRequests")]
    for event in candidates:
        text = event["data"].get("content", "")
        if isinstance(text, str) and len(text) >= 500 and "verdict" in text.lower():
            reports.append({"assistantMessageEventId": event["id"], "text": text})
labels = set(responses) | set(usages)
families = set()
for label in labels:
    family = next((name for prefix, name in (
        ("claude-", "Anthropic"), ("gpt-", "OpenAI"), ("gemini-", "Google"))
        if isinstance(label, str) and label.startswith(prefix)), "unverified")
    families.add(family)
missing = {name: sorted(set(range(1, inventory[name]["lines"] + 1)) - seen.get("common/" + name, set()))
           for name in expected}
info = {
    "snapshot": args.snapshot, "facet": args.facet, "stage": args.stage,
    "sessionId": args.session, "requestedModel": args.requested_model, "selectedModel": selected,
    "observedResponseModels": dict(responses), "observedUsageModels": dict(usages),
    "families": sorted(families),
    "singleVerifiedFamily": bool(responses and usages) and len(families) == 1 and "unverified" not in families,
    "toolSurfaceModels": dict(Counter(e["data"].get("model") for e in events if e["type"] == "session.tool_baseline")),
    "toolExecutionStartModels": dict(Counter(e["data"].get("model") for e in events if e["type"] == "tool.execution_start")),
    "priorEventPrefixBytes": offset, "eventBytes": len(segment), "eventSha256": sha(segment),
    "cumulativeEventPrefixBytes": len(log), "cumulativeEventPrefixSha256": sha(log),
    "maxCallsPerResponse": max((len(e["data"].get("toolRequests", [])) for e in messages), default=0),
    "overlappingCalls": overlap,
    "batchWrapperCalls": [t for t in timings if t["tool"].rsplit(".", 1)[-1] in ("parallel", "run_program", "task", "create_session")],
    "timings": timings, "views": views,
    "commonMissing": {n: lines for n, lines in missing.items() if lines},
    "completeTextFiles": sorted(n for n, count in line_counts.items() if len(seen[n]) == count),
    "partialTextFiles": {n: {"deliveredLines": len(seen[n]), "totalLines": count}
                         for n, count in line_counts.items() if len(seen[n]) < count},
    "reports": [{**{k: v for k, v in r.items() if k != "text"},
                 "sha256": sha(r["text"].encode()), "bytes": len(r["text"].encode())} for r in reports],
    "limits": [
        "Matched direct-view delivery is not comprehension. Shell, external and other reads are not credited by this view-only counter.",
        "Image requests and matching file hashes are not proof of pixel exposure; reviewer observations need separately qualified coverage.",
        "Launch, tool, response and runtime-usage labels are distinct. No undisclosed provider dispatch identity is inferred.",
        "Only deliverables and operational evidence are retained, not private transcripts, reasoning, account or cost data.",
    ],
}
if args.save:
    assert reports, "No substantive review report found."
    out = F / "b207-review-runs" / args.facet / args.stage
    assert not out.exists()
    out.mkdir(parents=True)
    for i, row in enumerate(reports, 1):
        (out / f"report-{i}.md").write_bytes(row["text"].encode())
    (out / "receipt.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "facet": args.facet, "stage": args.stage, "responseModels": dict(responses),
    "usageModels": dict(usages), "families": sorted(families),
    "maxCallsPerResponse": info["maxCallsPerResponse"], "overlaps": len(overlap),
    "commonMissing": {n: len(lines) for n, lines in missing.items() if lines},
    "reports": len(reports),
}, ensure_ascii=False))
