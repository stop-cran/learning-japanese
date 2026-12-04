"""Recheck the same 41-article roster at the corrected content version."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b197_readability.py").read_text("utf-8")
needle = 'rows = []'
assert source.count(needle) == 1
source = source.replace(needle, '''inventory["contentVersion"] = json.loads((root / "manifest.json").read_bytes())["contentVersion"]
rows = []''')
exec(compile(source, str(files / "b197-review-readability-effective.py"), "exec"))
