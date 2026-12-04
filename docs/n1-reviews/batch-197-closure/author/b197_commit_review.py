"""Checkpoint the exact reviewed-correction delta locally, never push."""
import hashlib
import json
import subprocess
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
record = json.loads((files / "b197-review-integration.json").read_bytes())
git = lambda *args: subprocess.check_output(["git", *args])
assert git("rev-parse", "HEAD").decode().strip() == record["initialSnapshot"]
assert not git("diff", "--cached", "--name-only").strip()
expected = {r["article"] for r in record["articles"]} | set(record["changedSourceFiles"]) | {"manifest.json"}
actual = set(git("diff", "--name-only", "-z").decode().rstrip("\0").split("\0"))
assert actual == expected, (actual - expected, expected - actual)
for row in record["articles"]:
    assert hashlib.sha256((root / row["article"]).read_bytes()).hexdigest() == row["afterSha256"]
paths = sorted(expected)
subprocess.run(["git", "-c", "core.autocrlf=false", "add", "--", *paths], check=True)
for path in paths:
    assert git("show", ":" + path) == (root / path).read_bytes(), path
subprocess.run(["git", "diff", "--cached", "--check"], check=True)
subprocess.run([
    "git", "-c", "user.name=stop-cran", "-c", "user.email=stop-cran@list.ru",
    "-c", "user.signingkey=D4C9A275A218AF747B787AFA9D94B9D311BD26A7",
    "-c", "commit.gpgsign=true", "commit",
    "-m", "Reconcile N1 B197 review findings",
    "-m", "Keep source-only readings explicit, remove nine direct quiz ambiguities, and clarify the general-error example. Preserve the initial blind snapshot and reports; independent confirmations and publication remain pending.",
    "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>",
], check=True)
head = git("rev-parse", "HEAD").decode().strip()
verification = git("log", "-1", "--format=%G? %GK %ce").decode().strip()
assert verification == "G 9D94B9D311BD26A7 stop-cran@list.ru", verification
assert not git("status", "--porcelain").strip()
out = files / ("b197-review-commit-" + head[:12] + ".json")
assert not out.exists(), out
out.write_text(json.dumps({
    "snapshot": head, "parent": record["initialSnapshot"], "files": paths,
    "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "localSignature": verification, "status": "local only; confirmation and publication pending",
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"snapshot": head, "files": len(paths), "signature": verification}, ensure_ascii=False))
