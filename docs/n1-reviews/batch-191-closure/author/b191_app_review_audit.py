"""Preserve App review reports and audit the actual delivered common sample."""
from pathlib import Path
from datetime import datetime
import argparse
import collections
import hashlib
import json
import re
import subprocess

FILES = Path(__file__).parent
REPO = Path.cwd()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def matched_prefix(returned, original, start):
    matched = 0
    for number, (actual, expected) in enumerate(
        zip(returned.splitlines(), original[start - 1:]), start
    ):
        if actual != expected and actual != f"L{number}:{expected}":
            break
        matched += 1
    return matched


assert matched_prefix("a\r\nb\n", ["a", "b"], 1) == 2
assert matched_prefix("a\n[Output truncated]", ["a", "b"], 1) == 1
assert matched_prefix("L2:b\nL3:c", ["a", "b", "c"], 2) == 2
assert matched_prefix("L3:b\nL4:c", ["a", "b", "c"], 2) == 0

parser = argparse.ArgumentParser()
parser.add_argument("reviewer", choices=["claude", "gpt", "grok", "gpt-semantic"])
parser.add_argument("--stage", choices=["initial", "addendum", "confirmation"], default="initial")
parser.add_argument("--save", action="store_true")
parser.add_argument("--allow-partial", action="store_true",
                    help="Preserve an explicitly incomplete report; never counts as completed delivery.")
