"""Record targeted source delivery without calling grep excerpts whole-page reads."""
import hashlib
import json
import re
from pathlib import Path

F = Path(__file__).parent
sha = lambda data: hashlib.sha256(data).hexdigest()
path, = (F / "b199-confirmation-runs").glob("correctness-*-receipt.json")
receipt = json.loads(path.read_bytes())
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
start, size = receipt["initialEventPrefixBytes"], receipt["eventBytes"]
assert sha(raw[:start]) == receipt["initialEventPrefixSha256"]
segment = raw[start:start + size]
assert sha(segment) == receipt["eventSha256"]
events = [json.loads(line) for line in segment.splitlines()]
finished = {e["data"]["toolCallId"]: e["data"] for e in events
            if e["type"] == "tool.execution_complete"}
access = json.loads((F / "b199-private-source-access.json").read_bytes())
sources = {F / row["privateHtml"]: row for row in access["sources"]}
targeted, packet_reads = [], []
for event in events:
    if event["type"] != "tool.execution_start" or event["data"]["toolName"] != "grep":
        continue
    data = event["data"]
    args = data["arguments"]
    assert isinstance(args["paths"], str), "Do not credit a batched read."
    source_path = Path(args["paths"])
    result = finished[data["toolCallId"]]
    assert result["success"]
    content = result["result"]["content"]
    source_bytes = source_path.read_bytes()
    original = source_bytes.decode("utf-8-sig").splitlines()
    matched, unique_positions = 0, []
    prefix = str(source_path)
    for line in content.splitlines():
        if line in {"", "--"}:
            continue
        assert line.startswith(prefix), (source_path.name, line[:120])
        text = line[len(prefix):]
        assert text[0] in ":-", (source_path.name, text[:40])
        text = text[1:]
        reported_position = None
        if args.get("-n"):
            numbered = re.fullmatch(r"(\d+)[:-](.*)", text)
            assert numbered, source_path.name
            reported_position, text = int(numbered[1]), numbered[2]
        positions = [number for number, value in enumerate(original, 1) if value == text]
        assert positions, (source_path.name, "Returned line does not match the bound file")
        if reported_position is not None:
            assert reported_position in positions
            positions = [reported_position]
        matched += 1
        if len(positions) == 1:
            unique_positions.append(positions[0])
    assert matched
    row = {
        "toolCallId": data["toolCallId"], "source": source_path.relative_to(F).as_posix(),
        "sourceSha256": sha(source_bytes), "pattern": args["pattern"],
        "afterContext": args.get("-A", 0), "matchedReturnedLines": matched,
        "unambiguousReturnedLineNumbers": unique_positions,
        "outputSha256": sha(content.encode("utf-8")),
    }
    if source_path in sources:
        bound = sources[source_path]
        assert row["sourceSha256"] == bound["sha256"]
        row.update(form=bound["form"], url=bound["url"])
        targeted.append(row)
    else:
        assert source_path.parent.name == "b199-packet-a889f372d60b"
        assert source_path.name in {"common-01.txt", "common-02.txt"}
        packet_reads.append(row)
assert {row["form"] for row in targeted} == set("陪陳陵陶隆隷雅雌霊")
full_sources = [view for view in receipt["views"]
                if view["source"].startswith("external/") and not view.get("image")]
images = [view for view in receipt["views"]
          if view["source"].startswith("external/") and view.get("image")]
assert len(full_sources) == 7 and len(images) == 3
record = {
    "snapshot": receipt["snapshot"], "receipt": path.name, "receiptSha256": sha(path.read_bytes()),
    "observedResponseModels": receipt["observedResponseModels"],
    "fullSourceViews": full_sources, "targetedCharacterReads": targeted,
    "originalArticleComparisonReads": packet_reads, "formationImages": images,
    "parserCorrection": "The first strict attempt stopped on unprefixed blanks from CRCRLF in grep output. Only empty presentation lines and -- group separators are skipped; every credited content line must match the bound source.",
    "limits": "Nine character entries were searched with returned context, not read in full. Returned lines match their original bound bytes; repeated generic lines have no uniquely assigned source position. Six actual headed dictionary inspections and one character page were delivered in full, plus three images. No fresh retrieval, whole-page claim for grep, independent linguistic judgment or proprietary source text is archived here.",
}
out = F / "b199-correctness-source-confirmation.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"fullSourceViews": len(full_sources),
                  "targetedCharacterForms": sorted({row["form"] for row in targeted}),
                  "targetedCalls": len(targeted), "packetComparisonCalls": len(packet_reads),
                  "images": len(images), "sha256": sha(out.read_bytes())}, ensure_ascii=False))
