"""Freeze the docs-only ledger repair beside the unchanged learner packet."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
LEARNER = "b53d172f397de43874395f39146358922d5bb5d0"
HEAD = "426eef6f49fae0aafc96bca9f917b791cf03119d"
LEDGER = "docs/n1-sources/batch-206-progress.json"
OUT = F / ("b206-ledger-confirm-" + HEAD[:12])


def git(*args):
    return subprocess.check_output(["git", "--no-pager", *args], cwd=ROOT)


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


assert git("rev-parse", "HEAD").decode().strip() == HEAD
assert not git("status", "--porcelain").strip()
assert git("diff", "--name-only", LEARNER, HEAD).decode().splitlines() == [LEDGER]
manifest = git("show", HEAD + ":manifest.json")
assert manifest == git("show", LEARNER + ":manifest.json")
ledger_bytes = git("show", HEAD + ":" + LEDGER)
ledger = json.loads(ledger_bytes)
gates = json.loads((F / "b206-ledger-fix-checks/results.json").read_bytes())
assert len(gates) == 2 and all(row["exitCode"] == 0 for row in gates)
spring = [row for row in ledger["changedReusedPassages"] if row["article"] == "kanji/春.md"]
assert len(spring) == 1
assert spring[0]["draftNormalizedSha256"] == digest(git("show", HEAD + ":kanji/春.md"))
OUT.mkdir(exist_ok=False)


def save(name, value):
    payload = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
    (OUT / name).write_bytes(payload)


save("snapshot.json", {
    "learnerReviewedSnapshot": LEARNER,
    "docsOnlySuccessor": HEAD,
    "changedPaths": [LEDGER],
    "ledgerCommittedSha256": digest(ledger_bytes),
    "manifestByteIdenticalToLearnerSnapshot": True,
    "manifestSha256": digest(manifest),
    "contentVersion": json.loads(manifest)["contentVersion"],
    "limits": "This addendum does not replace the frozen learner packet or establish publication. The two gate runs used the final ledger bytes before their docs-only commit.",
})
save("ledger.diff", git("diff", LEARNER, HEAD, "--", LEDGER))
save("retained-spring-record.json", spring[0])
save("gates.json", gates)
for label in ("audit", "validate"):
    for stream in ("stdout", "stderr"):
        save(label + "-" + stream + ".txt", (F / "b206-ledger-fix-checks" / (label + "-" + stream + ".txt")).read_bytes())
inventory = {}
for path in sorted(OUT.iterdir()):
    data = path.read_bytes()
    inventory[path.name] = {"sha256": digest(data), "bytes": len(data)}
save("inventory.json", inventory)
print(json.dumps({"directory": str(OUT), "files": len(inventory) + 1, "snapshot": HEAD, "contentVersion": json.loads(manifest)["contentVersion"]}))
