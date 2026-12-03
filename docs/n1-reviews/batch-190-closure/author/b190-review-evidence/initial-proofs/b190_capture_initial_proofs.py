"""Preserve B190's author proofs and rejected attempts without copying live logs."""
from pathlib import Path
import hashlib
import json
import subprocess

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b190-panel-state.json").read_bytes())
snapshot = state["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
packet = Path(state["packet"])
inventory = json.loads((packet / "inventory.json").read_bytes())
for name, record in inventory.items():
    payload = (packet / name).read_bytes()
    assert len(payload) == record["bytes"]
    assert hashlib.sha256(payload).hexdigest() == record["sha256"]
out = files / "b190-review-evidence" / "initial-proofs"
out.mkdir(parents=True, exist_ok=False)
names = [
    "b190-local-proofs.json", "b190-reverse-kanji.json",
    "b190-word-reading-proof.json", "b190-kanji-meaning-proof.json",
    "b190-meaning-regressions.json", "b190-meaning-label-dossier.json",
    "b190-native-source.json", "b190-reading-reconciliation.json",
    "b190-author-draft-initial.json", "b190-author-draft-first-correction.json",
    "b190-validate-initial.txt", "b190-external-observations.json",
    f"b190-manifest-{snapshot[:12]}.json", f"b190-package-check-{snapshot[:12]}.txt",
]
inputs = {name: files / name for name in names}
inputs.update({path.name: path for path in files.glob("b190*.py")})
for folder in (
    "b190-gates-initial", "b190-gates-corrected", "b190-gates-author-final",
    "b190-author-draft-initial", "b190-author-draft-first-correction",
    "b190-packet-" + snapshot[:12],
):
    for path in (files / folder).rglob("*"):
        if path.is_file():
            inputs[folder + "/" + path.relative_to(files / folder).as_posix()] = path
rows = {}
for name, path in sorted(inputs.items()):
    payload = path.read_bytes()
    target = out / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    rows[name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
record = {
    "snapshot": snapshot, "baseCommit": state["base"], "files": rows,
    "reviewPacketFiles": len(inventory),
    "reviewPacketInventorySha256": hashlib.sha256((packet / "inventory.json").read_bytes()).hexdigest(),
    "limitations": "Byte consistency, not linguistic approval or a reviewer read. No live review logs copied.",
    "failedAuthorAttempts": [
        "Prepare933 stopped on unavailable誠 before runtime/evidence output; the rejected definitions remain preserved.",
        "Gates940 reproduced衰/サイ production exposure; gates946 closed full pools but exposed21 of23 one-holder cases. Both exact59-file drafts and raw diagnostics are retained.",
        "Shell950 lacked the repository-local n1lib wrapper and executed no proof. Shell951 used the wrapper and completed local/reverse checks, then exposed a partial-fixture assumption.",
        "The old partial fixture assumed every excluded pair had distinct answer titles. 均衡 andバランス already share balance; equilibrium, so identical-title blocking also prevents the counterfactual choice. The corrected helper separately verifies this fact without changing teaching titles or claiming the explicit guard alone removed that choice.",
        "Packet960 stopped before any review or state file because B190 uses provisionalDecisions rather than B189's selectionDecisions. Its partial directory is retained; the completed blind packet uses-v2 and strips the actual author-decision field.",
    ],
}
(out / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "authorEvidenceFiles": len(rows),
                  "packetHashesVerified": len(inventory), "learnerTreeChanged": False}))
