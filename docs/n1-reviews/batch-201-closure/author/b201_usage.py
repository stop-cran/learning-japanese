"""Capture relevant public lexical entries privately for actual heading/sense inspection."""
from pathlib import Path

source = (Path(__file__).parent / "b198_pages.py").read_text("utf-8")
source = source.replace("b198", "b201").replace("B198", "B201")
start, end = source.index("forms = "), source.index("records = []")
source = source[:start] + (
    'forms = ["高騰", "沸騰", "骨髄", "真髄", "魂", "霊魂", "麗しい", "麗らか", "麻", "麻酔", "麻婆"]\n'
) + source[end:]
exec(compile(source, "B201 private lexical usage capture", "exec"))
