"""Reproduce the failed check pipeline and protect the sealed B202 inputs."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

F = Path(__file__).parent
OUT = F / "b202-confirm-check-recovery"
OUT.mkdir(exist_ok=True)
sha = lambda raw: hashlib.sha256(raw).hexdigest()

original = F / "b202-meaning-regressions.json"
before = original.read_bytes()
assert sha(before) == "6a07977584d6fc69306a5b035f7254d775ef3f1f9f43f31bfb80ddc349b2eddf"
saved = OUT / "misrouted-3847.json"
if saved.exists():
    assert saved.read_bytes() == before
else:
    saved.write_bytes(before)

sealed = {}
for folder in ("b202-packet-92667b1f6e4b", "b202-mechanical-92667b1f6e4b",
               "b202-confirm-02e92033219e"):
    for path in (F / folder).iterdir():
        if path.is_file():
            sealed[path] = sha(path.read_bytes())

results = {}
for kind in ("word-meaning", "word-reading"):
    command = [sys.executable, "-B", "-X", "utf8", str(F / "b171_legacy_check.py"),
               str(F / "b202_confirm_checks.py"), kind]
    run = subprocess.run(command, capture_output=True)
    (OUT / (kind + "-stdout.txt")).write_bytes(run.stdout)
    (OUT / (kind + "-stderr.txt")).write_bytes(run.stderr)
    assert original.read_bytes() == before, "Initial proof name was overwritten again"
    assert all(sha(path.read_bytes()) == digest for path, digest in sealed.items())
    assert run.returncode == 0, (kind, run.stderr.decode("utf-8", errors="replace"))
    print(run.stdout.decode("utf-8").strip(), flush=True)
    results[kind] = {"exitCode": run.returncode, "stdoutSha256": sha(run.stdout),
                     "stderrSha256": sha(run.stderr)}

meaning = json.loads((F / "b202-confirm-meaning-regressions.json").read_bytes())
reading = json.loads((F / "b202-confirm-word-reading-proof.json").read_bytes())
assert len(meaning["pairs"]) == 30 and len(meaning["partialPoolChecks"]) == 60
record = {
    "snapshot": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "priorFailureShell": "3847",
    "cause": "Bare b202 replacement targets in nested generators escaped the hyphen-prefix rewrite.",
    "preservedMisroutedOutputSha256": sha(before),
    "initialRawProofStillNeedsRecovery": True,
    "frozenPacketFilesVerifiedUnchanged": len(sealed),
    "results": results,
    "outputSha256": {
        name: sha((F / name).read_bytes())
        for name in ("b202-confirm-meaning-regressions.json", "b202-confirm-word-reading-proof.json")
    },
    "limits": "Successful rerun does not restore the overwritten original raw file. Its frozen packet remains intact.",
}
(OUT / "regression.json").write_text(json.dumps(record, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"pipeline": "PASS", "frozenFilesUnchanged": len(sealed), "pairs": 30}))
