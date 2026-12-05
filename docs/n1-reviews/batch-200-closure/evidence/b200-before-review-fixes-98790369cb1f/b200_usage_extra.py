"""Capture remaining support-word usage entries without replacing earlier captures."""
from pathlib import Path

source = (Path(__file__).parent / "b198_pages.py").read_text("utf-8")
source = source.replace("b198", "b200").replace("B198", "B200")
source = source.replace('/ "usage"', '/ "usage-extra"')
start, end = source.index("forms = "), source.index("records = []")
source = source[:start] + (
    'forms = ["韻", "頻繁", "飢餓", "駆使", "駆ける", "騎士", "騎手"]\n'
) + source[end:]
exec(compile(source, "B200 remaining private usage capture", "exec"))
