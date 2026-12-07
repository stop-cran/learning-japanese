"""Supplement a view-only receipt using exact text actually returned by shell calls."""
import argparse
import hashlib
import json
import re
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
parser = argparse.ArgumentParser()
parser.add_argument("receipt")
args = parser.parse_args()
receipt_path = (F / args.receipt).resolve()
assert receipt_path.is_relative_to(F.resolve())
receipt_raw = receipt_path.read_bytes()
receipt = json.loads(receipt_raw)
all_events = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
offset = receipt["priorEventPrefixBytes"]
raw = all_events[offset:offset + receipt["eventBytes"]]
assert sha(raw) == receipt["eventSha256"]
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
starts = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_start"}
outputs, diagnostics = {}, []
for event in (e for e in events if e["type"] == "tool.execution_complete"):
    data = event["data"]
    start = starts[data["toolCallId"]]["data"]
    if start["toolName"].rsplit(".", 1)[-1] != "powershell" or not data["success"]:
        continue
    content = data.get("result", {}).get("content", "")
    assert isinstance(content, str)
    outputs[data["toolCallId"]] = content.replace("\r\n", "\n")
    if content.startswith(("Invoke-History:", "Remove-Item:")):
        diagnostics.append({
            "toolCallId": data["toolCallId"], "toolReportedSuccess": True,
            "returnedCommandError": content.splitlines()[0],
            "outputSha256": sha(content.encode("utf-8")),
            "observation": "PowerShell alias resolution error, not a successful file read. No delivery is credited.",
        })
packet = F / "b207-packet-832e38bf9731"
inventory = json.loads((packet / "inventory.json").read_bytes())
files, articles = {}, {}
for name, row in inventory.items():
    data = (packet / name).read_bytes()
    assert sha(data) == row["sha256"]
    text = data.decode("utf-8").replace("\r\n", "\n").rstrip("\n")
    if len(text) >= 100:
        matches = [key for key, output in outputs.items() if text in output]
        if matches:
            files[name] = {"sha256": sha(data), "lines": row["lines"], "toolCallIds": matches}
    if name.startswith("comparison-"):
        for match in re.finditer(r"(?ms)^FILE ([^\n]+)\n(.*?)(?=^FILE |\Z)", text):
            article = match.group(0).rstrip("\n")
            keys = [key for key, output in outputs.items() if article in output]
            if keys:
                articles[match.group(1)] = {
                    "packetFile": name, "fullArticleTextSha256": sha(article.encode()),
                    "toolCallIds": keys,
                }
expected = ("snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt")
target = receipt_path.parent / "shell-delivery.json"
assert not target.exists()
result = {
    "snapshot": receipt["snapshot"], "facet": receipt["facet"], "stage": receipt["stage"],
    "sessionId": receipt["sessionId"], "receiptSha256": sha(receipt_raw),
    "completePacketFilesByExactReturnedText": files,
    "completeComparisonArticlesByExactReturnedText": articles,
    "commonMissingAfterShellSupplement": [name for name in expected if name not in files],
    "commandDiagnostics": diagnostics,
    "limits": "Fresh audit of recorded delivery, not fresh reviewer reads or proof of comprehension. Complete text must occur contiguously inside a successful shell result. Heading-only, partial, external and image reads are not credited. The original view-only receipt and its missing-range fields remain unchanged.",
}
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completePacketFiles": len(files), "comparisonArticles": sorted(articles),
                  "commonMissing": result["commonMissingAfterShellSupplement"],
                  "commandDiagnostics": len(diagnostics)}, ensure_ascii=False))
