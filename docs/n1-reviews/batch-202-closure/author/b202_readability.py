"""Retain unfiltered readability output for all ten new B202 learner files."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT, F = Path.cwd(), Path(__file__).parent
checker, label = Path(sys.argv[1]), sys.argv[2]
names = [f"kanji/{c}.md" for c in "之也亘亦亨"] + [
    f"words/{word}.md" for word in ("一之宮", "也", "にわたって", "心頭を滅却すれば火も亦涼し", "亨通")
]
out = F / f"b202-readability-{label}.json"
assert not out.exists()
rows = []
for name in names:
    path = ROOT.joinpath(*name.split("/"))
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(checker), "lint", "--kind", "doc", "--file", str(path)],
        capture_output=True, text=True, encoding="utf-8"
    )
    rows.append({"article": name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                 "exitCode": result.returncode, "stdout": result.stdout, "stderr": result.stderr})
    print(name, "exit=" + str(result.returncode))
    print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())
record = {"label": label, "checkerSha256": hashlib.sha256(checker.read_bytes()).hexdigest(),
          "articles": rows, "scope": "Unfiltered complete files, including flat metadata and source footers."}
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Failures:", sum(row["exitCode"] != 0 for row in rows))
raise SystemExit(1 if any(row["exitCode"] for row in rows) else 0)
