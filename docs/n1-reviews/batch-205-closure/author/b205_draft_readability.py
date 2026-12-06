"""Readability evidence for private B205 drafts and exact retained baselines."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
draft = F / "b205-draft-v1"
checker, label = Path(sys.argv[1]), sys.argv[2]
out = F / ("b205-draft-readability-" + label)
out.mkdir(exist_ok=False)
base = "03ab49d3433cd84540495b3de317877f33a68f0f"
new = [f"kanji/{c}.md" for c in "叶哉啄喬嘉圭"]
new += [f"words/{w}.md" for w in ("叶える", "叶う", "快哉", "啄木", "喬木", "嘉納", "圭角")]
retained = [f"kanji/{c}.md" for c in "快木納角"]


def lint(path):
    p = subprocess.run([sys.executable, "-B", "-X", "utf8", str(checker),
                        "lint", "--kind", "doc", "--file", str(path)],
                       capture_output=True, text=True, encoding="utf-8")
    return {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "exitCode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


rows = []
for name in new + retained:
    current = lint(draft / name)
    row = {"article": name, "scope": "new" if name in new else "retained-edit",
           "current": current}
    if name in retained:
        raw = subprocess.check_output(["git", "show", base + ":" + name])
        path = out / "baseline" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        row["baseline"] = lint(path)
    rows.append(row)
    print(name, "current=" + str(current["exitCode"]),
          "baseline=" + str(row.get("baseline", {}).get("exitCode", "n/a")))
    if current["exitCode"]:
        print(current["stdout"], end="")
        print(current["stderr"], end="")
(out / "results.json").write_text(json.dumps({
    "label": label, "baseCommit": base,
    "checkerSha256": hashlib.sha256(checker.read_bytes()).hexdigest(),
    "articles": rows,
    "scope": "Full files. Retained raw failures remain explicit; only the changed passages belong to the current authoring score.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
assert all(row["current"]["exitCode"] == 0 for row in rows if row["scope"] == "new")
assert all(row["current"]["exitCode"] == row["baseline"]["exitCode"]
           for row in rows if row["scope"] == "retained-edit")
print("Thirteen new drafts pass; all retained exit codes match their exact baselines.")
