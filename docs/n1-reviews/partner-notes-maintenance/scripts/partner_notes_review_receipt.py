"""Extract public review evidence, excluding prompts and private assistant fields."""
import base64
import collections
import hashlib
import json
import re
from pathlib import Path


FILES = Path(__file__).parent
OUT = FILES / "partner-notes-maintenance-e7c9cc7f"
PACKET = OUT / "review-packet"
REVIEWER = "0e774da8-81b8-4e63-917f-ef38689c81f8"
WRITER = "6dd1a118-a06c-4937-9d2f-e1a66c7271cb"
EVENTS = FILES.parent.parent / REVIEWER / "events.jsonl"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write(name, value):
    data = (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
    with (OUT / name).open("xb") as stream:
        stream.write(data)


def main():
    raw = EVENTS.read_bytes()
    events = [json.loads(line) for line in raw.splitlines() if line.strip()]
    responses = [e for e in events if e["type"] == "assistant.message"]
    usages = [e for e in events if e["type"] == "session.usage_record"]
    starts = [e for e in events if e["type"] == "tool.execution_start"]
    ends = {
        e["data"]["toolCallId"]: e
        for e in events if e["type"] == "tool.execution_complete"
    }
    assert len(starts) == len(ends) == 46
    assert all(e["data"]["success"] for e in ends.values())
    assert all(len(e["data"].get("toolRequests", [])) == 1 for e in responses)
    model_counts = dict(collections.Counter(e["data"]["model"] for e in responses))
    usage_counts = dict(collections.Counter(e["data"]["usage"]["model"] for e in usages))
    assert model_counts == usage_counts == {"claude-opus-5.5": 46}
    points = []
    records = []
    delivered_docs = []
    image_assets = {
        e["data"]["assetId"]: e["data"]
        for e in events if e["type"] == "session.binary_asset"
    }
    expected_images = {
        str((OUT / row["artifact"]).resolve()): row
        for row in json.loads((OUT / "image-bindings.json").read_bytes())["images"]
    }
    delivered_images = []
    command_results = []
    report = None
    report_event = None
    for event in starts:
        data = event["data"]
        end = ends[data["toolCallId"]]
        assert event["timestamp"] <= end["timestamp"]
        points.extend([(event["timestamp"], 1), (end["timestamp"], -1)])
        args = data["arguments"]
        content = end["data"]["result"]["content"]
        row = {
            "toolCallId": data["toolCallId"], "tool": data["toolName"],
            "start": event["timestamp"], "end": end["timestamp"],
            "model": data["model"], "envelopeSuccess": end["data"]["success"],
            "resultSha256": sha(content.encode()), "resultBytes": len(content.encode()),
        }
        if data["toolName"] == "view":
            path = Path(args["path"])
            try:
                relative = path.relative_to(PACKET).as_posix()
            except ValueError:
                relative = path.name
            row["source"] = relative
            if str(path.resolve()) in expected_images:
                expected = expected_images[str(path.resolve())]
                images = end["data"]["result"]["binaryResultsForLlm"]
                assert len(images) == 1
                asset = image_assets[images[0]["assetId"]]
                binary = base64.b64decode(asset["data"], validate=True)
                assert sha(binary) == expected["sha256"]
                assert binary == path.read_bytes()
                assert len(binary) == asset["byteLength"] == expected["bytes"]
                row["imageSha256"] = sha(binary)
                row["deliveredImageBytes"] = len(binary)
                delivered_images.append(expected["artifact"])
            else:
                lines = path.read_bytes().decode("utf-8").splitlines()
                start, stop = args.get("view_range", [1, -1])
                expected = lines[start - 1:None if stop == -1 else stop]
                assert content.splitlines() == expected, str(path)
                row["returnedLines"] = len(expected)
                row["requestedRange"] = args.get("view_range", "entire file")
                row["allRequestedSourceLinesDelivered"] = True
                if relative.startswith(("kanji/", "words/")):
                    assert start == 1 and stop == -1
                    delivered_docs.append(relative)
        if data["toolName"] == "powershell":
            exit_match = re.search(r"completed with exit code (-?\d+)>", content)
            assert exit_match, data["toolCallId"]
            row["processExitCode"] = int(exit_match.group(1))
            command_results.append({
                "toolCallId": data["toolCallId"], "processExitCode": row["processExitCode"],
                "originalResultSha256": row["resultSha256"],
                "output": content,
            })
        if data["toolName"] == "send_session_message" and args["session_id"] == WRITER:
            assert report is None and args["message"].startswith("REVIEW REPORT")
            report = args["message"].encode("utf-8")
            report_event = event["id"]
        records.append(row)
    active = maximum = 0
    for timestamp, change in sorted(points):
        active += change
        maximum = max(maximum, active)
        assert active >= 0
    assert active == 0 and maximum == 1
    assert len(delivered_docs) == len(set(delivered_docs)) == 15
    assert len(delivered_images) == len(set(delivered_images)) == 10
    failed = [r for r in command_results if r["processExitCode"] != 0]
    assert len(failed) == 1 and "UnicodeEncodeError" in failed[0]["output"]
    recovered = next(r for r in command_results if r["toolCallId"] == "toolu_01HhWJupp1LkPPc1Ti9AZAHc")
    assert recovered["processExitCode"] == 0
    assert "source-bindings mismatches: 0 of 43" in recovered["output"]
    assert "packet docs equal candidate: 15 of 15" in recovered["output"]
    assert report and b"None actionable." in report
    with (OUT / "review-report.txt").open("xb") as stream:
        stream.write(report)
    write("review-command-results.json", command_results)
    receipt = {
        "snapshot": "03538fefe270c6328936dd84bc5e7b77213a0a9f",
        "reviewerSession": REVIEWER, "launch": "App inherited Auto; no concrete-model override",
        "responseModels": model_counts, "usageModels": usage_counts,
        "dispatchModels": [
            {"eventId": e["id"], "model": e["data"]["chosenModel"]}
            for e in events if e["type"] == "session.auto_mode_resolved"
        ],
        "reportEventId": report_event, "reportSha256": sha(report), "reportBytes": len(report),
        "eventFileSha256AtExtraction": sha(raw), "eventCount": len(events),
        "toolCalls": len(starts), "maximumConcurrentToolCalls": maximum,
        "maximumToolRequestsPerResponse": 1, "overlapCount": 0,
        "fullMarkdownDocumentsDelivered": sorted(delivered_docs),
        "exactImagesDelivered": sorted(delivered_images),
        "sourceBindingsCoverage": "First 120 JSON lines viewed; all 43 path/title/membership/hash-prefix projections returned separately. All 43 full blob hashes were independently compared by the reviewer's script. This is not a claim that every metadata field was printed.",
        "recoveredFailure": {
            "toolCallId": failed[0]["toolCallId"], "processExitCode": 1,
            "reason": "The first Python script hit cp1252 stdout while printing Japanese. Its envelope succeeded, but the process did not.",
            "recoveryToolCallId": recovered["toolCallId"],
            "recovery": "Explicit UTF-8 output and a corrected commit-message extraction; all intended comparisons then returned successfully.",
        },
        "records": records,
        "limits": [
            "The original report self-identifies only Auto. The actual model above comes from execution records, not that self-description.",
            "No new linguistic dictionary verification, native Android run or physical-device evidence.",
            "Delivered complete source lines and image bytes establish exposure, not comprehension.",
            "Private instructions, assistant reasoning, routing scores and prompts are not included.",
        ],
    }
    write("review-execution.json", receipt)
    print(json.dumps({key: receipt[key] for key in [
        "reportSha256", "responseModels", "usageModels", "toolCalls",
        "maximumConcurrentToolCalls", "overlapCount",
    ]}, indent=2))


if __name__ == "__main__":
    main()
