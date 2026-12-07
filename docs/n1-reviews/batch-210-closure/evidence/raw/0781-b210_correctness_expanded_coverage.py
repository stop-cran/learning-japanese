"""Measure fresh shell exposure and distinguish it from carried article review."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
receipt_path = F / "b210-review-runs/correctness/expanded/receipt.json"
receipt = json.loads(receipt_path.read_bytes())
head = "8e681945b0c762b3504be9428eb998f1834bc587"
initial = "bb68643ca658ebbc8b895b06778a4246c76bdfed"
assert receipt["snapshot"] == head
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
assert sha(raw[:receipt["cumulativeEventPrefixBytes"]]) == receipt["cumulativeEventPrefixSha256"]
segment = raw[receipt["priorEventPrefixBytes"]:receipt["cumulativeEventPrefixBytes"]]
events = [json.loads(line) for line in segment.splitlines()]
ends = {e["data"]["toolCallId"]: e["data"] for e in events if e["type"] == "tool.execution_complete"}
packet = F / "b210-packet-8e681945b0c7"
calls, complete, families, fetches = [], {}, {}, []
entries = re.findall(r"<entry>.*?</entry>", (packet / "primary-01.txt").read_text("utf-8"), re.S)
entries = {re.search(r"<ent_seq>(\d+)</ent_seq>", text).group(1): text for text in entries}
for event in events:
    if event["type"] != "tool.execution_start":
        continue
    data = event["data"]
    tool, args = data["toolName"].rsplit(".", 1)[-1], data["arguments"]
    if tool not in ("powershell", "web_fetch"):
        continue
    finish = ends[data["toolCallId"]]
    assert finish["success"]
    output = finish["result"]["content"].replace("\r\n", "\n")
    assert not any(term in output.lower() for term in ("content excluded", "access denied", "output truncated"))
    returned = {"toolCallId": data["toolCallId"], "normalizedOutputSha256": sha(output.encode()),
                "returnedChars": len(output)}
    if tool == "web_fetch":
        fetches.append({**returned, "url": args["url"],
                        "limits": "Current headed-page fetch, not a pinned source or a complete page archive."})
        continue
    command = args["command"]
    calls.append({**returned, "command": command})
    for name in ("snapshot.txt", "scope-supportMappings-01.txt"):
        path = packet / name
        text = path.read_text("utf-8-sig").strip()
        if text in output:
            complete[name] = {**returned, "fileSha256": sha(path.read_bytes()),
                              "extent": "complete file", "lines": len(text.splitlines())}
    for number in ("1180480", "1459700", "1180530"):
        if entries[number] in output:
            families[number] = {**returned, "extent": "complete selected JMdict entry",
                                "normalizedEntrySha256": sha(entries[number].encode())}
assert set(complete) == {"snapshot.txt", "scope-supportMappings-01.txt"}
assert set(families) == {"1180480", "1459700", "1180530"} and len(calls) == 3 and len(fetches) == 2
assert receipt["completeTextFiles"] == [
    "common/revision-from-initial-01.txt", "common/revision-from-initial-02.txt"]
diff_text = "".join((packet / name).read_text("utf-8") for name in
                    ("revision-from-initial-01.txt", "revision-from-initial-02.txt"))
added_text = "\n".join(line[1:] for line in diff_text.splitlines()
                       if line.startswith("+") and not line.startswith("+++")) + "\n"
new_bodies = {}
for name in ("words/押印.md", "words/捺印.md"):
    blob = subprocess.check_output(["git", "-c", "core.longpaths=true", "show", head + ":" + name])
    assert blob.decode("utf-8") in added_text
    new_bodies[name] = {"rawGitSha256": sha(blob), "lines": len(blob.splitlines()),
                       "exposure": "Complete new body in the fully returned revision diff."}
report = {
    "snapshot": head, "initialSnapshot": initial, "reviewReceiptSha256": sha(receipt_path.read_bytes()),
    "completeShellFiles": complete, "completeSelectedFamilies": families,
    "serialShellCalls": calls, "freshPublisherFetches": fetches,
    "newArticleBodiesThroughDiff": new_bodies,
    "fullDirectViewFiles": receipt["completeTextFiles"],
    "carriedEvidence": "The original eighteen scopes were read in the initial review; only the current revision diff and specified source passages were fresh this round.",
    "scopeClarifications": [
        "The report's 'ten retained deltas' is not ten freshly re-read retained bodies: the revision has two new word articles and eight modified pre-existing scoped articles; eleven scoped articles are unchanged.",
        "The listing command displayed filtered non-catalog/non-family names and the total216 packet-file count, not the content or all names of216 files.",
        "Publisher observations and supplementary mappings were selected contexts, not full-file reads.",
    ],
    "limits": [
        "Returned text proves exposure extent, not comprehension. No private events or hidden reasoning are copied.",
        "No pixels, native execution or complete current comparison-body reread is credited to this reviewer.",
        "The manifest digest was supplied to the reviewer; its independent recalculation is not claimed.",
    ],
}
target = F / "b210-correctness-expanded-coverage.json"
assert not target.exists()
target.write_bytes(encode(report))
print(json.dumps({"completeShellFiles": len(complete), "completeSelectedFamilies": len(families),
                  "fullDiffFiles": 2, "completeNewArticleBodies": len(new_bodies), "freshFetches": len(fetches)}))
