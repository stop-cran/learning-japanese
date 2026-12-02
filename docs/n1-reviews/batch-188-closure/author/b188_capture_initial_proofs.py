"""Preserve the exact initial B188 evidence before review-driven changes."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_capture_initial_proofs.py").read_text("utf-8")
source = source.replace("b187", "b188").replace("B187", "B188")
needle = 'exec(compile(source, str(files / "b188-capture-initial-effective.py"), "exec"))'
assert source.count(needle) == 1
source = source.replace(needle, '''
source = source.replace('"b188-meaning-label-dossier.json", "b188-native-source.json",',
    '"b188-meaning-label-dossier.json", "b188-native-source.json", '
    '"b188-reading-reconciliation.json", "b188-reading-reconciliation-prefreeze.json", '
    '"b188_reading_reconciliation.py",')
''' + needle)
exec(compile(source, str(files / "b188-capture-initial-adapter.py"), "exec"))
