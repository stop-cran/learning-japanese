"""Capture the additional comparisons identified while reading B208 context."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208-context-effective.py").read_text("utf-8")
start = source.index("KANJI = ")
end = source.index("\nsys.path.insert", start)
new_lists = '''KANJI = list("起新紋模譲遜恭敬風家宅舎居彰趣柄士")
WORDS = ["家紋", "柄", "優雅", "響き", "知らせ", "連絡", "リポート", "レポート"]
'''
extra_start = source.index("extra_queries = {")
extra_end = source.index("\nfor word, reading in extra_queries.items():", extra_start)
source = source[:extra_start] + "extra_queries = {}" + source[extra_end:]
source = source[:start] + new_lists + source[end:]
assert source.count('OUT = F / "b208-context"') == 1
source = source.replace('OUT = F / "b208-context"',
                        'OUT = F / "b208-context-supplement"')
effective = F / "b208-context-supplement-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
