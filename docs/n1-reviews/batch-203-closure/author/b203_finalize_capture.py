"""Add the bound Android license and fresh publication preflight to the uncommitted closure."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
closure = ROOT / "docs" / "n1-reviews" / "batch-203-closure"
load = lambda path: json.loads(path.read_bytes())
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
inventory = load(closure / "capture-inventory.json")
provenance = load(closure / "provenance.json")
assert provenance["reviewedSnapshot"] == subprocess.check_output(
    ["git", "rev-parse", "HEAD"]).decode().strip()
assert len(inventory["files"]) == 990
for name, record in inventory["files"].items():
    raw = closure.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == record["sha256"] and len(raw) == record["bytes"], name

binding = load(closure / "evidence" / "raw-current" / "051-provenance.json")
license_path = "docs/n1-reviews/issue-073-closure/integrity/native-source/android/LICENSE"
source = provenance["baseCommit"] + ":" + license_path
license_bytes = subprocess.check_output(["git", "show", source])
assert sha(license_bytes) == binding["sha256"]["android/LICENSE"]
additions = {
    "evidence/native-callers/LICENSE": license_bytes,
    "author/b203_finalize_capture.py": Path(__file__).read_bytes(),
}
preflight = F / "b203-prepublication-gates"
commands = load(preflight / "results.json")
assert commands["snapshot"] == provenance["reviewedSnapshot"]
assert [item["label"] for item in commands["commands"]] == [
    "validate", "manifest", "batch-audit", "budget"]
assert all(item["exitCode"] == 0 for item in commands["commands"])
for record in commands["commands"]:
    for kind in ("stdout", "stderr"):
        raw = (preflight / (record["label"] + "-" + kind + ".txt")).read_bytes()
        assert sha(raw) == record[kind + "Sha256"]
for path in sorted(preflight.iterdir()):
    assert path.is_file()
    additions["evidence/prepublication/" + path.name] = path.read_bytes()
additions["evidence/native-callers/license-binding.json"] = encode({
    "source": "git:" + source,
    "androidSource": binding["androidSource"],
    "license": "Apache-2.0", "sha256": sha(license_bytes),
    "derivedHarnesses": sorted(name for name in inventory["files"]
                               if name.startswith("evidence/native-harness/")),
    "notice": "The native-harness files are extracted/adapted JVM test harnesses, not unchanged Android source files. Their original source and compiled-input bindings remain in the retained reports.",
})
for name, raw in additions.items():
    assert name not in inventory["files"]
    path = closure.joinpath(*name.split("/"))
    assert not path.exists()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    inventory["files"][name] = {"sha256": sha(raw), "bytes": len(raw)}
    if name.startswith("evidence/"):
        provenance["evidence"][name] = sha(raw)
provenance["publicationPreflight"] = {
    "results": "evidence/prepublication/results.json",
    "sha256": sha(additions["evidence/prepublication/results.json"]),
    "nativeLicense": "evidence/native-callers/license-binding.json",
    "runtimeManifestUnchanged": True,
    "limits": "Fresh local mechanical gates on the uncommitted closure, not public delivery or another linguistic/visual review. Windows-local budget bytes are not substituted for CI's LF delivery receipt.",
}
payload = encode(provenance)
(closure / "provenance.json").write_bytes(payload)
inventory["files"]["provenance.json"] = {"sha256": sha(payload), "bytes": len(payload)}
(closure / "capture-inventory.json").write_bytes(encode(inventory))
secret = re.compile(rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|Bearer [A-Za-z0-9._~+/-]{25,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)")
for name, record in inventory["files"].items():
    path = closure.joinpath(*name.split("/"))
    raw = path.read_bytes()
    assert len(str(path)) < 260 and sha(raw) == record["sha256"]
    assert not secret.search(raw), "Possible sensitive value in " + name
print(json.dumps({"capturedFiles": len(inventory["files"]) + 1,
                  "originalReports": len(provenance["reports"]),
                  "licenseSha256": sha(license_bytes),
                  "freshPreflightCommands": len(commands["commands"])}))
