"""Bind retained B188 proofs to current selectors and three exact alternate mappings."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_proofs.py").read_text("utf-8")
source = source.replace("b187", "b188").replace("B187", "B188").replace("batch-187", "batch-188")
source = source.replace('"batch": 187', '"batch": 188')
before = '("翁", "肝", "選択肢")'
assert source.count(before) == 1
source = source.replace(before, '("肺", "大胆", "胞子")')
source = source.replace('"== 68"', '"== 66"').replace('"all 68"', '"all 66"')
before = '''    "耐": ("たえる", "耐える", "た.える"),
    "聴": ("聞く", "聴く", "き.く"),'''
assert source.count(before) == 1
source = source.replace(before, '''    "胆": ("肝", "胆", "きも"),
    "脅": ("おどかす", "脅かす", "おど.かす"),
    "脚": ("足", "脚", "あし"),''')
exec(compile(source, str(files / "b188-proofs-adapter.py"), "exec"))
