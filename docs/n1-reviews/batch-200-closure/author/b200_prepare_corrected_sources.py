"""Preserve original captures and assemble the fully inspected follow-up packet."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

from b200_content import BASE

root, files = Path.cwd(), Path(__file__).parent
evidence = files / "b200-evidence"
old = evidence / "final"
out = evidence / "author-corrected"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
out.mkdir()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
selection = json.loads((old / "selection.json").read_bytes())
inspection = json.loads((old / "baseline-inspection.json").read_bytes())
original_selection_sha = sha((old / "selection.json").read_bytes())
known = set()
for path in (
    evidence / "candidate-selection.json",
    evidence / "baseline" / "family-selection.json",
    old / "selection.json",
):
    known.update(json.loads(path.read_bytes())["entryIds"])
assert len(known) == 232
all_articles = {row["path"]: row for row in inspection["files"] + inspection["pendingCompleteReads"]}
assert len(all_articles) == 189
parts = {}
for folder in ("b200-overlap-evidence", "b200-overlap-evidence-related"):
    directory = files / folder
    record = json.loads((directory / "inventory.json").read_bytes())
    assert record["baseCommit"] == BASE
    known.update(record["entryIds"])
    for form, ids in record["requestedForms"].items():
        if form in selection["requestedForms"]:
            assert selection["requestedForms"][form] == ids, form
        selection["requestedForms"][form] = ids
    for group in ("familyParts", "articleParts"):
        for name, row in record[group].items():
            assert sha((directory / name).read_bytes()) == row["sha256"]
    parts[folder] = {
        "inventorySha256": sha((directory / "inventory.json").read_bytes()),
        "familyParts": record["familyParts"],
        "articleParts": record["articleParts"],
        "newEntryIds": record["pendingNewEntryIds"],
    }
    for name, row in record["baselineArticles"].items():
        assert name not in all_articles, name
        raw = subprocess.check_output(["git", "show", BASE + ":" + name])
        assert sha(raw) == row["sha256"]
        all_articles[name] = {
            "path": name, "gitBytesSha256": row["sha256"], "lines": row["lines"],
            "inspection": ("Full direct article view and exact-base normalized-byte comparison."
                           if folder.endswith("-related") else "Complete article read in the seven-part follow-up packet."),
        }
ids = sorted({eid for group in selection["requestedForms"].values() for eid in group})
assert len(known) == 268 and set(ids) <= known
assert len(all_articles) == 224
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
(out / "families.xml").write_bytes(packet)
decisions_raw = (files / "b200-followup-decisions.json").read_bytes()
selection.update(
    entryIds=ids,
    packetSha256=sha(packet),
    originalFinalSelectionSha256=original_selection_sha,
    followupPackets=parts,
    labelFollowup=json.loads(decisions_raw),
    labelFollowupSha256=sha(decisions_raw),
)
selection["inspection"] = {
    "knownCompleteFamiliesRead": sorted(known), "pendingEntryIds": [],
    "completeFamiliesRead": len(ids),
    "completeAuthorFamiliesInspectedAcrossPackets": len(known),
    "method": "Initial 158, baseline-additional 51 and final-reference 23 distinct families read completely; all eight follow-up parts (46 families, 34 additional) and the related six-family part (2 additional) read completely. The selection is a subset of 268 distinct inspected families.",
    "followupReadExtents": json.loads(decisions_raw)["inspection"],
    "limits": "Complete family inspection is not frequency measurement, an exhaustive synonym audit, approval of rejected hypotheses or independent review.",
}
inspection.update(
    files=[all_articles[name] for name in sorted(all_articles)],
    pendingCompleteReads=[],
    originalFinalInspectionSha256=sha((old / "baseline-inspection.json").read_bytes()),
    followupPackets=parts,
    inspectionMethod="All 189 original/final-reference articles plus 32 complete follow-up articles and three directly viewed related articles; 224 distinct exact-base articles.",
)
for name, data in (("selection.json", selection), ("baseline-inspection.json", inspection)):
    (out / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                          "utf-8", newline="\n")
archive = files / "b200-before-followup-proofs"
archive.mkdir()
for name in (
    "b200-meaning-regressions.json", "b200-word-reading-proof.json",
    "b200-kanji-meaning-proof.json",
):
    shutil.copyfile(files / name, archive / name)
receipt = {
    "baseCommit": BASE, "sourceSelectionFamilies": len(ids),
    "distinctInspectedFamilies": len(known), "distinctInspectedArticles": len(all_articles),
    "preservedOriginalSelectionSha256": original_selection_sha,
    "newFiles": {path.name: sha(path.read_bytes()) for path in sorted(out.iterdir())},
    "preservedProofs": {path.name: sha(path.read_bytes()) for path in sorted(archive.iterdir())},
    "decisionSha256": sha(decisions_raw),
}
(files / "b200-corrected-source-receipt.json").write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(receipt, ensure_ascii=False))
