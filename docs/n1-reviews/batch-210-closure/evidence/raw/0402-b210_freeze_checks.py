"""Check the exact signed candidate and its exported runtime/package membership."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
BASE = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
assert subprocess.check_output(["git", "rev-parse", "HEAD^"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
assert subprocess.check_output(["git", "log", "-1", "--format=%G?"]).decode().strip() == "G"
staged = json.loads((F / "b210-staged-verification.json").read_bytes())
for name, row in staged["bindings"].items():
    raw = subprocess.check_output(["git", "show", SHA + ":" + name])
    assert hashlib.sha256(raw).hexdigest() == row["sha256"]
    assert len(raw) == row["bytes"]
manifest_source = (F / "b209_manifest_evidence.py").read_text("utf-8")
manifest_source = manifest_source.replace("B209", "B210").replace("b209", "b210")
manifest_source = manifest_source.replace("batch-209", "batch-210")
manifest_script = F / "b210_manifest_evidence.py"
assert not manifest_script.exists()
manifest_script.write_text(manifest_source, "utf-8", newline="\n")
OUT = F / "b210-freeze-gates-v1"
OUT.mkdir(exist_ok=False)
py = [sys.executable, "-B", "-X", "utf8"]
results = {}
for label, command in (
    ("archive", py + [str(manifest_script)]),
    ("audit", py + [str(ROOT / "tools" / "audit_n1_batch.py"), "--batch", "210"]),
    ("budget", py + [str(ROOT / "tools" / "check_content_budget.py")]),
    ("packages", py + [str(ROOT / "tools" / "content_packages.py"), "check", "--commit", SHA]),
):
    result = subprocess.run(command, capture_output=True, timeout=600)
    raw = result.stdout + result.stderr
    (OUT / (label + ".txt")).write_bytes(raw)
    results[label] = {"command": command, "exitCode": result.returncode,
                      "sha256": hashlib.sha256(raw).hexdigest()}
    print(label, result.returncode, raw.decode("utf-8").strip(), flush=True)
    assert result.returncode == 0, label
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", "utf-8", newline="\n")
raw = subprocess.check_output(["git", "show", SHA + ":manifest.json"])
freeze = F / "b210-review-freeze.json"
assert not freeze.exists()
freeze.write_text(json.dumps({
    "snapshot": SHA, "baseCommit": BASE, "contentVersion": json.loads(raw)["contentVersion"],
    "manifestSha256": hashlib.sha256(raw).hexdigest(), "matchingStagedBlobs": len(staged["bindings"]),
    "publication": "pending independent reviews", "checks": results,
}, indent=2) + "\n", "utf-8", newline="\n")
