"""Extend the final source packet without modifying earlier inspection records."""
import hashlib
import json
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
OLD = F / "b201-evidence" / "author-checked"
OUT = F / "b201-evidence" / "author-labels"
capture = json.loads((F / "b201-author-draft-curation.json").read_bytes())
for name, digest in capture["files"].items():
    assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
followup = json.loads((F / "b201-label-followup" / "inventory.json").read_bytes())
for name, info in followup["files"].items():
    assert hashlib.sha256((F / "b201-label-followup" / name).read_bytes()).hexdigest() == info["sha256"]
red = (F / "b201-label-guards-red.txt").read_text("utf-8")
assert "FAILED (failures=39)" in red and "\nERROR:" not in red
assert not OUT.exists()

selection = json.loads((OLD / "selection.json").read_bytes())
ids = sorted(set(selection["entryIds"]) | set(followup["entryIds"]))
assert len(ids) == 71
sys.path.insert(0, str(ROOT / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((F / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
selection["entryIds"] = ids
selection["packetSha256"] = hashlib.sha256(packet).hexdigest()
selection["requestedForms"].update(followup["forms"])
inspection = selection["inspection"]
inspection["knownCompleteFamiliesRead"] = sorted(
    set(inspection["knownCompleteFamiliesRead"]) | set(followup["entryIds"]))
assert len(inspection["knownCompleteFamiliesRead"]) == 192
inspection["completeFamiliesRead"] = 71
inspection["completeAuthorFamiliesInspectedAcrossPackets"] = 192
inspection["method"] += (
    " All 22 complete followup families were read in label-followup/families-01.txt; "
    "six were already inspected and sixteen are additional. All fourteen complete "
    "counterpart articles were read in both label-followup/articles parts."
)
selection["labelFollowup"] = {
    "originalSelectionSha256": hashlib.sha256((OLD / "selection.json").read_bytes()).hexdigest(),
    "followupInventorySha256": hashlib.sha256((F / "b201-label-followup" / "inventory.json").read_bytes()).hexdigest(),
    "familiesAdded": sorted(set(ids) - set(json.loads((OLD / "selection.json").read_bytes())["entryIds"])),
    "originalRecordsPreserved": True,
}
OUT.mkdir()
(OUT / "families.xml").write_bytes(packet)
(OUT / "selection.json").write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
for name in ("baseline-inspection.json", "word-source-inspection.json", "rulings.json"):
    (OUT / name).write_bytes((OLD / name).read_bytes())
print(json.dumps({"selectedCompleteFamilies": 71, "distinctFamiliesRead": 192,
                  "followupCounterpartsRead": 14, "originalRecordsPreserved": True}))
