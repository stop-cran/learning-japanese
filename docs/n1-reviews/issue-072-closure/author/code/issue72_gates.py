"""Record the existing CI gates against the exact reviewed maintenance candidate."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

f = Path(__file__).parent
revision = "3beafeb0a4cec1329794c5465416943a75e44b9a"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == revision
out = f / ("issue72-gates-" + revision[:12])
out.mkdir(exist_ok=False)
py = [sys.executable, "-B", "-X", "utf8"]
commands = [
    ("unit-tests", py + ["-m", "unittest", "discover", "-s", "tools", "-p", "test_*.py"]),
    ("validate", py + ["tools\\validate.py"]),
    ("budget", py + ["tools\\check_content_budget.py"]),
    ("grammar", py + ["tools\\grammar_vocabulary.py", "check"]),
    ("manifest", py + ["tools\\build_manifest.py"]),
    ("manifest-unchanged", ["git", "-c", "core.autocrlf=false", "diff", "--exit-code", "--", "manifest.json"]),
    ("packages", py + ["tools\\content_packages.py", "check", "--commit", revision,
                      "--repository", "stop-cran/learning-japanese"]),
]
records = []
for name, command in commands:
    completed = subprocess.run(command, capture_output=True)
    log = completed.stdout + b"\nSTDERR:\n" + completed.stderr
    (out / (name + ".txt")).write_bytes(log)
    records.append(dict(name=name, command=command, exitCode=completed.returncode,
                        outputSha256=hashlib.sha256(log).hexdigest()))
    (out / "results.json").write_text(json.dumps(dict(snapshot=revision, gates=records), indent=2) + "\n", "utf-8")
    print(name, completed.returncode, flush=True)
assert all(row["exitCode"] == 0 for row in records), records
