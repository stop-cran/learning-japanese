"""Preserve initial B187 evidence before any review correction."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b186_capture_initial_proofs.py").read_text("utf-8")
source = source.replace("b186", "b187").replace("B186", "B187")
before = '    f"b187-reading-regressions-{snapshot[:12]}-{manifest[\'contentVersion\']}.json",\n'
assert source.count(before) == 1
source = source.replace(before, "")
before = '"b187_option_dossier.py", "b187_reading_regressions.py", "b187_native.py",'
assert source.count(before) == 1
source = source.replace(before, '"b187_option_dossier.py", "b187_native_sources.py",')
exec(compile(source, str(files / "b187-capture-initial-effective.py"), "exec"))
