"""Render B178 once, keeping the accepted base and every reused identity intact."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_render.py").read_text("utf-8")
source = source.replace("b172", "b178").replace("B172", "B178").replace('"172"', '"178"').replace("batch-172", "batch-178")
source = source.replace('EVIDENCE / "expanded"', 'EVIDENCE / "final"')


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


start = source.index("COMPARISONS = {")
end = source.index("sys.path.insert", start)
source = source[:start] + """COMPARISONS = {
    "安全": "1153930", "安定": "1154120", "平和": "1508070", "穏やか": "1183590",
    "穴": "1254480", "空っぽ": "1245380", "空": "1245290", "からから": "1003000",
    "虫歯": "1604850", "波": "1470970", "掃除": "1399790", "清掃": "1378320",
    "洗う": "1390930", "汚染": "1179040", "海岸": "1201280", "岸": "1217040",
    "湾": "1562800", "陸": "1550980", "裏": "1550190", "無駄": "1530510",
    "消費": "1350290", "潰す": "1433820", "漬ける": "1433680", "清い": "1378140",
    "クリーニング": "1044440",
}
CARD_EXTRA_IDS = {
    "泰": ["2005380"], "洞": ["1453890", "1588340", "2036320"],
    "洪": ["2842507"], "浪": ["1147940", "1470970"],
}
""" + source[end:]
replace("assert len(absent) == 490", "assert len(absent) == 430")
replace(
    "for word, value in words.items():",
    '''for word, value in words.items():
    family = families[value[1]]
    family_forms = {x.text for x in family.findall("k_ele/keb") + family.findall("r_ele/reb")}
    existing_family_articles = sorted(form for form in family_forms if (ROOT / "words" / (form + ".md")).exists())
    assert existing_family_articles == [], (word, existing_family_articles)''')
start = source.index('edit("kanji/稚.md",')
end = source.index("for c in dict.fromkeys", start)
source = source[:start] + '''
edit("words/漬ける.md", "浸ける is another spelling",
     "[浸](../kanji/浸.md)ける is another spelling")
edit("words/漬ける.md", '浸す (ひたす), "soak; immerse"',
     '[浸す](浸す.md) (ひたす), "soak; immerse"')
edit("words/消費.md", "浪費 (ろうひ) adds", "[浪費](浪費.md) (ろうひ) adds")

''' + source[end:]
replace("assert len(words) == 15 and len(set(x[\"article\"] for x in changes)) == 14",
        "assert len(words) == 11 and len(set(x[\"article\"] for x in changes)) == 9")
replace("assert len(maps) == 15 and len(supplementary) == 11 and len(dispositions) == 22",
        "assert len(maps) == 11 and len(supplementary) == 7 and len(dispositions) == 21")
replace("First ten absent Joyo rows after the verified B171 publication.",
        "First ten absent Joyo rows after the verified B177 publication.")
replace("All 52 complete packet families were read", "All 133 complete packet families were read")
replace(
    "news2/spec2 qualify under issue #60 comment 7112026459; 稚拙 and 挑む use these tags. ",
    "news2/spec2 qualify under issue #60 comment 7112026459; 安泰, 浸す and 浸る use news2. "
    "All selected principal spellings have qualifying tags; no untagged support exception. "
    "Eleven selected raw reading rows yield ten distinct offered stems because 浸す and 浸る share ひた. "
    "Other verified readings remain illustrated without a declaring support article; source-only does not mean inherently rare. ")
replace("publishedPendingRecordsWithCards=738, publishedN1Additions=732",
        "publishedPendingRecordsWithCards=798, publishedN1Additions=792")
replace("n2Placements=6, undelivered=490, localUnreviewedDrafts=10, notStarted=480",
        "n2Placements=6, undelivered=430, localUnreviewedDrafts=10, notStarted=420")
source = source.replace(
    'f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)})"',
    'f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)}?edc=SGKDJ)"')
source = source.replace(
    'f"[Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}).\\n"',
    'f"[Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}?edc=SGKDJ).\\n"')
exec(compile(source, str(files / "b178-render-effective.py"), "exec"))
