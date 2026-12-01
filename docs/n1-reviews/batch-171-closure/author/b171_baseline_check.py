"""Separate B171 lint from two pre-existing reused-card reading omissions."""
import json
import subprocess
from pathlib import Path

import n1_batch_tool as tool
import n1lib

root = Path.cwd()
ledger = json.loads((root / "docs/n1-sources/batch-171-progress.json").read_bytes())
kc, wc = n1lib.load_cards()
idx = n1lib.source_index()
titles = {fm["title"].strip().lower(): ch for ch, (fm, _) in kc.items()}
expected = {
    "曲": "metadata reading くま has no Readings row",
    "警": "metadata reading いまし.める has no Readings row",
}
for ref in (ledger["baseCommit"], "working-tree"):
    cards = dict(kc)
    if ref != "working-tree":
        for ch in expected:
            data = subprocess.check_output(["git", "show", f"{ref}:kanji/{ch}.md"])
            cards[ch] = n1lib.parse(data.decode("utf-8").replace("\r\n", "\n"))
    report = tool.Report()
    for ch in expected:
        tool.lint_kanji(report, ch, idx, cards, wc, titles, strict=False)
    assert sorted(report.errors) == sorted(
        f"kanji/{ch}.md: {message}" for ch, message in expected.items()
    ), report.errors
    print(ref)
    for error in report.errors:
        print("ERROR", error)

report = tool.Report()
for ch in ledger["membership"]:
    tool.lint_kanji(report, ch, idx, kc, wc, titles)
for row in ledger["supportMappings"]:
    if row["newArticle"]:
        tool.lint_word(report, Path(row["article"]).stem, kc, wc)
for error in report.errors:
    print("ERROR", error)
for warning in report.warnings:
    print("WARN", warning)
print(f"New B171 articles: {len(report.errors)} error(s), {len(report.warnings)} warning(s)")
assert not report.errors, report.errors
