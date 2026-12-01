"""Use the unchanged-main integration checks with B176's exact accounting."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b176").replace("B175", "B176").replace("batch-175", "batch-176")
source = source.replace("len(paths) == 45", "len(paths) == 38")
source = source.replace('counts[upstream] == 768 and counts[head] == 778',
                        'counts[upstream] == 778 and counts[head] == 788')
exec(compile(source, str(files / "b176-integration-effective.py"), "exec"))
