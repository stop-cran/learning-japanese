"""Persist exact signed-candidate checks without overwriting earlier runs."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "832e38bf973109d7bbac23b803214bafc272ffe8"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SHA
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
OUT = F / "b207-freeze-gates-v1"
assert not OUT.exists()
OUT.mkdir()
py = [sys.executable, "-B", "-X", "utf8"]
results = {}
for label, command in (
    ("archive", py + [str(F / "b207_manifest_evidence.py")]),
    ("audit", py + [str(ROOT / "tools" / "audit_n1_batch.py"), "--batch", "207"]),
    ("budget", py + [str(ROOT / "tools" / "check_content_budget.py")]),
    ("packages", py + [str(ROOT / "tools" / "content_packages.py"), "check", "--commit", SHA]),
):
    result = subprocess.run(command, capture_output=True, timeout=600)
    raw = result.stdout + result.stderr
    (OUT / (label + ".txt")).write_bytes(raw)
    results[label] = {"exitCode": result.returncode, "sha256": hashlib.sha256(raw).hexdigest()}
    print(label, result.returncode, raw.decode("utf-8").strip(), flush=True)
    assert result.returncode == 0, label
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", "utf-8", newline="\n")
manifest = subprocess.check_output(["git", "show", SHA + ":manifest.json"])
freeze = F / "b207-review-freeze.json"
assert not freeze.exists()
freeze.write_text(json.dumps({
    "snapshot": SHA, "baseCommit": "b9228b49c381aa1ddbd9478e49e4d9996cbe5420",
    "contentVersion": json.loads(manifest)["contentVersion"],
    "manifestSha256": hashlib.sha256(manifest).hexdigest(),
    "publication": "pending independent reviews", "checks": results,
}, indent=2) + "\n", "utf-8", newline="\n")
