"""Re-derive B185's exact candidate runtime and source accounting against main."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b185").replace("B175", "B185").replace("batch-175", "batch-185")
source = source.replace('"followup-snapshot"', '"binding-snapshot"')
source = source.replace(
    '"selectionBase": ledger["selectionBase"], "reviewedRuntimeBlobsPreserved": len(paths),',
    '"selectionBase": ledger["selectionBase"], "reviewedRuntimeBlobsPreserved": len(paths), '
    '"learnerReviewedSnapshot": (files / "b185-review-runs/followup-snapshot").read_text("ascii").strip(),')
assert source.count("len(paths) == 45") == 1
source = source.replace("len(paths) == 45", "len(paths) == 60")
assert source.count("counts[upstream] == 768 and counts[head] == 778") == 1
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 868 and counts[head] == 878")
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b185-integration-effective.py"), "exec"))
