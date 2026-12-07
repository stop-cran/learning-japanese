"""Capture full pinned families for the new seal-impression comparison screen."""
from pathlib import Path
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

F = Path(__file__).parent
OUT = F / "b210-peer-comparisons-v2"
pin = F / "n1-inputs" / "JMdict_e.gz"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
expected = "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
ids = {"1168390", "1223210", "1488700", "1497710", "1535300"}
assert not OUT.exists() and sha(pin.read_bytes()) == expected
pending, captured, count = None, {}, 0


def inspect(entry):
    global count
    count += 1
    eid = entry.findtext("ent_seq")
    if eid in ids:
        assert eid not in captured
        captured[eid] = ET.tostring(entry, encoding="utf-8")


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
assert count == 219335 and set(captured) == ids
OUT.mkdir()
for eid, raw in sorted(captured.items()):
    (OUT / f"{eid}.xml").write_bytes(raw)
    print(raw.decode(), end="")
receipt = {
    "dictionaryGzipSha256": expected, "entriesScanned": count,
    "families": {eid: {"sha256": sha(raw), "bytes": len(raw)} for eid, raw in sorted(captured.items())},
    "scope": "Complete selected comparison families, printed in full for inspection. Current articles 印象, 記号, 標識, 符号 and 目印 were read in full before this extraction. These are comparison evidence, not new support articles or independent approval.",
    "serialization": "Expanded ElementTree entries with parsed tails, not original XML byte slices.",
}
(OUT / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                                 "utf-8", newline="\n")
print(json.dumps({"captured": len(captured), "bytes": sum(map(len, captured.values()))}))
