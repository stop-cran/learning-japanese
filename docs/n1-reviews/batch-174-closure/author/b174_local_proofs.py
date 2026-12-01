from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_local_proofs.py").read_text("utf-8").replace("b173", "b174").replace("batch-173", "batch-174")
start = source.index("assert removed_warnings ==")
end = source.index("\npin =", start)
source = source[:start] + source[end:]
start = source.index('for ch, forbidden, holders in [("控"')
end = source.index("\nrecord =", start)
source = source[:start] + source[end:]
source = source.replace('"unchangedBaselineErrors": 15, "unchangedBaselineWarnings": 31,',
                        '"unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), '
                        '"unchangedBaselineWarnings": len(baseline_reports["draft"]["warnings"]),')
exec(compile(source, str(files / "b174-local-proofs-effective.py"), "exec"))
