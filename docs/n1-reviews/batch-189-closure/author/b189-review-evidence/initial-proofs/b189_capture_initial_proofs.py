"""Preserve B189 author evidence without touching the running review or learner tree."""
from pathlib import Path
import hashlib
import json
import subprocess

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b189-panel-state.json").read_bytes())
snapshot = state["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
packet = Path(state["packet"])
inventory = json.loads((packet / "inventory.json").read_bytes())
for name, record in inventory.items():
    payload = (packet / name).read_bytes()
    assert len(payload) == record["bytes"]
    assert hashlib.sha256(payload).hexdigest() == record["sha256"]
out = files / "b189-review-evidence" / "initial-proofs"
out.mkdir(parents=True, exist_ok=False)
names = [
    "b189-local-proofs.json", "b189-local-proofs-initial.json",
    "b189-reverse-kanji.json", "b189-reverse-kanji-initial.json",
    "b189-word-reading-proof.json", "b189-kanji-meaning-proof.json",
    "b189-meaning-regressions.json", "b189-meaning-label-dossier.json",
    "b189-native-source.json", "b189-reading-plan.json", "b189-reading-plan-trio.json",
    "b189-author-draft-before-corrections.json", "b189-author-draft-before-trio.json",
    "b189-initial-validation.txt",
    "b189-reused-quiz_safety.txt", "b189-reused-reading_exposure.txt", "b189-reused-reading_options.txt",
    f"b189-manifest-{snapshot[:12]}.json", f"b189-package-check-{snapshot[:12]}.txt",
]
inputs = {name: files / name for name in names}
inputs.update({path.name: path for path in files.glob("b189*.py")})
for folder in ("b189-gates---help", "b189-gates-author-corrected", "b189-gates-author-final"):
    for path in (files / folder).iterdir():
        assert path.is_file()
        inputs[folder + "/" + path.name] = path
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
    "limitations": "Byte consistency, not linguistic approval or a reviewer read. Active review logs are deliberately not copied.",
    "failedAuthorAttempts": [
        "n1-852 supplied --help to a positional-suffix runner; it ran the gates and preserved their results in b189-gates---help.",
        "n1-854 exposed18 obsolete fixed-schema diagnostics; exact diagnostics remain in the raw gate log and explicit local reconciliation.",
        "n1-858 reproduced the new態/てい reverse collision. Its original JSON is preserved.",
        "n1-860 lacked core.longpaths for ls-files and stopped before capture; n1-861 used the exact long-path-safe command.",
        "n1-863/864 rejected the six-choice reused-card draft; the supported three-choice replacement passed without changing validation rules.",
        "n1-871 lacked the repository-local n1lib wrapper and produced no dossier; n1-872 ran through the existing wrapper successfully.",
    ],
}
(out / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "authorEvidenceFiles": len(rows),
                  "packetHashesVerified": len(inventory), "learnerTreeChanged": False}))
