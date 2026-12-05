"""Record the four reviewed retained-passage corrections without weakening the audit."""
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root, F = Path.cwd(), Path(__file__).parent
sys.path.insert(0, str(root / "tools"))
from audit_n1_batch import base_file, reused_changes

initial = "a889f372d60b56792c7d8e768c6448e7d799aaf5"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == initial
path = root / "docs/n1-sources/batch-199-progress.json"
ledger = json.loads(path.read_bytes())
additions = []
for name in ("kanji/器.md", "kanji/審.md", "kanji/御.md"):
    base = base_file(root, ledger["baseCommit"], name)
    old = base_file(root, initial, name)
    new = (root / name).read_text("utf-8")
    prior = [row for row in ledger["changedReusedPassages"] if row["article"] == name]
    reused_changes(base, old, prior)
    try:
        reused_changes(base, new, prior)
    except ValueError as error:
        assert str(error) == "Reused passage exceeds recorded exact edits", error
    else:
        raise AssertionError(f"Expected the unsynchronized retained-passage guard to fail: {name}")
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    edits = []
    for kind, i, j, m, n in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if kind == "equal":
            continue
        before, after = "".join(a[i:j]), "".join(b[m:n])
        if not before:
            assert i > 0
            before, after = a[i - 1], a[i - 1] + after
        edits.append({"article": name, "before": before, "after": after})
    reused_changes(base, new, prior + edits)
    additions.extend(edits)
assert len(additions) == 4, additions
ledger["changedReusedPassages"].extend(additions)
path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

runner_path = F / "b199-review-checks/runner-inputs.json"
runner = json.loads(runner_path.read_bytes())
name = "b199-local-effective.py"
runner["isolatedFiles"][name] = hashlib.sha256((F / "b199-review-checks" / name).read_bytes()).hexdigest()
runner["adaptation"] += (
    " The retained-lint comparison explicitly permits only the resolved original "
    "'kanji/御.md: metadata reading み- has no Readings row' diagnostic; all other "
    "inherited errors and retained headers must remain equal."
)
runner_path.write_text(json.dumps(runner, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"retainedArticles": 3, "recordedExactEdits": len(additions),
                  "originalGuardReproducedAndNowSatisfied": True}))
