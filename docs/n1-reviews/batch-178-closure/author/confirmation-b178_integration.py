"""Recheck the reviewed batch against live main before publication."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b178").replace("B175", "B178").replace("batch-175", "batch-178")
source = source.replace("len(paths) == 45", "len(paths) == 40")
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 798 and counts[head] == 808")
source = source.replace(
    'assert head == review and not git("status", "--porcelain").strip()',
    '''assert head == review
status = git("status", "--porcelain", "--untracked-files=all").decode().strip()
assert status in ("", "?? docs/n1-reviews/batch-178-closure/reconciliation.md"), status''')
exec(compile(source, str(files / "b178-integration-effective.py"), "exec"))
