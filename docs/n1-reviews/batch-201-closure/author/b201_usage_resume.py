"""Resume source lookup with the observed canonical heading for the 404 alias."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_pages.py").read_text("utf-8")
source = source.replace("b198", "b201").replace("B198", "B201")
start, end = source.index("forms = "), source.index("records = []")
source = source[:start] + (
    'forms = ["高騰", "沸騰", "骨髄", "真髄", "魂", "霊魂", "麗しい", "麗らか", "麻", "麻酔"]\n'
) + source[end:]
old = '    url = "https://kotobank.jp/word/" + urllib.parse.quote(form)'
assert source.count(old) == 1
source = source.replace(old, '''    url = ("https://kotobank.jp/word/%E7%A5%9E%E9%AB%84-537981"
           if form == "真髄" else "https://kotobank.jp/word/" + urllib.parse.quote(form))
    print(json.dumps({"lookup": form, "url": url}, ensure_ascii=False), flush=True)''')
exec(compile(source, "B201 canonical-headed lexical capture", "exec"))
