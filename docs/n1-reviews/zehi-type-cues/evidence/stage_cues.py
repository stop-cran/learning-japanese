"""Rebase the two-line candidate onto exact accepted blobs without editing the checkout."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from check_type_cues import BASE, COORDINATOR, OUT, ROOT, git, save, sha

baseline = json.loads((OUT / "baseline.json").read_bytes())
assert baseline["content"] == BASE and baseline["parsedWords"] == 5812
assert all(row["hint"] is None for row in baseline["cases"] if row["head"] in {"ぜひ", "ぜひとも"})
assert git(ROOT, "rev-parse", "HEAD").decode().strip() == BASE
assert not git(ROOT, "status", "--porcelain")
source = COORDINATOR / "n1-zehi-type-cues-12d27487" / "n1-zehi-type-cues.patch"
patch = source.read_bytes()
assert sha(patch) == "49539138f9dc8563e503e7c93cf5174da86ed666deaa1bd43960bad5ccb47390"
assert (ROOT / "tools" / "audit_n1_batch.py").read_bytes().replace(b"\r\n", b"\n") == git(
    ROOT, "show", BASE + ":tools/audit_n1_batch.py").replace(b"\r\n", b"\n")
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import reused_changes

trial = OUT / "trial"
assert not trial.exists()
names = ("words/ぜひ.md", "words/ぜひとも.md")
checks, payloads = [], {}
with tempfile.TemporaryDirectory(dir=OUT) as temporary:
    tree = Path(temporary)
    for path in names:
        target = tree / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(git(ROOT, "show", BASE + ":" + path))
    for flags in (["--check"], []):
        subprocess.run(["git", "-c", "core.autocrlf=false", "-c", "core.eol=lf",
                        "-c", "apply.whitespace=error", "apply", "--no-index", *flags, "-"],
                       cwd=tree, input=patch, check=True)
    assert {p.relative_to(tree).as_posix() for p in tree.rglob("*.md")} == set(names)
    for path in names:
        old = git(ROOT, "show", BASE + ":" + path)
        new = (tree / path).read_bytes()
        before, after = "type: kango\n", "type: kango\ntyping_hint: hiragana\n"
        assert old.decode().count(before) == new.decode().count(after) == 1
        assert old.decode().replace(before, after) == new.decode()
        row = {
            "before": before, "after": after,
            "typingHintChange": {
                "before": None, "after": "hiragana",
                "reason": "The article teaches a kanji spelling that the real Type grader rejects. Request the existing kana headword's script without changing grading or exposing the answer.",
            },
        }
        reused_changes(old.decode(), new.decode(), [row])
        try:
            reused_changes(old.decode(), new.decode(), [{"before": before, "after": after}])
        except ValueError as error:
            assert str(error) == "Reused metadata changed outside recorded safeguards"
        else:
            raise AssertionError("Undeclared typing-hint change passed the audit")
        payloads[path] = new
        checks.append({
            "path": path, "beforeSha256": sha(old), "afterSha256": sha(new),
            "changedReusedPassages": [row], "declaredHintAccepted": True,
            "undeclaredHintRejected": "Reused metadata changed outside recorded safeguards",
        })
for path, raw in payloads.items():
    target = trial / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
(OUT / source.name).write_bytes(patch)
save("staging.json", {
    "base": BASE, "patchSha256": sha(patch), "baselineReceiptSha256": sha((OUT / "baseline.json").read_bytes()),
    "checks": checks, "runtimePublished": False,
    "scope": "Private trial only; exactly two Type hints. Positive declared and negative undeclared metadata controls; no production edit.",
})
