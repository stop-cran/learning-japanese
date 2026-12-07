from pathlib import Path
import json
import os
import subprocess
import sys

root = Path.cwd()
files = Path(__file__).parent
out = files / ("b210-gates-" + sys.argv[1])
out.mkdir(exist_ok=False)
ledger = json.loads((root / "docs" / "n1-sources" / "batch-210-progress.json").read_bytes())
members = ledger["membership"]
changed = list(dict.fromkeys(r["kanji"] for r in ledger["supplementaryMappings"]))
words = list(dict.fromkeys(r["article"][6:-3] for r in (ledger["supportMappings"] + ledger["supplementaryMappings"]) if r["newArticle"]))
assert len(words) == 6 and len(members) == 5
lean = root / "docs" / "n1-handoffs" / "2026-11-25" / "code" / "lean"
py = [sys.executable, "-B", "-X", "utf8"]
legacy = py + [str(files / "b171_legacy_check.py")]
ev = root / "docs" / "n1-reviews"
extra = []
for ch,row in ledger["sources"]["characterEntries"].items():
    extra += ["--extra", ch+"="+",".join(dict.fromkeys(row["readings"]+ledger["sources"]["readingSafetyAdditions"].get(ch,[])))]
reused_safety = ledger["sources"]["reusedReadingSafetyAdditions"]
for ch, readings in reused_safety.items():
    extra += ["--extra", ch+"="+",".join(readings)]
safety_members = members + list(reused_safety)
changed = list(dict.fromkeys(changed + list(reused_safety)))
(out/"supplemental-readings.json").write_text(json.dumps({
    "extraArgs":extra, "additionalInventory":ledger["sources"]["readingSafetyAdditions"],
    "reusedAdditionalInventory":reused_safety},ensure_ascii=False,indent=2),"utf-8")
steps = [
    ("audit", py + ["tools/audit_n1_batch.py", "--batch", "210"]),
    ("quiz_safety", legacy + [str(lean / "quiz_safety.py"), *members]),
    ("reading_exposure", legacy + [str(lean / "reading_exposure.py"), *extra, *safety_members]),
    ("reading_options", legacy + [str(lean / "reading_options.py"), *extra, *safety_members]),
    ("lint", legacy + [str(lean / "n1_batch_tool.py"), "lint", "--base", ledger["baseCommit"], *members]),
    ("meta_scan", legacy + [str(ev / "batch-137-closure" / "confirm-packet" / "gpt" / "evidence" / "meta_scan.py"), str(root), *members, *changed]),
    ("word_quiz", legacy + [str(ev / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"), str(root), *words]),
    ("budget", py + ["tools/check_content_budget.py"]),
    ("grammar", py + ["tools/grammar_vocabulary.py", "check"]),
]
only = set(os.environ.get("ONLY", "").split())
results = {}
for name, command in steps:
    if only and name not in only:
        continue
    with (out / (name + ".txt")).open("wb") as stream:
        proc = subprocess.run(command, cwd=root, stdout=stream, stderr=subprocess.STDOUT,
                              env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"})
    results[name] = proc.returncode
    lines = (out / (name + ".txt")).read_text("utf-8").splitlines()
    print(f"{name}: exit={proc.returncode}", flush=True)
    if name == "word_quiz":
        print("\n".join(line for line in lines if "problem" in line.lower()), flush=True)
    else:
        print("\n".join(lines[-5:]), flush=True)
(out / "results.json").write_text(json.dumps(results, indent=2) + "\n", "utf-8")
sys.exit(1 if any(results.values()) else 0)
