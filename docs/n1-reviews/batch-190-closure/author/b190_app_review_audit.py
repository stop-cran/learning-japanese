"""Audit exact delivered ranges and preserve new App-child review messages."""
import collections
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

FILES = Path(__file__).parent
STATE = FILES.parent.parent
REPO = Path(r"C:\Users\romanko\repos\copilot-worktrees\learning-japanese\romanko-microsoft-miniature-barnacle")
PACKET = FILES / "b190-postreview-packet-c825cd88c7d7"
OLD_PACKET = FILES / "b190-final-packet-e8b355ee6173"
OUT = FILES / "b190-app-review-runs"
SNAPSHOT = "c825cd88c7d78d6e56ef4ccf05e4580426278c5a"
PACKET_NAMES = [
    "snapshot.json", "article-hakushoku.md", "actual-diff.txt", "quiz-contract.txt",
    "prompt-source-evidence.json", "selector-proof-summary.json", "checks.txt",
    "inventory.json",
]
OLD_NAMES = (
    [f"confirm-articles-{n}.txt" for n in range(1, 7)]
    + ["confirm-article-hash-bindings.txt", "confirm-comparison-1.txt",
       "confirm-contract.txt", "confirm-diff-1.txt", "confirm-external-1.txt",
       "confirm-external-2.txt"]
    + [f"confirm-families-{n}.txt" for n in range(1, 10)]
    + ["confirm-frozen.txt", "confirm-source-evidence.json"]
)
CASES = {
    "claude": (
        "d61538a1-24c6-4d5d-9e70-8d8d92c0f81f", "claude-sonnet-5.5",
        {"toolu_0163jRgntqyivoFo9FDWETtk": "claude-access-probe.md",
         "toolu_012W4xeRo9TTwzjQ8NBEbZ5L": "claude-confirmation-1.md",
         "toolu_015V775Dn8keBbwLJWJC8hDw": "claude-confirmation-2.md"},
    ),
    "gpt": (
        "f2f85177-d0b1-4923-b040-191a7a19dc42", "gpt-6.2-sol",
        {"call_a723c27de3564fef9eb0ace14b7a0ff7": "gpt-confirmation-1.md"},
    ),
    "grok": (
        "d9dc5c8a-9496-4a93-9109-e8c8eb9e3daf", "grok-4.7",
        {"call-1a2b8be6-34be-45a7-943a-f03967137ae6-8": "grok-confirmation-1.md"},
    ),
}


def sha(payload):
    return hashlib.sha256(payload).hexdigest()


def matched_prefix(returned, original, start):
    matched = 0
    for actual, expected in zip(returned.splitlines(), original[start - 1:]):
        if actual != expected:
            break
        matched += 1
    return matched


assert matched_prefix("a\r\nb\n", ["a", "b"], 1) == 2
assert matched_prefix("a\n[Output truncated]", ["a", "b"], 1) == 1
assert matched_prefix("b\nc", ["a", "b", "c"], 2) == 2


