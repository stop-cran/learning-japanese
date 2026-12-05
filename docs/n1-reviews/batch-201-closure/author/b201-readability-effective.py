"""Preserve per-article readability results for the current B201 preview."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
checker = Path(sys.argv[1])
inventory = json.loads((files / "b201-preview" / "inventory.json").read_bytes())
rows = []
for article in inventory["articles"]:
    name = article["article"]
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(checker), "lint", "--kind", "doc",
         "--file", str(root / name)],
        capture_output=True, text=True, encoding="utf-8")
    rows.append({
        "article": name, "sha256": hashlib.sha256((root / name).read_bytes()).hexdigest(),
        "exit": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
    })
record = {
    "contentVersion": inventory["contentVersion"],
    "checkerSha256": hashlib.sha256(checker.read_bytes()).hexdigest(), "articles": rows,
}
out = files / ("b201-readability-" + inventory["contentVersion"] + ".json")
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
failures = [row for row in rows if row["exit"]]
print(json.dumps({"articles": len(rows), "failures": failures}, ensure_ascii=False))
assert not failures, "Readability failures require scoped reconciliation"