args = parser.parse_args()
state = json.loads((FILES / "b191-app-review-state.json").read_bytes())
panel = json.loads((FILES / "b191-panel-state.json").read_bytes())
case = state["reviewers"][args.reviewer]
config = {**case, **case.get(args.stage, {})}
snapshot = config.get("snapshot", state["snapshot"])
assert state["snapshot"] == panel["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
packet = FILES / config.get("packet", state["packet"])
inventory = json.loads((packet / "inventory.json").read_bytes())
required = {name.replace("/", "-") for name in panel["commonNewArticles"]}
required.update(name for name in inventory if name.startswith(("reused-", "changed-")))
required.add("snapshot.txt")
required = set(config.get("requiredPayloads", required))
required.update(config.get("additionalRequiredPayloads", []))
extra_packets = {label: FILES / name for label, name in config.get("extraPackets", {}).items()}
raw = (FILES.parent.parent / case["sessionId"] / "events.jsonl").read_bytes()
all_events = [json.loads(line) for line in raw.splitlines() if line.strip()]
offset = 0
previous_receipt = config.get("extendsReceipt")
if previous_receipt:
    prior = json.loads((FILES / "b191-review-runs" / previous_receipt).read_bytes())
    assert prior["sessionId"] == case["sessionId"]
    offset = prior["sourceEventLogBytes"]
    assert sha(raw[:offset]) == prior["sourceEventLogSha256"], "Prior audited event prefix changed"
events = [json.loads(line) for line in raw[offset:].splitlines() if line.strip()]
messages = [e for e in events if e["type"] == "assistant.message"]
models = collections.Counter(e["data"].get("model") for e in messages)
starts = [e for e in events if e["type"] == "tool.execution_start"]
finishes = {e["data"]["toolCallId"]: e for e in events
            if e["type"] == "tool.execution_complete"}
pending = [e["data"]["toolCallId"] for e in starts if e["data"]["toolCallId"] not in finishes]
assert not pending, ("Tools still in flight; wait for the App's idle notification", pending)
max_calls = max((len(e["data"].get("toolRequests", [])) for e in messages), default=0)
sources, delivered, views, reports, image_views = {}, {}, [], [], []
directory_views = []
read_failures = []
last_finished = None
overlaps = []
for start in starts:
    call = start["data"]["toolCallId"]
    finish = finishes[call]
    began = datetime.fromisoformat(start["timestamp"])
    ended = datetime.fromisoformat(finish["timestamp"])
    assert ended >= began
    if last_finished is not None and began < last_finished:
        overlaps.append(call)
    last_finished = max(ended, last_finished) if last_finished is not None else ended
    name = start["data"]["toolName"]
    arguments = start["data"]["arguments"]
    if name == "send_session_message" and arguments.get("session_id") == FILES.parent.name:
        body = arguments["message"]
        if len(body) >= 500:
            reports.append({
                "sourceToolCallId": call, "delivered": finish["data"]["success"],
                "payload": (body.rstrip() + "\n").encode("utf-8"),
            })
    if name != "view":
        continue
    path = Path(arguments["path"])
    if path.is_relative_to(packet):
        label = "packet/" + path.relative_to(packet).as_posix()
    elif path.is_relative_to(REPO):
        label = "repository/" + path.relative_to(REPO).as_posix()
    elif path.is_relative_to(FILES / "b191-render-final"):
        label = "render/" + path.relative_to(FILES / "b191-render-final").as_posix()
    else:
        matching = [(name, folder) for name, folder in extra_packets.items()
                    if path.is_relative_to(folder)]
        if not matching:
            continue
        assert len(matching) == 1, (path, matching)
        name, folder = matching[0]
        label = name + "/" + path.relative_to(folder).as_posix()
    if not finish["data"]["success"]:
        error = finish["data"].get("error", {})
        read_failures.append({"source": label, "toolCallId": call, "error": error})
        assert error.get("message") == "Path does not exist", ("Inspect failed read before accepting coverage", label, call, error)
        continue
    if path.is_dir():
        returned = finish["data"]["result"]["content"]
        directory_views.append({
            "source": label, "toolCallId": call,
            "returnedTextSha256": sha(returned.encode("utf-8")),
        })
        continue
    data = path.read_bytes()
    if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
        image_views.append({"source": label, "toolCallId": call,
                            "sha256": sha(data), "success": True})
        continue
    original = data.decode("utf-8").splitlines()
    returned = finish["data"]["result"]["content"]
    first = (arguments.get("view_range") or [1])[0]
    count = matched_prefix(returned, original, first)
    assert count > 0, ("Unrecognized view output; inspect rather than infer coverage", label, call)
    delivered.setdefault(label, set()).update(range(first, first + count))
    sources[label] = {"bytes": len(data), "sha256": sha(data), "lineCount": len(original)}
    views.append({
        "source": label, "toolCallId": call, "requestedRange": arguments.get("view_range"),
        "verifiedFirstLine": first, "verifiedLineCount": count,
        "returnedTextSha256": sha(returned.encode("utf-8")),
        "startedAt": start["timestamp"], "completedAt": finish["timestamp"],
    })
coverage = []
for label, source in sources.items():
    wanted = set(range(1, source["lineCount"] + 1))
    missing = sorted(wanted - delivered[label])
    coverage.append({"source": label, **source, "verifiedLines": len(delivered[label]),
                     "completeFileVerified": not missing, "missingLines": missing})
missing_common = {}
for name in sorted(required):
    label = "packet/" + name
    lines = inventory[name]["lines"]
    missing = sorted(set(range(1, lines + 1)) - delivered.get(label, set()))
    if missing:
        missing_common[name] = missing
for label, names in config.get("extraRequiredPayloads", {}).items():
    extra_inventory = json.loads((extra_packets[label] / "inventory.json").read_bytes())
    extra_inventory = extra_inventory.get("payloads", extra_inventory)
    for name in names:
        key = label + "/" + name
        missing = sorted(set(range(1, extra_inventory[name]["lines"] + 1)) - delivered.get(key, set()))
        if missing:
            missing_common[key] = missing
out = FILES / "b191-review-runs"
previous = {}
for path in out.glob(f"{args.reviewer}-*-receipt.json"):
    prior = json.loads(path.read_bytes())
    if prior["sessionId"] == case["sessionId"]:
        for report in prior["reports"]:
            previous[report["sourceToolCallId"]] = report
new_report_count = 0
for report in reports:
    report["sha256"] = sha(report["payload"])
    prior = previous.get(report["sourceToolCallId"])
    if prior:
        assert prior["sha256"] == report["sha256"]
        report["file"] = prior["file"]
    else:
        new_report_count += 1
        report["file"] = f"{args.reviewer}-{args.stage}-{new_report_count}.md"
receipt = {
    "snapshot": snapshot, "initialSharedSnapshot": state["snapshot"],
    "base": panel["base"], "sessionId": case["sessionId"],
    "facet": config["facet"], "requestedModel": case["requestedModel"],
    "deliveryScope": config.get("deliveryScope", "Initial shared sample and explicitly named required payloads."),
    "selectedModel": all_events[0]["data"].get("selectedModel"),
    "responseModelCounts": dict(models), "separateDispatchModel": None,
    "maxToolCallsPerResponse": max_calls, "overlappingToolCalls": overlaps,
    "firstToolCall": starts[0]["timestamp"], "lastToolCompletion": last_finished.isoformat(),
    "commonNewArticles": panel["commonNewArticles"],
    "commonReusedArticles": panel["commonReusedArticles"],
    "missingCommonPayloadLines": missing_common, "coverage": coverage,
    "views": views, "imageViews": image_views, "directoryViews": directory_views,
    "readFailures": read_failures,
    "reports": [{k: v for k, v in report.items() if k != "payload"} for report in reports],
    "sourceEventLogSha256": sha(raw), "sourceEventLogBytes": len(raw),
    "auditedEventSuffixOffset": offset, "extendsReceipt": previous_receipt,
    "requiredPacketPayloads": sorted(required),
    "extraRequiredPayloads": config.get("extraRequiredPayloads", {}),
    "requiredPayloadDeliveryComplete": not missing_common,
    "partialArchiveExplicitlyAllowed": args.allow_partial,
    "limits": [
        "Actual returned text establishes delivery, not comprehension or linguistic approval.",
        "Response model metadata is inspected; no separate App dispatch-model claim.",
        "All complete and incomplete additional reads are listed, not presumed complete from requested ranges.",
        "Image calls are bound to their source bytes, not a claim of native or phone rendering.",
    ],
}
print(json.dumps({
    "snapshot": receipt["snapshot"], "reviewer": args.reviewer,
    "responseModels": dict(models), "views": len(views), "imageViews": len(image_views),
    "missingCommonPayloadLines": missing_common,
    "maxToolCallsPerResponse": max_calls, "overlappingTools": overlaps,
    "reportCandidates": receipt["reports"],
}, ensure_ascii=True, indent=2))
if args.save:
    assert set(models) == {case["requestedModel"]}, models
    assert max_calls == 1 and not overlaps
    assert args.allow_partial or not missing_common, "Required payload delivery remains incomplete"
    assert reports and all(r["delivered"] for r in reports)
    out.mkdir(exist_ok=True)
    target = out / f"{args.reviewer}-{args.stage}-receipt.json"
    assert not target.exists(), target
    for report in reports:
        path = out / report["file"]
        if path.exists():
            assert path.read_bytes() == report["payload"], path
        else:
            path.write_bytes(report["payload"])
    target.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                      "utf-8", newline="\n")
