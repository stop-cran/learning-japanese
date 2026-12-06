"""Catch omitted flat packet files in the generated archive count."""
import json
from pathlib import Path

F = Path(__file__).parent
record = json.loads((F / "b204-closure-input-plan.json").read_bytes())
folders = [
    "b204-packet-33545cd8713e", "b204-mechanical-33545cd8713e",
    "b204-packet-0633ae36089d", "b204-confirmation-0633ae36089d",
]
expected = sum(path.is_file() for folder in folders for path in (F / folder).iterdir())
assert record["packetFiles"] == expected, (record["packetFiles"], expected)
assert len(record["files"]) == expected + len(record["rawInputMap"])
print(json.dumps({"packetFiles": expected, "allFiles": len(record["files"]),
                  "rawInputs": len(record["rawInputMap"]), "passed": True}))
