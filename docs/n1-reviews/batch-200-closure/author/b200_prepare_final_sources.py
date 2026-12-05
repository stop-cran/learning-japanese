"""Add the four fully inspected label-derived families without replacing prior packets."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

files, root = Path(__file__).parent, Path.cwd()
old = files / "b200-evidence" / "author-corrected"
extra = files / "b200-additional-label-evidence"
out = files / "b200-evidence" / "author-checked"
out.mkdir()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
selection = json.loads((old / "selection.json").read_bytes())
inspection = json.loads((old / "baseline-inspection.json").read_bytes())
record = json.loads((extra / "inventory.json").read_bytes())
assert sha((extra / "families.xml").read_bytes()) == record["packetSha256"]
decisions_raw = (files / "b200-additional-label-decisions.json").read_bytes()
decisions = json.loads(decisions_raw)
assert selection["baseCommit"] == record["baseCommit"] == decisions["baseCommit"]
known = set(selection["inspection"]["knownCompleteFamiliesRead"])
known.update(record["entryIds"])
assert len(known) == 272
selection["requestedForms"].update(record["requestedForms"])
ids = sorted({eid for group in selection["requestedForms"].values() for eid in group})
assert len(ids) == 165 and set(ids) <= known
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
(out / "families.xml").write_bytes(packet)
selection.update(
    entryIds=ids, packetSha256=sha(packet),
    previousSelectionSha256=sha((old / "selection.json").read_bytes()),
    additionalLabelFollowup=decisions, additionalLabelFollowupSha256=sha(decisions_raw),
    additionalLabelInventorySha256=sha((extra / "inventory.json").read_bytes()),
)
selection["inspection"].update(
    knownCompleteFamiliesRead=sorted(known), completeFamiliesRead=len(ids),
    completeAuthorFamiliesInspectedAcrossPackets=len(known),
)
selection["inspection"]["method"] += (
    " Four further complete families (1253760,1278460,1292200,1477250) were read "
    "after the actual-label pass: 272 distinct inspected families in total, "
    "with 165 in this final selected evidence packet.")
selection["inspection"]["additionalLabelReadExtents"] = decisions["inspection"]
rows = {row["path"]: row for row in inspection["files"]}
for name, row in record["articles"].items():
    assert name not in rows
    raw = subprocess.check_output(["git", "show", record["baseCommit"] + ":" + name])
    assert sha(raw) == row["gitBytesSha256"]
    rows[name] = dict(row, inspection="Complete direct view, followed by exact-base hash verification.")
assert len(rows) == 228
inspection.update(
    files=[rows[name] for name in sorted(rows)],
    previousInspectionSha256=sha((old / "baseline-inspection.json").read_bytes()),
    additionalLabelInventorySha256=sha((extra / "inventory.json").read_bytes()),
)
inspection["inspectionMethod"] += (
    " Four further exact-base articles (発揮,激励,催促,広める) read completely "
    "after the actual-label pass: 228 distinct articles in total.")
for name, data in (("selection.json", selection), ("baseline-inspection.json", inspection)):
    (out / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                          "utf-8", newline="\n")
receipt = {
    "packetFamilies": len(ids), "inspectedFamilies": len(known), "inspectedArticles": len(rows),
    "files": {p.name: sha(p.read_bytes()) for p in sorted(out.iterdir())},
    "previousSelectionSha256": selection["previousSelectionSha256"],
    "additionalDecisionsSha256": sha(decisions_raw),
}
(files / "b200-final-source-receipt.json").write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(receipt, ensure_ascii=False))