def audit(name, session, model, report_calls):
    required = {PACKET / item: None for item in PACKET_NAMES}
    required[REPO / "docs/n1-sources/batch-190-jmdict.xml"] = [(4797, 4826)]
    required[REPO / "docs/n1-sources/batch-190-external-evidence.json"] = [
        (199, 208), (296, 303),
    ]
    required[REPO / "words/紺.md"] = None
    if name == "grok":
        required.update({OLD_PACKET / item: None for item in OLD_NAMES})
        required[FILES / "b190-review-runs/grok-initial.md"] = None
    raw = (STATE / session / "events.jsonl").read_bytes()
    events = [json.loads(line) for line in raw.splitlines() if line.strip()]
    messages = [e for e in events if e["type"] == "assistant.message"]
    models = collections.Counter(e["data"].get("model") for e in messages)
    assert set(models) == {model}, (name, models)
    starts = {e["data"]["toolCallId"]: e for e in events
              if e["type"] == "tool.execution_start"}
    completed = {e["data"]["toolCallId"]: e for e in events
                 if e["type"] == "tool.execution_complete"}
    assert all(e["data"]["toolName"] in {"view", "send_session_message", "task_complete"}
               for e in starts.values())
    max_calls = max(len(e["data"].get("toolRequests", [])) for e in messages)
    assert max_calls == 1, (name, max_calls)
    views, reports, coverage, sources = [], [], {}, {}
    last_finished = None
    for call, start in starts.items():
        finish = completed[call]
        began = datetime.fromisoformat(start["timestamp"])
        ended = datetime.fromisoformat(finish["timestamp"])
        assert last_finished is None or began >= last_finished, (name, call)
        assert ended >= began
        last_finished = ended
        if start["data"]["toolName"] != "view":
            continue
        assert finish["data"]["success"], (name, call, finish["data"].get("error"))
        args = start["data"]["arguments"]
        path = Path(args["path"])
        assert path in required, (name, path)
        payload = path.read_bytes()
        source_lines = payload.decode("utf-8").splitlines()
        returned = finish["data"]["result"]["content"]
        first = (args.get("view_range") or [1])[0]
        count = matched_prefix(returned, source_lines, first)
        assert count > 0, (name, path, first)
        coverage.setdefault(path, set()).update(range(first, first + count))
        if path.is_relative_to(PACKET):
            label = "postreview-packet/" + path.relative_to(PACKET).as_posix()
        elif path.is_relative_to(OLD_PACKET):
            label = "confirmation-packet/" + path.relative_to(OLD_PACKET).as_posix()
        elif path.is_relative_to(REPO):
            label = "repository/" + path.relative_to(REPO).as_posix()
        else:
            label = "reports/" + path.name
        sources[path] = {
            "source": label, "bytes": len(payload), "sha256": sha(payload),
            "lineCount": len(source_lines),
        }
        views.append({
            "source": label, "toolCallId": call,
            "requestedRange": args.get("view_range"),
            "verifiedFirstLine": first, "verifiedLineCount": count,
            "returnedTextSha256": sha(returned.encode("utf-8")),
            "startedAt": start["timestamp"], "completedAt": finish["timestamp"],
            "success": True,
        })
    coverage_rows = []
    for path, ranges in required.items():
        source = sources[path]
        wanted = set(range(1, source["lineCount"] + 1)) if ranges is None else {
            line for low, high in ranges for line in range(low, high + 1)
        }
        missing = sorted(wanted - coverage.get(path, set()))
        assert not missing, (name, source["source"], missing[:30], len(missing))
        coverage_rows.append({
            **source, "requiredRanges": ranges or [[1, source["lineCount"]]],
            "completeRequiredTextVerified": True,
        })
    for call, filename in report_calls.items():
        assert completed[call]["data"]["success"]
        text = starts[call]["data"]["arguments"]["message"]
        payload = (text.rstrip() + "\n").encode("utf-8")
        reports.append({"file": filename, "sourceToolCallId": call,
                        "sha256": sha(payload), "payload": payload})
    receipt = {
        "reviewer": "fresh Desktop App replacement, not original CLI session",
        "sessionId": session, "snapshot": SNAPSHOT,
        "selectedModel": events[0]["data"]["selectedModel"],
        "responseModelCounts": dict(models), "separateDispatchModel": None,
        "maxToolCallsPerResponse": max_calls, "toolsNonOverlapping": True,
        "firstToolCall": next(iter(starts.values()))["timestamp"],
        "lastToolCompletion": last_finished.isoformat(),
        "coverage": coverage_rows, "views": views,
        "reports": [{k: v for k, v in r.items() if k != "payload"} for r in reports],
        "sourceEventLogSha256": sha(raw),
        "limits": [
            "Coverage compares delivered text line by line, normalizing line endings; byte hashes separately bind source files.",
            "Successful reads and serial tools do not prove comprehension, native/device behavior or whole-batch acceptance.",
            "App response models are verified from execution metadata; no separate dispatch-model record is claimed.",
            "Approval UI was not exercised by the successful access probe; no permission override was supplied by the coordinator.",
        ],
    }
    return receipt, reports


results = {name: audit(name, *case) for name, case in CASES.items()}
last = None
for name, (receipt, _) in results.items():
    first = datetime.fromisoformat(receipt["firstToolCall"])
    assert last is None or first >= last, name
    last = datetime.fromisoformat(receipt["lastToolCompletion"])

if "--save" in sys.argv:
    OUT.mkdir(exist_ok=True)
    for name, (receipt, reports) in results.items():
        for report in reports:
            path = OUT / report["file"]
            if path.exists():
                assert path.read_bytes() == report["payload"], path
            else:
                path.write_bytes(report["payload"])
        path = OUT / f"{name}-app-audited-receipt.json"
        assert not path.exists(), path
        path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8", newline="\n")
print(json.dumps({
    name: {
        "models": receipt["responseModelCounts"], "views": len(receipt["views"]),
        "verifiedSources": len(receipt["coverage"]),
        "maxToolCallsPerResponse": receipt["maxToolCallsPerResponse"],
        "reports": receipt["reports"],
    }
    for name, (receipt, _) in results.items()
}, ensure_ascii=True, indent=2))
