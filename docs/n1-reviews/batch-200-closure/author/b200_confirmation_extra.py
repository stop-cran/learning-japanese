"""Reuse exact-delivery and model auditing on the confirmation suffix, not old turns."""
from pathlib import Path
import ast

F = Path(__file__).parent
source = (F / "b200_extra_review_receipt.py").read_text("utf-8")
before = '''raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()[:receipt["eventBytes"]]
assert sha(raw) == receipt["eventSha256"]'''
after = '''full_log = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
offset = receipt["initialEventPrefixBytes"]
assert sha(full_log[:offset]) == receipt["initialEventPrefixSha256"]
raw = full_log[offset:offset + receipt["eventBytes"]]
assert len(raw) == receipt["eventBytes"] and sha(raw) == receipt["eventSha256"]'''
assert source.count(before) == 1
source = source.replace(before, after)
for before, after in (
    ('("b200-packet-" + receipt["snapshot"][:12])', '("b200-confirm-" + receipt["snapshot"][:12])'),
    ('"schemaVersion": 2,', '"schemaVersion": 4,\n    "stage": "confirmation",\n    "initialEventPrefixBytes": offset,\n    "initialEventPrefixSha256": receipt["initialEventPrefixSha256"],'),
    ('"eventPrefixBytes": len(raw), "eventPrefixSha256": sha(raw),',
     '"eventSuffixBytes": len(raw), "eventSuffixSha256": sha(raw),'),
    ('F / "b200-review-runs" / (', 'F / "b200-confirmation-runs" / ('),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
anchor = 'usage = [e["data"]["usage"] for e in events if e["type"] == "session.usage_record"]'
assert source.count(anchor) == 1
source = source.replace(anchor, r'''import re
for event in events:
    if event["type"] != "tool.execution_start":
        continue
    data = event["data"]
    if data["toolName"] != "powershell":
        continue
    command = data["arguments"]["command"]
    finish = finishes[data["toolCallId"]]["data"]
    if str(packet) not in command or not finish["success"]:
        continue
    message = finish["result"]["content"]
    saved = re.search(r"^Output too large.*\n?", message)
    path_match = re.search(r"Saved to: ([^\r\n]+)", message)
    if not saved or not path_match:
        continue
    spool = Path(path_match[1].strip())
    spool_raw = spool.read_bytes()
    spool_lines = spool_raw.decode("utf-8-sig").splitlines()
    delivered, chunk_reads = set(), []
    for read_event in events:
        if read_event["type"] != "tool.execution_start":
            continue
        read_data = read_event["data"]
        if read_data["toolName"] != "view" or Path(read_data["arguments"]["path"]) != spool:
            continue
        read_finish = finishes[read_data["toolCallId"]]["data"]
        if not read_finish["success"]:
            continue
        first = (read_data["arguments"].get("view_range") or [1])[0]
        returned = read_finish["result"]["content"]
        matched = 0
        for line, (actual, wanted) in enumerate(
                zip(returned.splitlines(), spool_lines[first - 1:]), first):
            if actual not in (wanted, f"L{line}:{wanted}"):
                break
            matched += 1
        delivered.update(range(first, first + matched))
        chunk_reads.append({
            "toolCallId": read_data["toolCallId"], "first": first, "matched": matched,
            "outputSha256": sha(returned.encode("utf-8"))
        })
    for name in list(remaining):
        if name not in command:
            continue
        payload = (packet / name).read_bytes()
        wanted = payload.decode("utf-8").splitlines()
        positions = [i for i in range(len(spool_lines) - len(wanted) + 1)
                     if spool_lines[i:i + len(wanted)] == wanted]
        if len(positions) != 1:
            continue
        start = positions[0] + 1
        if not set(range(start, start + len(wanted))) <= delivered:
            continue
        supplemental_reads.append({
            "source": "sources/" + name, "sourceSha256": sha(payload),
            "tool": "powershell followed by view", "toolCallId": data["toolCallId"],
            "spoolName": spool.name, "spoolSha256": sha(spool_raw),
            "spoolSourceStartLine": start, "matchedSourceLines": len(wanted),
            "sourceFirstLine": 1, "sourceLastLine": len(wanted), "chunkReads": chunk_reads,
            "method": "The successful packet-bound shell identifies the spool path. The exact complete source sequence occurs once in that spool, and every source line was returned by successful range views of that exact path. The truncated shell preview alone is not credited."
        })
        del remaining[name]

''' + anchor)
ast.parse(source)
exec(compile(source, str(F / "b200-confirmation-extra-effective.py"), "exec"))
