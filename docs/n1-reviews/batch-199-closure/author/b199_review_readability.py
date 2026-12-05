"""Keep the whole-file diagnostic separate from the corrected passages."""
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root, F = Path.cwd(), Path(__file__).parent
checker, mode = Path(sys.argv[1]), sys.argv[2]
if mode == "raw":
    source = (F / "b197_readability.py").read_text("utf-8").replace("b197", "b199-review")
    exec(compile(source, str(F / "b199-review-readability-effective.py"), "exec"))
elif mode == "reconcile":
    version = json.loads((root / "manifest.json").read_bytes())["contentVersion"]
    raw_path = F / f"b199-review-readability-{version}.json"
    raw = json.loads(raw_path.read_bytes())
    failed = [row for row in raw["articles"] if row["exit"]]
    assert len(raw["articles"]) == 38
    assert len(failed) == 1 and failed[0]["article"] == "kanji/審.md", failed
    ledger = json.loads((root / "docs/n1-sources/batch-199-progress.json").read_bytes())
    name = failed[0]["article"]
    before = subprocess.check_output(["git", "show", ledger["baseCommit"] + ":" + name])
    after = (root / name).read_bytes()
    delta = list(difflib.unified_diff(
        before.decode().replace("\r\n", "\n").splitlines(True),
        after.decode().replace("\r\n", "\n").splitlines(True),
        fromfile="base/" + name, tofile="corrected/" + name))
    removed = [line[1:] for line in delta if line.startswith("-") and not line.startswith("---")]
    added = [line[1:] for line in delta if line.startswith("+") and not line.startswith("+++")]
    assert removed == ['- The other kanji in the common word is [判](判.md), "judge; seal," in 審判.\n']
    assert len(added) == 2 and "陪審" in added[0] and "陪審" in added[1], added
    out = F / f"b199-review-readability-reconciliation-{version}"
    out.mkdir(exist_ok=False)
    baseline, changes = out / "baseline-shin.txt", out / "changed-passages.txt"
    baseline.write_bytes(before)
    changes.write_text("".join(added), "utf-8", newline="\n")
    results = {}
    for label, path in (("baseline", baseline), ("changedPassages", changes)):
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(checker), "lint", "--kind", "doc",
             "--file", str(path)], capture_output=True, text=True, encoding="utf-8")
        results[label] = {"exit": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}
    assert results["baseline"]["exit"] == 1
    assert "FAIL  filler        in order to" in results["baseline"]["stdout"]
    assert "FAIL  filler        in order to" in failed[0]["stdout"]
    assert results["changedPassages"]["exit"] == 0
    record = {
        "baseCommit": ledger["baseCommit"], "contentVersion": version,
        "rawReceiptSha256": hashlib.sha256(raw_path.read_bytes()).hexdigest(),
        "newArticlePasses": 25, "wholeArticlePasses": 37,
        "unchangedWholeArticleFailure": failed[0],
        "baseSha256": hashlib.sha256(before).hexdigest(),
        "currentSha256": hashlib.sha256(after).hexdigest(),
        "diff": "".join(delta), "checks": results,
        "limits": "The whole-file 審 result remains a failure. The exact base reproduces it; both new passages separately pass. No baseline rewrite, silent waiver or native-device claim.",
    }
    (out / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
    print(json.dumps({"wholeArticlePasses": 37, "newArticlePasses": 25,
                      "unchangedFailure": name, "changedPassagesPass": True}))
else:
    raise ValueError(mode)
