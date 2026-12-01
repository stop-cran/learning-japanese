"""Use the verified publication flow for B173 without relaxing its safeguards."""
from pathlib import Path
files = Path(__file__).parent
source = (files / "b171_publish.py").read_text("utf-8")
assert 'LEDGER = "docs/n1-sources/batch-171-progress.json"' in source
assert '"--batch", "171"' in source
source = source.replace("b171", "b173").replace("B171", "B173")
source = source.replace("batch-171", "batch-173").replace("batch 171", "batch 173")
source = source.replace('"--batch", "171"', '"--batch", "173"')
assert "171" not in source
exec(compile(source, str(files / "b171_publish.py"), "exec"))
