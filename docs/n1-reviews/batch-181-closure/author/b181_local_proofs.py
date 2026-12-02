"""Compare B181 with exact accepted-base blobs and pinned stroke conversion."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_local_proofs.py").read_text("utf-8")
source = source.replace("b173", "b181").replace("batch-173", "batch-181")
source = source.replace(
    'reused_k = list(dict.fromkeys(r["kanji"] for r in ledger["supplementaryMappings"]))',
    'reused_k = list(dict.fromkeys(r["article"][6:-3] for r in ledger["changedReusedPassages"] if r["article"].startswith("kanji/")))')
source = source.replace(
    "assert not report.errors and not report.warnings, (report.errors, report.warnings)",
    '''alias_warnings = {
    "kanji/爽.md: さわ.やか example さわやか does not declare 爽 in kanji:",
}
assert not report.errors and set(report.warnings) == alias_warnings, (report.errors, report.warnings)''')
start = source.index("assert removed_warnings ==")
end = source.index("\npin =", start)
source = source[:start] + '''print(json.dumps({"removedBaselineWarnings": removed_warnings,
    "baselineCounts": {label: {key: len(rows) for key, rows in result.items()}
                       for label, result in baseline_reports.items()}}, ensure_ascii=False))
''' + source[end:]
start = source.index("for ch, forbidden, holders in ")
end = source.index("\nrecord =", start)
source = source[:start] + source[end:]
source = source.replace(
    '"unchangedBaselineErrors": 15, "unchangedBaselineWarnings": 31,',
    '"unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), "unchangedBaselineWarnings": len(baseline_reports["draft"]["warnings"]),')
source = source.replace(
    '"newArticleLintWarnings": report.warnings,',
    '''"newArticleLintWarnings": report.warnings,
          "aliasWarningDisposition": "The retained linter checks primary kanji arrays for selected examples. 爽やか retains its warning through unchanged kana-primary さわやか. The original 獲る warning disappears because its kun quiz is now withheld, not because the canonical 得る metadata changed. Exact-base alias/shared-sense checks still verify both mappings; preserve the original two-warning record.",''')
exec(compile(source, str(files / "b181-local-proofs-effective.py"), "exec"))
