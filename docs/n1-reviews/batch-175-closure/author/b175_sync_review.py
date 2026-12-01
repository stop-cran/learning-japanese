"""Record bounded review corrections against the unchanged publication base."""
import difflib
import hashlib
import json
import subprocess
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
ledger_path = root / "docs/n1-sources/batch-175-progress.json"
ledger = json.loads(ledger_path.read_bytes())
initial = json.loads((files / "b175-panel-state.json").read_bytes())["snapshot"]
assert not ledger["runtimePublished"]
reused = list(dict.fromkeys(row["article"] for row in ledger["changedReusedPassages"]))
assert len(reused) == 15
replacements = []
for name in reused:
    old = subprocess.check_output(["git", "show", ledger["baseCommit"] + ":" + name]).decode("utf-8").replace("\r\n", "\n")
    new = (root / name).read_text("utf-8")
    old_lines, new_lines = old.splitlines(keepends=True), new.splitlines(keepends=True)
    for tag, a, b, c, d in difflib.SequenceMatcher(None, old_lines, new_lines).get_opcodes():
        if tag == "equal":
            continue
        if tag == "insert":
            assert a > 0
            a, c = a - 1, c - 1
        before, after = "".join(old_lines[a:b]), "".join(new_lines[c:d])
        assert old.count(before) == 1, name
        replacements.append({"article": name, "before": before, "after": after})
ledger["changedReusedPassages"] = replacements

for row in ledger["wordQuizAudit"]["directExclusions"]:
    meta = yaml.safe_load((root / "words" / (row["word"] + ".md")).read_text("utf-8").split("---", 2)[1])
    row["exclude"] = meta.get("quiz_exclusions", [])
folder = files / "b175-evidence" / "review-comparisons"
selection = json.loads((folder / "selection.json").read_bytes())
assert len(selection["entryIds"]) == 110
for source, target in (("selection.json", "batch-175-jmdict-selection.json"),
                       ("families.xml", "batch-175-jmdict.xml")):
    (root / "docs/n1-sources" / target).write_bytes((folder / source).read_bytes())
checks = ledger["sources"]["dictionaryChecks"]
if "All 107 complete packet families" in checks:
    checks = checks.replace("All 107 complete packet families", "All 110 complete packet families")
    checks += " Three complete 時 families were then extracted and read for the review-raised occasion comparison."
assert "All 110 complete packet families" in checks
ledger["sources"]["dictionaryChecks"] = checks
ledger["status"] = "review corrections; confirmations pending"
ledger["initialSnapshot"] = initial
ledger["authorChecks"]["initialSnapshotLimit"] = (
    "Initial review snapshot " + initial
    + "; current corrections require confirmation and are not published.")
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

external_path = root / "docs/n1-sources/batch-175-external-evidence.json"
external = json.loads(external_path.read_bytes())
if "110 complete families" not in external["limits"][1]:
    external["limits"][1] += " Three review-raised 時 families were subsequently read in full: 110 complete families."
external_path.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

formatting = []
for name in ("docs/n1-authoring-notes.md", "kanji/結.md", "tools/audit_n1_batch.py"):
    base = subprocess.check_output(["git", "show", ledger["baseCommit"] + ":" + name])
    assert base.count(b"\r\n") == base.count(b"\n") and b"\n" in base
    path = root / name
    normalized = path.read_bytes().replace(b"\r\n", b"\n")
    initial_bytes = subprocess.check_output(["git", "show", initial + ":" + name])
    assert normalized == initial_bytes.replace(b"\r\n", b"\n"), name
    path.write_bytes(normalized.replace(b"\n", b"\r\n"))
    formatting.append({"path": name, "baselineCRLFRestored": True,
                       "normalizedContentUnchangedFromInitial": True,
                       "normalizedSha256": hashlib.sha256(normalized).hexdigest()})
(files / "b175-formatting-proof.json").write_text(json.dumps({
    "initialSnapshot": initial,
    "files": formatting,
    "reason": "Restore inherited line endings to avoid unrelated whole-file churn. Publication already uses the repository's existing cr-at-eol diff check; no attributes or whitespace rules are changed.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"exactReusedPassages": len(replacements),
                  "completeFamilies": len(selection["entryIds"]),
                  "restoredBaselineEndings": len(formatting)}))
