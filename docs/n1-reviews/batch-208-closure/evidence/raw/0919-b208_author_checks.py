"""Bind the real readability and canonical validators to the current B208 draft."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT = Path.cwd()
F = Path(__file__).parent
VERSION = "32b499a12825a89c"
LINTER = Path(
    r"C:\Users\romanko\AppData\Local\agency\plugins\sessions"
    r"\agency-plugin-dYNBCCzNvCf0qdn8.p29100\root-1\ada-katana\lib\ada_readability.py"
)
OUT = F / "b208-author-final-checks-v1"
assert LINTER.is_file()
inventory = json.loads((F / "b208-draft-v3" / "inventory.json").read_bytes())
articles = sorted(p for p in inventory if p.endswith(".md"))
assert len(articles) == 19
manifest_before = (ROOT / "manifest.json").read_bytes()
assert json.loads(manifest_before)["contentVersion"] == VERSION
bindings = {}
for name in articles:
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    digest = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    assert digest == inventory[name]["sha256"], name
    bindings[name] = digest
OUT.mkdir(exist_ok=False)
py = [sys.executable, "-B", "-X", "utf8"]
results = {}


def run(label, command):
    result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=600)
    raw = result.stdout + result.stderr
    (OUT / (label + ".txt")).write_bytes(raw)
    results[label] = {
        "command": command,
        "exitCode": result.returncode,
        "outputSha256": hashlib.sha256(raw).hexdigest(),
    }
    print(f"{label}: exit={result.returncode}", flush=True)
    print(raw.decode("utf-8"), end="", flush=True)
    return result.returncode


for i, name in enumerate(articles):
    run(f"readability-{i:02d}", py + [str(LINTER), "lint", "--file",
                                    str(ROOT.joinpath(*name.split("/"))), "--kind", "doc"])
validation = run("validate", py + [str(ROOT / "tools" / "validate.py")])
if validation == 0:
    run("manifest", py + [str(ROOT / "tools" / "build_manifest.py")])
    assert (ROOT / "manifest.json").read_bytes() == manifest_before
record = {
    "contentVersion": VERSION,
    "manifestSha256": hashlib.sha256(manifest_before).hexdigest(),
    "articleBindings": bindings,
    "results": results,
    "limits": "Readability lint and canonical structure validation, not linguistic review or device acceptance.",
}
(OUT / "results.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
)
raise SystemExit(1 if any(r["exitCode"] for r in results.values()) else 0)
