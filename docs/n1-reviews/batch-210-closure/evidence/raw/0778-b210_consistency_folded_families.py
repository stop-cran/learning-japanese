"""Verify the reviewer's exact line-folded delivery of seven new complete entries."""
from pathlib import Path
import hashlib
import json
import re

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt_path = F / "b210-review-runs/consistency/expanded/receipt.json"
receipt = json.loads(receipt_path.read_bytes())
raw = (F.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
assert sha(raw[:receipt["cumulativeEventPrefixBytes"]]) == receipt["cumulativeEventPrefixSha256"]
events = [json.loads(line) for line in raw[receipt["priorEventPrefixBytes"]:
                                         receipt["cumulativeEventPrefixBytes"]].splitlines()]
call = "call_LDdYpZlZN2qp7szY6Vmkqw5i"
output = next(event["data"]["result"]["content"] for event in events
              if event["type"] == "tool.execution_complete" and event["data"]["toolCallId"] == call)
assert "UnicodeDecodeError" in output


def families(folder):
    found = {}
    for pattern in ("families-*.txt", "primary-*.txt", "reverse-donor-families-*.txt"):
        for path in folder.glob(pattern):
            for entry in re.findall(r"<entry>.*?</entry>", path.read_text("utf-8"), re.S):
                number = re.search(r"<ent_seq>(\d+)", entry).group(1)
                assert number not in found or found[number].strip() == entry.strip()
                found[number] = entry
    return found


old = families(F / "b210-packet-bb68643ca658")
current = families(F / "b210-packet-8e681945b0c7")
new = {number: entry for number, entry in current.items()
       if old.get(number, "").strip() != entry.strip()}
assert len(old) == 117 and len(current) == 124 and len(new) == 7
matched = {}
for number, entry in new.items():
    folded = " ".join(line.strip() for line in entry.splitlines())
    assert folded in output, number
    matched[number] = {"originalEntrySha256": sha(entry.encode()),
                       "returnedFoldedEntrySha256": sha(folded.encode()),
                       "completeOriginalLines": len(entry.splitlines())}
result = {
    "snapshot": receipt["snapshot"], "reviewReceiptSha256": sha(receipt_path.read_bytes()),
    "toolCallId": call, "returnedOutputSha256": sha(output.encode()),
    "oldCompleteEntryBlocks": 117, "currentCompleteEntryBlocks": 124,
    "unchangedEntryBlocks": 117, "newCompleteEntryBlocksReturned": matched,
    "transformation": "Exactly the reviewer's join of stripped original lines with one space. All entry elements, text, restrictions and flags remain in the returned string.",
    "limits": [
        "The later default-decoder failure happened after all seven entry strings were returned; it does not establish exposure to the subsequent failed rubric read. That rubric check was repeated using UTF-8.",
        "The preceding exact-multiline matcher reports zero entry matches because it does not recognize this explicit line folding. This additive record, not a new reviewer run, supplies the seven measured matches.",
        "A returned-string match is exposure, not comprehension. The117 unchanged entries carry prior stated review, not a fresh full read here.",
    ],
}
target = F / "b210-consistency-folded-families.json"
assert not target.exists()
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"completeAddedFamiliesReturned": len(matched), "unchangedEntryBlocks": 117}))
