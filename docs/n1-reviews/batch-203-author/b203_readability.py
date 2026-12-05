"""Preserve current full-file lint and the exact retained-file baseline."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

root, files = Path.cwd(), Path(__file__).parent
checker, label = Path(sys.argv[1]), sys.argv[2]
ledger = json.loads((root / "docs/n1-sources/batch-203-progress.json").read_bytes())
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
retained = sorted({r["article"] for r in ledger["changedReusedPassages"]})
out = files / ("b203-readability-" + label)
out.mkdir(exist_ok=False)
assert len(new) == 9 and len(retained) == 5


def lint(path):
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(checker), "lint",
         "--kind", "doc", "--file", str(path)],
        capture_output=True, text=True, encoding="utf-8",
    )
    return {
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "exitCode": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
    }


rows = []
for name in new + retained:
    current = lint(root.joinpath(*name.split("/")))
    row = {"article": name, "scope": "new" if name in new else "retained-edit",
           "current": current}
    if name in retained:
        raw = subprocess.check_output(
            ["git", "show", ledger["baseCommit"] + ":" + name], cwd=root,
        )
        baseline = out / "baseline" / Path(name)
        baseline.parent.mkdir(parents=True, exist_ok=True)
        baseline.write_bytes(raw)
        row["baseline"] = lint(baseline)
    rows.append(row)
    print(name, "current=" + str(current["exitCode"]),
          "baseline=" + str(row.get("baseline", {}).get("exitCode", "n/a")))
    if current["exitCode"]:
        print(current["stdout"], end="")
        print(current["stderr"], end="")

record = {
    "label": label, "baseCommit": ledger["baseCommit"],
    "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "checkerSha256": hashlib.sha256(checker.read_bytes()).hexdigest(),
    "articles": rows,
    "scope": "Complete files, including metadata and citations. Retained raw failures remain visible; only changed passages belong to the authoring score.",
}
(out / "results.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n",
)
assert all(row["current"]["exitCode"] == 0 for row in rows if row["scope"] == "new")
assert all(row["current"]["exitCode"] == row["baseline"]["exitCode"]
           for row in rows if row["scope"] == "retained-edit")
print("Nine new files pass; retained-file exit codes equal the exact baseline.")
