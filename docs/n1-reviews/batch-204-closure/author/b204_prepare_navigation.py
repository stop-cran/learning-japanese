"""Rebind three navigation/citation edits without replacing earlier receipts."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_prepare_v3.py").read_text("utf-8")
before = "changes = {\n"
assert source.count(before) == 1
source = source.replace(
    before,
    before + '''    '"preparation-receipt.json"': '"preparation-navigation-receipt.json"',\n''',
)
assert source.count('"b204-prepare-v3-effective.py"') == 1
source = source.replace('"b204-prepare-v3-effective.py"', '"b204-prepare-navigation-effective.py"')
exec(compile(source, str(F / "b204-prepare-navigation-adapter.py"), "exec"),
     {"__file__": str(F / "b204_prepare_v3.py")})
