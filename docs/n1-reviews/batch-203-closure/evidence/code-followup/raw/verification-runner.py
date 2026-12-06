"""Verify the cue fix at both reuse and whole-batch metadata boundaries."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
REF = "fa83f731a870bb959707f7cd64e4b54c7b8a69bf"
OUT = F / "b203-audit-edge-final-checks"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
git = lambda *args: subprocess.check_output(["git", "--no-pager", *args], cwd=ROOT)
assert git("rev-parse", "HEAD").decode().strip() == REF
assert set(git("diff", "--name-only", REF).decode().splitlines()) == {
    "tools/audit_n1_batch.py", "tools/audit_n1_pilot.py",
    "tools/test_audit_n1_batch.py", "docs/n1-authoring-notes.md",
}
manifest = (ROOT / "manifest.json").read_bytes()
assert manifest == git("show", REF + ":manifest.json")
OUT.mkdir(exist_ok=False)
inputs = {name: sha((ROOT / name).read_bytes()) for name in (
    "tools/audit_n1_batch.py", "tools/audit_n1_pilot.py", "tools/validate.py",
    "tools/test_audit_n1_batch.py", "docs/n1-authoring-notes.md", "manifest.json",
)}
(OUT / "inputs.json").write_bytes(encode(inputs))
reference = OUT / "reference"
reference.mkdir()
for name in ("audit_n1_batch.py", "audit_n1_pilot.py"):
    (reference / name).write_bytes(git("show", REF + ":tools/" + name))
(reference / "test_audit_n1_batch.py").write_bytes((ROOT / "tools" / "test_audit_n1_batch.py").read_bytes())
(OUT / "reference.json").write_bytes(encode({
    "productionSnapshot": REF,
    "files": {p.name: sha(p.read_bytes()) for p in sorted(reference.iterdir())},
    "limits": "A new controlled run of the current tests against the two original production modules, not a reconstruction of an earlier test execution. Other imported repository modules are unchanged from the reference commit.",
}))
records = []


def run(label, arguments, expected=0, extra_env=None):
    command = [sys.executable, "-B", "-X", "utf8", *arguments]
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    print("Starting " + label, flush=True)
    env = {**os.environ, **(extra_env or {})}
    result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True)
    (OUT / (label + "-stdout.txt")).write_bytes(result.stdout)
    (OUT / (label + "-stderr.txt")).write_bytes(result.stderr)
    record = {
        "label": label, "command": command, "environmentOverrides": extra_env or {},
        "started": started, "completed": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "exitCode": result.returncode, "expectedExitCode": expected,
        "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    }
    (OUT / (label + "-command.json")).write_bytes(encode(record))
    records.append(record)
    stderr = result.stderr.decode("utf-8")
    if expected:
        for line in stderr.splitlines():
            if line.startswith(("FAIL:", "ERROR:", "AssertionError:", "Ran ", "FAILED")):
                print(line, flush=True)
    else:
        print((stderr or result.stdout.decode("utf-8"))[-3500:], flush=True)
    assert result.returncode == expected, label
    return result


red = run("reference-red",
          ["-m", "unittest", "discover", "-s", str(reference), "-p", "test_audit_n1_batch.py"],
          expected=1, extra_env={"PYTHONPATH": str(ROOT / "tools")})
assert b"FAILED (failures=11)" in red.stderr and b"Ran 42 tests" in red.stderr
run("targeted-green", ["-m", "unittest", "discover", "-s", "tools", "-p", "test_audit_n1_batch.py"])
run("full-suite", ["-m", "unittest", "discover", "-s", "tools", "-p", "test_*.py"])
run("validate", [str(ROOT / "tools" / "validate.py")])
run("manifest", [str(ROOT / "tools" / "build_manifest.py")])
assert (ROOT / "manifest.json").read_bytes() == manifest
audit = run("batch-audit", [str(ROOT / "tools" / "audit_n1_batch.py"), "--batch", "203"])
assert json.loads(audit.stdout)["contentVersion"] == "b088cf159de0befb"
corpus_program = r'''
from pathlib import Path
import hashlib, importlib.util, json, sys
root=Path.cwd()
sys.path.insert(0,str(root/"tools"))
from audit_n1_pilot import metadata
spec=importlib.util.spec_from_file_location("reference_pilot",sys.argv[1])
previous=importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
paths=sorted(p for folder in ("kanji","words") for p in (root/folder).glob("*.md"))
changed=[]
for path in paths:
    name=path.relative_to(root)
    before=previous.metadata(root,name)
    after=metadata(root,name)
    if before!=after:
        changed.append({"path":name.as_posix(),"changedFields":sorted(k for k in before.keys()|after.keys() if before.get(k)!=after.get(k))})
print(json.dumps({"checkedCards":len(paths),"metadataDifferences":changed,"manifestSha256":hashlib.sha256((root/"manifest.json").read_bytes()).hexdigest()}))
assert len(paths)==7828 and not changed
'''
run("metadata-corpus", ["-c", corpus_program, str(reference / "audit_n1_pilot.py")])
assert all(sha((ROOT / name).read_bytes()) == digest for name, digest in inputs.items())
(OUT / "results.json").write_bytes(encode({
    "referenceSnapshot": REF, "contentVersion": "b088cf159de0befb",
    "inputs": inputs, "commands": records,
    "runtimeManifestUnchanged": True,
    "limits": "Code/data checks, not new linguistic, native UI, device or publication acceptance. The reference run is deliberately red; the current targeted and full suites must be green.",
}))
print(json.dumps({"record": str(OUT / "results.json"), "commands": len(records),
                  "runtimeManifestUnchanged": True}), flush=True)
