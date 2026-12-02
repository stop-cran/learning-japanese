"""Use the retained proof adapters with the corrected B185 word membership."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_proofs.py").read_text("utf-8")
assert source.count('("竜", "粘土", "名簿")') == 1
source = source.replace('("竜", "粘土", "名簿")', '("恐竜", "粘土", "名簿")')
needle = 'exec(compile(source, str(files / "b185-proofs-adapter.py"), "exec"))'
assert source.count(needle) == 1
source = source.replace(needle, '''
source = source.replace('"eighteen new words"', '"seventeen new words"')
exec(compile(source, str(files / "b185-corrected-proofs-adapter.py"), "exec"))
''')
exec(compile(source, str(files / "b185-corrected-proofs-effective.py"), "exec"))
