"""Render B177 with verified spelling reuses and one rejected homophone candidate."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_render.py").read_text("utf-8")
source = source.replace("b172", "b177").replace("B172", "B177").replace('"172"', '"177"').replace("batch-172", "batch-177")
source = source.replace('EVIDENCE / "expanded"', 'EVIDENCE / "final"')


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


replace("BASE, MEMBERS, WEBLIO_WORDS", "BASE, MEMBERS, REUSED, WEBLIO_WORDS")
start = source.index("COMPARISONS = {")
end = source.index("sys.path.insert", start)
source = source[:start] + """COMPARISONS = {
    "池": "1421700", "だます": "1574550", "条件": "1356510", "契約": "1250190",
    "約束": "1538130", "死亡": "1310950", "死ぬ": "1310730", "亡くなる": "1518540",
    "東京": "1447690", "日の入り": "1463800", "暮れ": "1514950", "沈む": "1431670",
    "湖": "1267280", "従う": "1335210", "倣う": "1599680", "応じる": "1179830",
    "応ずる": "1609380", "そう": "2137720",
}
CARD_EXTRA_IDS = {"殉": ["2016650"], "江": ["1279860"]}
new_word_count = len(words)
""" + source[end:]
replace("assert len(absent) == 490", "assert len(absent) == 440")
replace(
    "    reading, eid, senses = words[word][:3]\n    entry = families[eid]\n"
    '    k = next(x for x in entry.findall("k_ele") if x.findtext("keb") == word)',
    '    spelling = REUSED[word][0] if word in REUSED else word\n'
    '    reading, eid, senses = REUSED[word][1:4] if word in REUSED else words[word][:3]\n'
    '    entry = families[eid]\n'
    '    k = next(x for x in entry.findall("k_ele") if x.findtext("keb") == spelling)')
replace('or word in [x.text for x in r.findall("re_restr")]', 'or spelling in [x.text for x in r.findall("re_restr")]')
replace('or word in [x.text for x in sense.findall("stagk")]', 'or spelling in [x.text for x in sense.findall("stagk")]')
replace('newArticle=True, primaryReading=reading,', 'newArticle=word not in REUSED, primaryReading=reading,')
replace(
    '                readingPriorityTags=[x.text for x in r.findall("re_pri")])',
    '                readingPriorityTags=[x.text for x in r.findall("re_pri")],\n'
    '                **({"spelling": spelling, "senseNumber": senses[0], "note": "Existing identity, reading, title, type, kanji array and easier level preserved; the exact selected spelling is taught in its body."} if word in REUSED else {}))')
replace(
    "for word, value in words.items():",
    '''for word, value in words.items():
    family = families[value[1]]
    family_forms = {x.text for x in family.findall("k_ele/keb") + family.findall("r_ele/reb")}
    existing_family_articles = sorted(form for form in family_forms if (ROOT / "words" / (form + ".md")).exists())
    assert existing_family_articles == (["そう"] if word == "沿う" else []), (word, existing_family_articles)
    if word == "沿う":
        assert "2137720" in original("words/そう.md")
        assert head("words/そう.md")["title"] == "so; is that so?"''')
replace(
    "for c, value in cards.items():\n    title, distractors",
    '''for word, (spelling, reading, eid, senses, title) in REUSED.items():
    meta = head(f"words/{word}.md")
    assert meta["word"] == word and meta["reading"] == reading and meta["title"] == title
    assert meta["jlpt"] == (4 if word == "増える" else 2)
    assert meta["kanji"] == (["増"] if word == "増える" else [])
    words[word] = (reading, eid, senses, title, meta["type"], "", meta.get("quiz_exclusions", []), "")

for c, value in cards.items():
    title, distractors''')
replace(
    'cells = [f"[{w}](../words/{w}.md) {words[w][0]} — {words[w][3]}" for w in examples[reading]]',
    'cells = [f"[{REUSED[w][0] if w in REUSED else w}](../words/{w}.md) {words[w][0]} — {words[w][3]}" for w in examples[reading]]')
replace(
    """f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}; "
        f"[Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}).\\n"
""",
    """f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}.\\n"
""")
start = source.index('edit("kanji/稚.md",')
end = source.index("for c in dict.fromkeys", start)
source = source[:start] + '''
edit("words/増える.md",
     "JMdict also records 殖える (ふえる), especially for population growth or capital appreciation; this article uses 増える for the general increase meaning.",
     "JMdict also records [殖](../kanji/殖.md)える (ふえる), especially for population growth or capital appreciation. "
     "This is a spelling tendency, not a rule forbidding 増える in those contexts. In 殖える, 殖 writes ふ and える is the kana ending.\\n\\n"
     "- この池では魚が殖えています。 (このいけではさかながふえています。) — The fish in this pond are multiplying.\\n\\n"
     "This alternative-spelling example describes population growth. The article retains 増える as its main spelling for increase generally.")
edit("words/なぐる.md", "殴る is the principal dictionary spelling.",
     "[殴](../kanji/殴.md)る is the principal dictionary spelling: 殴 writes なぐ and る is the kana ending.")
edit("words/だます.md", "欺く (あざむく) overlaps", "[欺く](欺く.md) (あざむく) overlaps")
edit("words/東京.md", "- Earlier name: 江戸 えど (Edo).", "- Earlier name: [江戸](江戸.md) えど (Edo).")
edit("words/日の入り.md",
     "[暮れ](暮れ.md) (くれ) overlaps in sunset or sundown",
     "[日没](日没.md) (にちぼつ) names the same sunset event.\\n[暮れ](暮れ.md) (くれ) overlaps in sunset or sundown")

''' + source[end:]
replace("assert len(words) == 15 and len(set(x[\"article\"] for x in changes)) == 14",
        "assert new_word_count == 8 and len(set(x[\"article\"] for x in changes)) == 10")
replace("assert len(maps) == 15 and len(supplementary) == 11 and len(dispositions) == 22",
        "assert len(maps) == 10 and len(supplementary) == 5 and len(dispositions) == 23")
replace("First ten absent Joyo rows after the verified B171 publication.", "First ten absent Joyo rows after the verified B176 publication.")
replace("All 52 complete packet families were read",
        "All 120 complete adopted packet families were read (106 scoped initial families plus 14 additional families)")
replace(
    "news2/spec2 qualify under issue #60 comment 7112026459; 稚拙 and 挑む use these tags. ",
    "news2/spec2 qualify under issue #60 comment 7112026459; 約款 and 殉職 use them. "
    "Existing 増える and なぐる are reused through the qualifying 殖える and 殴る spellings. "
    "No untagged support exception. The そう demonstrative is not the 沿う verb despite matching kana. ")
replace("publishedPendingRecordsWithCards=738, publishedN1Additions=732",
        "publishedPendingRecordsWithCards=788, publishedN1Additions=782")
replace("n2Placements=6, undelivered=490, localUnreviewedDrafts=10, notStarted=480",
        "n2Placements=6, undelivered=440, localUnreviewedDrafts=10, notStarted=430")
replace('word=w, exclude=v[6]) for w, v in words.items()', 'word=w, exclude=v[6]) for w, v in words.items() if w not in REUSED')
replace('{len(words)} words,', '{new_word_count} new words,')
source = source.replace(
    'f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)})"',
    'f"; [Digital Daijisen, {word}](https://www.weblio.jp/content/{quote(word)}?edc=SGKDJ)"')
exec(compile(source, str(files / "b177-render-effective.py"), "exec"))
