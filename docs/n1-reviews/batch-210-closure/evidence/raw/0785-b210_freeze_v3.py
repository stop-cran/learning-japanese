"""Bind the integrated signed candidate to its raw checks and archive evidence."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
HEAD = "8e681945b0c762b3504be9428eb998f1834bc587"
BASE = "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args])


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


assert git("rev-parse", "HEAD").decode().strip() == HEAD
assert not git("status", "--porcelain").strip()
assert git("rev-parse", "HEAD^2").decode().strip() == BASE
manifest_raw = git("show", HEAD + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "8a2225bdb5d1b89f"
out = F / "b210-freeze-gates-v3"
out.mkdir(exist_ok=False)
bindings = {}
for name in git("diff", "--name-only", "-z", BASE, HEAD).decode().split("\0"):
    if not name:
        continue
    raw = git("show", HEAD + ":" + name)
    bindings[name] = {"sha256": sha(raw), "bytes": len(raw)}
assert len(bindings) == 33
save(F / "b210-candidate-bindings-v3.json", {
    "snapshot": HEAD, "baseCommit": BASE, "bindings": bindings,
    "scope": "All 33 exact Git blobs differing from the integrated upstream; not an initial staging receipt.",
})
signature_lines = git("log", "--format=%H %G? %GK %ce", BASE + ".." + HEAD).decode().splitlines()
assert len(signature_lines) == 3
for line in signature_lines:
    commit, status, key, email = line.split()
    assert status == "G" and key == "9D94B9D311BD26A7" and email == "stop-cran@list.ru"
checks = {}
py = [sys.executable, "-B", "-X", "utf8"]
for name, command in (
    ("audit", py + [str(ROOT / "tools" / "audit_n1_batch.py"), "--batch", "210"]),
    ("packages", py + [str(ROOT / "tools" / "content_packages.py"), "check", "--commit", HEAD]),
):
    result = subprocess.run(command, capture_output=True, timeout=600)
    raw = result.stdout + result.stderr
    (out / (name + ".txt")).write_bytes(raw)
    checks[name] = {"command": command, "exitCode": result.returncode, "sha256": sha(raw)}
    assert result.returncode == 0, raw.decode("utf-8")
archive = json.loads((F / ("b210-manifest-" + HEAD[:12] + ".json")).read_bytes())
assert archive["snapshot"] == HEAD and archive["manifestSha256"] == sha(manifest_raw)
assert archive["verifiedRuntimeHashes"] == 11388
test_file = F / "b210-integrated-v3-unittest.txt"
test_text = test_file.read_text("utf-8-sig")
assert "Ran 526 tests in 111.063s" in test_text and "\nOK\n" in test_text
readability = json.loads((F / "b210-author-checks-v3" / "results.json").read_bytes())
assert readability["contentVersion"] == manifest["contentVersion"]
assert {k for k, row in readability["results"].items() if row["exitCode"]} == {
    "readability-02", "readability-13"}
legacy = json.loads((F / "b210-gates-integrated-v3" / "results.json").read_bytes())
assert {k for k, code in legacy.items() if code} == {"lint"}
save(out / "results.json", checks)
save(F / "b210-review-freeze-v3.json", {
    "snapshot": HEAD, "baseCommit": BASE,
    "selectionBase": "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873",
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "candidateBindings": 33, "localSignatureLines": signature_lines,
    "exactArchiveEvidence": archive,
    "checks": checks,
    "tests": {"command": "python -B -X utf8 -m unittest discover -s tools -p test_*.py",
              "count": 526, "seconds": 111.063, "result": "OK",
              "outputSha256": sha(test_file.read_bytes()),
              "limits": "Earlier completed run on this same unchanged signed tree, not re-executed by this freeze script."},
    "nonzeroEvidence": {
        "legacyLint": "15 errors, 35 warnings; obsolete structure allowlist and inherited reading rows, not a clean lint result.",
        "readability": "Unchanged baseline 'simply' in kanji/押.md and words/押す.md; both whole-file runs remain nonzero.",
    },
    "publication": "Pending expanded independent review; no public CI, served download or publication claim.",
})
print(json.dumps({"snapshot": HEAD, "runtimeHashes": 11388, "candidateBlobs": 33,
                  "signatures": 3, "tests": 526, "publication": "pending"}))
