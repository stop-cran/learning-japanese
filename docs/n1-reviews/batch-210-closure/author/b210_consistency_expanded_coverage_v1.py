"""Audit delivered current text without counting comparisons as fresh rereads."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
receipt_path = F / "b210-review-runs/consistency/expanded/receipt.json"
receipt = json.loads(receipt_path.read_bytes())
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
assert sha(raw[:receipt["cumulativeEventPrefixBytes"]]) == receipt["cumulativeEventPrefixSha256"]
segment = raw[receipt["priorEventPrefixBytes"]:receipt["cumulativeEventPrefixBytes"]]
events = [json.loads(line) for line in segment.splitlines()]
ends = {e["data"]["toolCallId"]: e["data"] for e in events if e["type"] == "tool.execution_complete"}
outputs, probes, wrong_root = {}, [], []
for event in events:
    if event["type"] != "tool.execution_start":
        continue
    data = event["data"]
    if data["toolName"].rsplit(".", 1)[-1] != "powershell":
        continue
    end = ends[data["toolCallId"]]
    output = end["result"]["content"].replace("\r\n", "\n")
    outputs[data["toolCallId"]] = output
    if "Traceback (most recent call last)" in output:
        probes.append({"toolCallId": data["toolCallId"], "normalizedOutputSha256": sha(output.encode()),
                       "disposition": "Raw Git bytes were initially compared with normalized manifest hashes; later calls traced CRLF normalization and confirmed all26 runtime paths. This was an analysis-probe failure, not a candidate validation failure."})
    if r"C:\Users\romanko\repos\learning-japanese" in data["arguments"]["command"]:
        wrong_root.append(data["toolCallId"])


def matching_calls(text):
    text = text.strip().replace("\r\n", "\n")
    return [key for key, output in outputs.items() if text in output]


packet = F / "b210-packet-8e681945b0c7"
articles, comparisons, families = {}, {}, {}
for glob, target in (("common-*.txt", articles), ("reused-*.txt", articles),
                     ("comparison-*.txt", comparisons)):
    for path in packet.glob(glob):
        for block in re.split(r"(?m)(?=^FILE )", path.read_text("utf-8")):
            if not block.startswith("FILE "):
                continue
            name, body = block.split("\n", 1)
            calls = matching_calls(body)
            if calls:
                target[name.removeprefix("FILE ").strip()] = {
                    "normalizedBodySha256": sha(body.strip().encode()), "toolCalls": calls,
                    "extent": "Complete stripped body matched in returned shell text.",
                }
for pattern in ("primary-*.txt", "families-*.txt", "reverse-source-families-*.txt"):
    for path in packet.glob(pattern):
        for entry in re.findall(r"<entry>.*?</entry>", path.read_text("utf-8"), re.S):
            number = re.search(r"<ent_seq>(\d+)</ent_seq>", entry).group(1)
            calls = matching_calls(entry)
            if calls:
                families[number] = {"normalizedEntrySha256": sha(entry.encode()), "toolCalls": calls}
assert {"kanji/印.md", "words/押印.md", "words/捺印.md"} <= set(articles), sorted(articles)
assert len(probes) == 1 and wrong_root
assert receipt["observedResponseModels"] == {"gpt-6.2-sol": 23}
assert receipt["observedUsageModels"] == {"gpt-6.2-sol": 23}
assert receipt["maxCallsPerResponse"] == 1 and not receipt["overlappingCalls"]
head = "8e681945b0c762b3504be9428eb998f1834bc587"
manifest = subprocess.check_output(["git", "-c", "core.longpaths=true", "show", head + ":manifest.json"])
assert sha(manifest) == "db4da3b809aa1ac5edeab1a0a8d21e6b1e9bbbb0041f1d4615f3bb7d1946b0d4"
result = {
    "snapshot": head, "reviewReceiptSha256": sha(receipt_path.read_bytes()),
    "completeCurrentArticleBodiesReturned": articles, "completeComparisonBodiesReturned": comparisons,
    "completeCurrentEntryBlocksReturned": families,
    "failedAnalysisProbes": probes,
    "executionBoundaryDeviation": {
        "toolCalls": wrong_root,
        "observation": "These reviewer calls invoked pinned-commit Git queries with the primary checkout as their -C root, rather than the writer's allowed worktree. This is a routing deviation, not an authorized exception to the worktree boundary.",
        "evidenceFit": "The object revision and manifest digest match the writer's separately verified worktree-backed snapshot. No alternative-access or denied-call recovery is claimed.",
        "followup": "Preserve the original commands in local events, disclose the boundary here, and require the writer worktree or supplied packet for subsequent reviewer Git queries.",
    },
    "outputBindings": {key: {"normalizedOutputSha256": sha(value.encode()), "characters": len(value)}
                       for key, value in outputs.items()},
    "limits": [
        "Full returned text is exposure, not comprehension. Initial independent review and explicitly matched unchanged evidence carry separately.",
        "This matcher credits shell-returned full bodies and entries only; direct views, selected contexts and catalog scans have other extents.",
        "No original private events, reasoning, full output transcript or credential values are copied.",
    ],
}
target = F / "b210-consistency-expanded-coverage.json"
assert not target.exists()
target.write_bytes(encode(result))
print(json.dumps({"completeArticleBodies": len(articles), "completeComparisonBodies": len(comparisons),
                  "completeEntryBlocks": len(families), "failedAnalysisProbes": len(probes),
                  "primaryRootQueryCalls": len(wrong_root)}))
