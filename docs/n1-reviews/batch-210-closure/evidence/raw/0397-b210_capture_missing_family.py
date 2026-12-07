"""Preserve the exact missing ああ identity without rewriting earlier captures."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
OUT = F / "b210-source-completion-v1"
pin = F / "n1-inputs" / "JMdict_e.gz"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert not OUT.exists()
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
pending, captured, count = None, [], 0


def inspect(entry):
    global count
    count += 1
    if entry.findtext("ent_seq") == "2085080":
        captured.append(ET.tostring(entry, encoding="utf-8"))


with gzip.open(pin, "rb") as stream:
    for _, node in ET.iterparse(stream, events=("end",)):
        if pending is not None:
            inspect(pending)
            pending.clear()
            pending = None
        if node.tag == "entry":
            pending = node
    if pending is not None:
        inspect(pending)
assert count == 219335 and len(captured) == 1
raw, = captured
OUT.mkdir()
(OUT / "2085080.xml").write_bytes(raw)
record = {
    "dictionaryGzipSha256": sha(pin.read_bytes()), "entriesScanned": count,
    "families": {"2085080": {"sha256": sha(raw), "bytes": len(raw)}},
    "failedLedgerScriptSha256": sha((F / "b210_ledger.py").read_bytes()),
    "failure": "The ledger's 於/ああ source-only comparison named 2085080, but the prior 113-family consolidation lacked that family. The assertion stopped before any batch-210 repository files were written.",
    "rootCause": "The existing ああ article identity was inspected, but the supplemental collector scanned citations only in the active new kanji and seven in-scope words, not this unchanged comparison article. Article identity is not a captured complete dictionary family.",
    "correction": "Preserve the full 2085080 family from the same pin and add it to a successor consolidation after reading it. Keep the first capture and failed-ledger boundary.",
    "serialization": "Expanded ElementTree entry including its parsed tail, serialized at the next event; not an original XML byte slice.",
    "inspection": "Capture only at creation; the following tool output returns the complete entry for author inspection.",
}
(OUT / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                 "utf-8", newline="\n")
print(raw.decode(), end="")
print(json.dumps({"entryId": "2085080", "sha256": sha(raw), "bytes": len(raw)}))
