"""Retain readability diagnostics for the actual learner-visible B191 scope."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

root = Path.cwd()
files = Path(__file__).parent
label = sys.argv[1]
assert label.replace("-", "").isalnum()
out = files / f"b191-document-checks-{label}"
out.mkdir(exist_ok=False)
checker = Path(r"C:\Users\romanko\AppData\Local\agency\plugins\sessions\agency-plugin-YsUgkZW5nNIftaqc.p20832\root-1\ada-katana\lib\ada_readability.py")
ledger = json.loads((root / "docs" / "n1-sources" / "batch-191-progress.json").read_bytes())
paths = {f"kanji/{ch}.md" for ch in ledger["membership"]}
paths.update(row["article"] for row in ledger["supportMappings"])
paths.update(row["article"] for row in ledger["changedReusedPassages"])
rows = []
for name in sorted(paths):
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(checker),
                             "lint", "--file", str(root / name), "--kind", "doc"],
                            capture_output=True)
    assert result.returncode in (0, 1), (name, result.stderr)
    rows.append({"article": name, "rawSha256": hashlib.sha256((root / name).read_bytes()).hexdigest(),
                 "exitCode": result.returncode, "output": result.stdout.decode("utf-8"),
                 "stderr": result.stderr.decode("utf-8")})
(out / "results.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"articles": len(rows), "passing": sum(row["exitCode"] == 0 for row in rows),
                  "failures": [row for row in rows if row["exitCode"] != 0]}, ensure_ascii=False))
