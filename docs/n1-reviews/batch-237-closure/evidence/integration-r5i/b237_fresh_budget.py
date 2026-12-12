"""Measure the budget gate on a fresh core.autocrlf checkout of one commit: rewrite every exported file from the index.

The budget tool reads working-tree bytes, so its totals depend on checkout history. Deleting each exported tracked file and
restoring it from the index gives the bytes a fresh checkout of that commit writes. Usage: b237_fresh_budget.py <commit> <label>.
"""
import os
import subprocess
import sys
from pathlib import Path

F, R = Path(__file__).parent, Path.cwd()
commit, label = sys.argv[1:]
out = F / f"b237-{label}-budget-fresh-checkout.txt"
assert not out.exists(), out
git = lambda *a: subprocess.check_output(["git", "-c", "core.quotepath=false", *a], cwd=R)
assert git("config", "core.autocrlf").decode().strip() == "true"
assert not git("status", "--porcelain").strip()
git("checkout", "-q", "--detach", commit)
assert git("rev-parse", "HEAD").decode().strip() == commit
names = [n for n in git("ls-files", "-z", "--", ":(exclude,attr:export-ignore)").decode().split("\0") if n]
for n in names:
    os.remove(R / n)
git("checkout", "-q", "--", *[n for n in ["."]])
assert all((R / n).is_file() for n in names)
assert not git("status", "--porcelain").strip()
res = subprocess.run([sys.executable, "-X", "utf8", "-B", "tools/check_content_budget.py"], cwd=R, capture_output=True)
assert res.returncode == 0, res.stderr
text = res.stdout.decode("utf-8")
out.write_text(text, "utf-8", newline="\n")
print(commit[:12], len(names), "exported files rewritten;", text.strip().splitlines()[-1])
