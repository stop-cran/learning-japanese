"""Use the verified publication flow for B172, without changing its safeguards."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_publish.py").read_text("utf-8")
assert 'LEDGER = "docs/n1-sources/batch-171-progress.json"' in source
assert '"--batch", "171"' in source
source = source.replace("b171", "b172").replace("B171", "B172")
source = source.replace("batch-171", "batch-172").replace("batch 171", "batch 172")
source = source.replace('"--batch", "171"', '"--batch", "172"')
assert "171" not in source
exec(compile(source, str(files / "b171_publish.py"), "exec"))
