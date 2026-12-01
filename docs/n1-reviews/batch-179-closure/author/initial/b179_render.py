"""Render the bounded B179 draft without duplicating existing navigation."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_render.py").read_text("utf-8")
source = source.replace("b172", "b179").replace("B172", "B179").replace('"172"', '"179"').replace("batch-172", "batch-179")
source = source.replace('EVIDENCE / "expanded"', 'EVIDENCE / "final"')


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


start = source.index("COMPARISONS = {")
end = source.index("sys.path.insert", start)
source = source[:start] + """COMPARISONS = {
    "一生": "1576200", "人生": "1368370", "寿命": "1330240", "女性": "1345250",
    "女の人": "1344980", "婦人": "1496670", "付ける": "1495770", "加える": "1189960",
    "附属": "1602700", "沿う": "1176700", "近寄る": "1242230", "接近": "1385370",
    "くっつく": "1003860", "支える": "1310090", "相談": "1401210", "関係": "1215810",
    "谷": "1581590", "流れる": "1552140", "中心": "1424550", "下水": "1185510",
    "隙間": "1253790", "こう": "1004310", "栄養": "1173990", "養分": "1662130",
    "浮く": "1497420", "浮かぶ": "1497430", "ペンキ": "1121390", "七": "1319210",
    "食器": "1358430", "容器": "1545370", "渡る": "1444680", "茂る": "1533740",
}
CARD_EXTRA_IDS = {
    "溝": ["1280050", "2853262"],
    "滋": ["1533740"],
    "漂": ["1489280"],
    "漆": ["1319210", "1320540"],
}
""" + source[end:]
replace("assert len(absent) == 490", "assert len(absent) == 420")
replace(
    "for word, value in words.items():",
    '''for word, value in words.items():
    family = families[value[1]]
    family_forms = {x.text for x in family.findall("k_ele/keb") + family.findall("r_ele/reb")}
    existing_family_articles = sorted(form for form in family_forms if (ROOT / "words" / (form + ".md")).exists())
    assert existing_family_articles == [], (word, existing_family_articles)''')
replace(
    '''        last = read(name).split("## Common words\\n", 1)[1].split("\\n## ", 1)[0].strip().splitlines()[-1]
        edit(name, last, last + f"\\n- [{word}](../words/{word}.md) {reading} — {title}")''',
    '''        if (c, word) == ("谷", "渓谷"):
            edit(name, "| コク | on | 渓谷 けいこく - river valley; gorge |",
                 "| コク | on | [渓谷](../words/渓谷.md) けいこく - river valley; gorge |")
            edit(name, "- 渓谷 けいこく - river valley; gorge",
                 "- [渓谷](../words/渓谷.md) けいこく - river valley; gorge")
        else:
            last = read(name).split("## Common words\\n", 1)[1].split("\\n## ", 1)[0].strip().splitlines()[-1]
            edit(name, last, last + f"\\n- [{word}](../words/{word}.md) {reading} — {title}")''')
start = source.index('edit("kanji/稚.md",')
end = source.index("for c in dict.fromkeys", start)
source = source[:start] + '''
edit("kanji/生.md", "生涯 しょうがい |", "[生涯](../words/生涯.md) しょうがい |")
edit("kanji/養.md",
     'and [扶](扶.md), "help; support," in 扶養.',
     '[扶](扶.md), "help; support," in 扶養, and [滋](滋.md), "nourish; grow; increase," in 滋養.')
edit("kanji/器.md",
     'and [用](用.md), "use, purpose."',
     '[用](用.md), "use, purpose," and [漆](漆.md), "lacquer; lacquer tree."')
edit("words/渡る.md", "The dictionary also records 渉る for this crossing sense;",
     "The dictionary also records [渉](../kanji/渉.md)る for this crossing sense;")
edit("words/沿う.md", "Dictionaries also permit 添う for some following or expectation-related uses,",
     "Dictionaries also permit [添](../kanji/添.md)う for some following or expectation-related uses,")
edit("words/茂る.md",
     "滋る is marked obsolete and is not the spelling to imitate for these examples.",
     "[滋](../kanji/滋.md)る is marked as a rarely used kanji form in the December 1, 2026 JMdict snapshot; it is not the spelling taught in these examples.")
edit("words/茂る.md", "entry 1533740, sense 1 and spelling notes.",
     "entry 1533740, sense 1; spelling note checked against the continuation snapshot of December 1, 2026.")

''' + source[end:]
replace("assert len(words) == 15 and len(set(x[\"article\"] for x in changes)) == 14",
        "assert len(words) == 16 and len(set(x[\"article\"] for x in changes)) == 14")
replace("assert len(maps) == 15 and len(supplementary) == 11 and len(dispositions) == 22",
        "assert len(maps) == 16 and len(supplementary) == 11 and len(dispositions) == 22")
replace("First ten absent Joyo rows after the verified B171 publication.",
        "First ten absent Joyo rows after the verified B178 publication.")
replace("All 52 complete packet families were read", "All 142 complete packet families were read")
replace(
    "news2/spec2 qualify under issue #60 comment 7112026459; 稚拙 and 挑む use these tags. ",
    "news2/spec2 qualify under issue #60 comment 7112026459; 淑女, 添付, 寄り添う, 海溝, 滋養 and 漆器 use qualifying second-tier tags. "
    "All sixteen principal spellings have qualifying tags; there is no untagged support exception. "
    "Sixteen selected raw reading rows yield fifteen offered stems because 添える and 寄り添う both support そ. "
    "Six source-only rows retain recognition evidence and explicit limits; no modern lexical 渓/たにがわ was independently verified. ")
replace("publishedPendingRecordsWithCards=738, publishedN1Additions=732",
        "publishedPendingRecordsWithCards=808, publishedN1Additions=802")
replace("n2Placements=6, undelivered=490, localUnreviewedDrafts=10, notStarted=480",
        "n2Placements=6, undelivered=420, localUnreviewedDrafts=10, notStarted=410")
replace(
    '''        f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}; "
        f"[Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}).\\n"''',
    '''        f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}."
        + (f" [Digital Daijisen, 漆](https://www.weblio.jp/content/{quote(c)}?edc=SGKDJ)." if c == "漆" else "")
        + "\\n"''')
replace(
    'f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)})"',
    'f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)}?edc=SGKDJ)"')
exec(compile(source, str(files / "b179-render-effective.py"), "exec"))
