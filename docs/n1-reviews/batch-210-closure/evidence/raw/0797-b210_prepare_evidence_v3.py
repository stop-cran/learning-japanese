"""Extend the preserved initial source packet with six inspected comparison families."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
source = (F / "b210-prepare-evidence-v2-effective.py").read_text("utf-8")
changes = [
    ('OUT = F / "b210-prepared-v2"', 'OUT = F / "b210-prepared-v3"'),
    ('"b210-source-completion-v1": "receipt.json"}',
     '"b210-source-completion-v1": "receipt.json", "b210-peer-sources-v1": "receipt.json", '
     '"b210-peer-comparisons-v2": "receipt.json"}'),
    ('captured, count = {}, 0',
     '''inspection["reviewCorrectionFamilyReads"] = {
    "1343640": "署名: one noun/suru sense, signature/autograph; exact complete family printed and read.",
    "1168390": "印象: one noun sense, impression; retained article teaches the mental impression.",
    "1223210": "記号: one noun sense, sign/symbol/mark; complete family and retained representational-mark article read.",
    "1488700": "標識: sign/mark/marker/beacon and a separate linguistic marker sense; complete family and article read.",
    "1497710": "符号: sign/mark/symbol/code and a separate mathematical sign sense; complete family and article read.",
    "1535300": "目印: identifying mark/sign, landmark/guide, and archaic Edo-period trademark; complete family and article read."
}
captured, count = {}, 0'''),
    ('save("publisher-observations.json", publisher)',
     '''publisher["reviewSealPeers"] = json.loads((F / "b210-peer-sources-v1" / "publisher-observations.json").read_bytes())
save("publisher-observations.json", publisher)'''),
]
for old, new in changes:
    assert source.count(old) == 1, old
    source = source.replace(old, new)
effective = F / "b210-prepare-evidence-v3-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
out = F / "b210-prepared-v3"
data = json.loads((out / "lexical-selection.json").read_bytes())
assert data["membership"]["distinctUnion"] == 120
initial = json.loads((F / "b210-prepared-v2" / "lexical-selection.json").read_bytes())
assert all(data["entrySha256"][eid] == value for eid, value in initial["entrySha256"].items())
(out / "successor.json").write_text(json.dumps({
    "initialPacketSha256": initial["xmlSha256"],
    "initialFamilyCount": 114, "currentFamilyCount": 120,
    "addedIds": sorted(set(data["entryIds"]) - set(initial["entryIds"]), key=int),
    "allInitialFamiliesUnchanged": True,
    "generatorSha256": hashlib.sha256(effective.read_bytes()).hexdigest(),
    "boundary": "Adds source evidence after the initial reviews; those reviews' frozen 114-family packet remains unchanged.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
