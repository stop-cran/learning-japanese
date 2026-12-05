"""Record bounded readability checks over exact committed teaching and contract text."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F = Path(__file__).parent
REV = "1a6dd734e8ab53a38d227ee36e80af6098bbb155"
checker = Path(sys.argv[1])
out = F / ("issue73-supported-readability-" + REV[:12])
out.mkdir(exist_ok=False)
records = []
for name in ("words/搾る.md", "words/絞る.md", "docs/content-format.md"):
    raw = subprocess.check_output(["git", "show", REV + ":" + name])
    text = raw.decode("utf-8")
    scope = "complete article"
    if name.startswith("docs/"):
        text = text[text.index("### Typing-only spelling hints"):text.index("### Named scene catalogs")]
        scope = "complete new Typing-only spelling hints section"
    target = out / (Path(name).stem + ".txt")
    target.write_text(text, "utf-8", newline="\n")
    command = [sys.executable, "-B", str(checker), "lint", "--file", str(target), "--kind", "doc"]
    run = subprocess.run(command, capture_output=True)
    log = run.stdout + b"\nSTDERR:\n" + run.stderr
    log_path = target.with_suffix(".log")
    log_path.write_bytes(log)
    records.append(dict(path=name, scope=scope, sourceSha256=hashlib.sha256(raw).hexdigest(),
                        checkedSha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                        checkerSha256=hashlib.sha256(checker.read_bytes()).hexdigest(),
                        exitCode=run.returncode, log=log_path.name,
                        outputSha256=hashlib.sha256(log).hexdigest()))
    print(name, run.returncode, log.decode("utf-8").strip(), flush=True)
(out / "results.json").write_text(json.dumps(dict(snapshot=REV, checks=records), ensure_ascii=False, indent=2) + "\n", "utf-8")
assert all(row["exitCode"] == 0 for row in records)
