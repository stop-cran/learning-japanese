"""Verify B177's new content and compare all touched legacy content to its exact base."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_local_proofs.py").read_text("utf-8").replace("b173", "b177").replace("batch-173", "batch-177")
needle = "assert not report.errors and not report.warnings, (report.errors, report.warnings)"
assert source.count(needle) == 1
source = source.replace(needle, '''expected_reuse_warnings = [
    "kanji/殖.md: ふ.える example 増える does not declare 殖 in kanji:",
    "kanji/殴.md: なぐ.る example なぐる does not declare 殴 in kanji:"
]
assert not report.errors and sorted(report.warnings) == sorted(expected_reuse_warnings), (report.errors, report.warnings)''')
needle = 'reused_k = list(dict.fromkeys(r["kanji"] for r in ledger["supplementaryMappings"]))'
assert source.count(needle) == 1
source = source.replace(needle, '''for mapping in ledger["supportMappings"]:
    if mapping["newArticle"]:
        continue
    word = mapping["article"][6:-3]
    assert base_w[word][0] == wc[word][0], word
    assert mapping["spelling"] in wc[word][1], word
    assert f"../kanji/{mapping['kanji']}.md" in wc[word][1], word
''' + needle)
source = source.replace(
    '"newArticleLintWarnings": report.warnings,',
    '"newArticleLintWarnings": report.warnings, "qualifiedSpellingReuseWarnings": expected_reuse_warnings, '
    '"newUnqualifiedLintWarnings": sorted(set(report.warnings) - set(expected_reuse_warnings)),')
start = source.index("assert removed_warnings == ")
end = source.index("\npin =", start)
source = source[:start] + '''assert removed_warnings == [
    "kanji/日.md: no Metadata: line", "kanji/水.md: no Metadata: line",
    "kanji/約.md: no Metadata: line", "kanji/職.md: no Metadata: line"
], removed_warnings
''' + source[end:]
start = source.index('for ch, forbidden, holders in [("控"')
end = source.index("\nrecord =", start)
source = source[:start] + source[end:]
source = source.replace(
    '"unchangedBaselineErrors": 15, "unchangedBaselineWarnings": 31,',
    '"unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), '
    '"unchangedBaselineWarnings": len(baseline_reports["draft"]["warnings"]),')
exec(compile(source, str(files / "b177-local-proofs-effective.py"), "exec"))
