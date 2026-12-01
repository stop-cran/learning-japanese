"""Recheck B179's reviewed tree and delivered membership against live main."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b179").replace("B175", "B179").replace("batch-175", "batch-179")
source = source.replace("len(paths) == 45", "len(paths) == 50")
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 808 and counts[head] == 818")
source = source.replace(
    'assert head == review and not git("status", "--porcelain").strip()',
    '''assert head == review
status = git("status", "--porcelain", "--untracked-files=all").decode().strip()
assert status in ("", "?? docs/n1-reviews/batch-179-closure/reconciliation.md"), status''')
exec(compile(source, str(files / "b179-integration-effective.py"), "exec"))
