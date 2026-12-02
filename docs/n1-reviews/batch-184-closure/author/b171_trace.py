"""Audit completed review identities, serial calls and actually returned packet text."""
import hashlib
import json
import sys
from pathlib import Path

FILES = Path(__file__).parent
STATE = json.loads((FILES / "b171-panel-state.json").read_bytes())
PACKET = Path(STATE["packet"])
RUNS = FILES / "b171-review-runs"


def audit(name, stage):
    log = RUNS / f"{name}-{stage}.jsonl"
    events = [json.loads(line) for line in log.read_bytes().splitlines() if line.strip()]
    assert events[-1]["type"] == "result" and events[-1].get("exitCode") == 0
    receipt = json.loads((RUNS / f"{name}-{stage}-receipt.json").read_bytes())
    messages = [event for event in events if event["type"] == "assistant.message"]
    calls = [event for event in events if event["type"] == "model.call_start"]
    dispatch = sorted({event["data"]["model"] for event in calls})
    responses = sorted({event["data"]["model"] for event in messages})
    assert dispatch == responses == [receipt["requestedModel"]]
    assert hashlib.sha256(log.read_bytes()).hexdigest() == receipt["logSha256"]
    report = (RUNS / f"{name}-{stage}.md").read_bytes()
    assert report == (messages[-1]["data"]["content"].rstrip() + "\n").encode("utf-8")
    active, max_active, starts, reads = set(), 0, {}, []
    for event in events:
        data = event.get("data", {})
        if event["type"] == "tool.execution_start":
            key = data["toolCallId"]
            active.add(key)
            max_active = max(max_active, len(active))
            starts[key] = event
        elif event["type"] == "tool.execution_complete":
            key = data["toolCallId"]
            start = starts[key]
            active.remove(key)
            request = start["data"]
            args = request.get("arguments", {})
            text = data.get("result", {}).get("content", "")
            item = {"tool": request["toolName"], "start": start["timestamp"],
                    "finish": event["timestamp"], "success": data["success"],
                    "returnedBytes": len(text.encode("utf-8")),
                    "returnedSha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}
            if request["toolName"] == "view" and "path" in args:
                path = Path(args["path"])
                if not path.is_absolute():
                    path = PACKET / path
                path = path.resolve()
                item["requestedRange"] = args.get("view_range")
                if path != PACKET and not path.is_relative_to(PACKET):
                    assert not data["success"] and not text, "Successful out-of-packet read: inspect"
                    item["failedOutsidePacketAttempt"] = path.name
                elif path.is_file():
                    item["path"] = path.relative_to(PACKET).as_posix()
                    expected = path.read_text("utf-8").replace("\r\n", "\n").strip()
                    item["completeReturnedTextMatches"] = expected == text.replace("\r\n", "\n").strip()
                else:
                    item["path"] = path.relative_to(PACKET).as_posix()
                    item["directoryListing"] = True
            elif request["toolName"] == "web_fetch":
                item["url"] = args.get("url")
                item["requestedStart"] = args.get("start_index", 0)
                item["requestedLength"] = args.get("max_length")
            reads.append(item)
    assert not active, "Unfinished tools"
    full = sorted({row["path"] for row in reads if row.get("completeReturnedTextMatches")})
    shared = sorted([path.name for path in PACKET.glob("kanji-*.md")] +
                    [path.name for path in PACKET.glob("words-*.md")])
    out = {**receipt, "dispatchModels": dispatch, "reportSha256": hashlib.sha256(report).hexdigest(),
           "firstCall": calls[0]["timestamp"],
           "lastEvent": max(event["timestamp"] for event in events if "timestamp" in event),
           "maxConcurrentToolCalls": max_active,
           "maxToolRequestsPerResponse": max(len(event["data"].get("toolRequests", [])) for event in messages),
           "unsuccessfulToolCalls": sum(not row["success"] for row in reads),
           "completeSharedArticlesVerified": sorted(set(full) & set(shared)),
           "sharedArticlesWithoutExactFullReturn": sorted(set(shared) - set(full)),
           "reads": reads,
           "limits": "Exact returned text and process ordering are observable; they do not prove comprehension or native/device acceptance. Raw logs remain in the session; published trace omits copyrighted page bodies and private runtime instructions."}
    if stage != "initial":
        required = {path.name for prefix in ("confirm-articles-", "confirm-diff-")
                    for path in PACKET.glob(prefix + "*.txt")}
        required.add("confirm-source-evidence.json")
        if name == "gpt":
            required.update(path.name for path in PACKET.glob("confirm-*"))
        out["confirmationFilesVerified"] = sorted(set(full) & required)
        out["confirmationFilesWithoutExactFullReturn"] = sorted(required - set(full))
    (RUNS / f"{name}-{stage}-trace.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(json.dumps({key: out[key] for key in ("requestedModel", "dispatchModels", "responses",
                                               "maxConcurrentToolCalls", "maxToolRequestsPerResponse",
                                               "unsuccessfulToolCalls", "sharedArticlesWithoutExactFullReturn")}))
    assert max_active <= 1, "Parallel reviewer tool calls: disclose and resolve"
    if stage == "initial":
        assert not out["sharedArticlesWithoutExactFullReturn"], "Shared sample full-return coverage gap"
    else:
        print(json.dumps({"confirmationFilesVerified": out["confirmationFilesVerified"],
                          "confirmationFilesWithoutExactFullReturn": out["confirmationFilesWithoutExactFullReturn"]}))
        assert not out["confirmationFilesWithoutExactFullReturn"], "Bounded confirmation evidence coverage gap"


if __name__ == "__main__":
    audit(sys.argv[1], sys.argv[2])
