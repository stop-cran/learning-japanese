"""Reconcile final review claims with returned public packet text, not file access alone."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
packet = F / "b210-final-confirmation-6069b8c18875"
inventory = json.loads((packet / "inventory.json").read_bytes())
packet_names = [*inventory, "inventory.json"]
records = {}
for facet in ("correctness", "consistency", "comprehensibility"):
    receipt_path = F / "b210-review-runs" / facet / "confirmation-final/receipt.json"
    receipt = json.loads(receipt_path.read_bytes())
    raw_log = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
    segment = raw_log[receipt["priorEventPrefixBytes"]:receipt["cumulativeEventPrefixBytes"]]
    assert sha(segment) == receipt["eventSha256"]
    events = [json.loads(line) for line in segment.splitlines() if line.strip()]
    complete = {event["data"]["toolCallId"]: event["data"]
                for event in events if event["type"] == "tool.execution_complete"}
    shell_full, shell_tail, roots = {}, [], []
    for event in events:
        if event["type"] != "tool.execution_start":
            continue
        data = event["data"]
        if data["toolName"].rsplit(".", 1)[-1] != "powershell":
            continue
        result = complete[data["toolCallId"]]
        assert result["success"]
        output = result.get("result", {}).get("content", "")
        command = data["arguments"]["command"]
        assert r"C:\Users\romanko\repos\learning-japanese" not in command
        if "copilot-worktrees" in command:
            roots.append({"toolCallId": data["toolCallId"],
                          "root": r"C:\Users\romanko\repos\copilot-worktrees\learning-japanese\romanko-microsoft-miniature-barnacle"})
        for name in packet_names:
            text = (packet / name).read_text("utf-8-sig")
            if text.rstrip("\n") in output:
                shell_full.setdefault(name, []).append(data["toolCallId"])
        text = (packet / "runtime-bindings.json").read_text("utf-8-sig")
        if text[-2000:] in output and text not in output:
            shell_tail.append({"file": "runtime-bindings.json", "toolCallId": data["toolCallId"],
                               "returnedTailCharacters": 2000, "totalCharacters": len(text),
                               "characterStartZeroBased": len(text) - 2000})
    full_views = sorted(
        name.removeprefix("common/") for name in receipt["completeTextFiles"]
        if name.startswith("common/"))
    records[facet] = {
        "receipt": receipt_path.relative_to(F).as_posix(), "receiptSha256": sha(receipt_path.read_bytes()),
        "fullPacketTextsReturned": sorted(set(full_views) | set(shell_full)),
        "completeViewTexts": full_views, "completeShellTexts": shell_full,
        "partialShellTexts": shell_tail, "gitQueryRoots": roots,
        "imageRequests": [row for row in receipt["views"] if row.get("imageRequest")],
        "limits": "Exact returned text and image-request evidence, not proof of semantic comprehension, retained pixels or physical-device behavior.",
    }
assert set(records["consistency"]["completeShellTexts"]) == set(packet_names) - {"runtime-bindings.json"}
assert len(records["consistency"]["partialShellTexts"]) == 1
records["consistency"]["reportQualification"] = (
    "The report's 'all seven final packet files' overstates complete model-visible text. "
    "Six packet bodies plus inventory were returned completely; runtime-bindings had its key list "
    "and final2000 characters returned. All seven files were hash-checked by the script. "
    "The independent exact two-path Git diff, full current word and manifest comparison substantiate "
    "the claimed unchanged fields without requiring a full read of that derived binding file. "
    "The original report is preserved; this qualification does not relabel file access as full text exposure."
)
target = F / "b210-final-read-coverage.json"
assert not target.exists()
target.write_bytes(encode({"snapshot": "6069b8c188750c489b7bec8af4f23fe496ca6add",
                          "facets": records}))
print(json.dumps({facet: {"fullPacketTexts": len(row["fullPacketTextsReturned"]),
                          "images": len(row["imageRequests"])}
                  for facet, row in records.items()}))
