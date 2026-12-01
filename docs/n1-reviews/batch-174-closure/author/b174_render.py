"""Adapt the checked renderer to B174, preserving existing identities and curation."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_render.py").read_text("utf-8")
source = source.replace("b172", "b174").replace("B172", "B174").replace('"172"', '"174"').replace("batch-172", "batch-174")
source = source.replace('EVIDENCE / "expanded"', 'EVIDENCE / "final"')


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


replace("from b174_content import ADDITIONAL_IDS, BASE, MEMBERS, WEBLIO_WORDS, cards, words",
        "from b174_content import ADDITIONAL_FORMS, ADDITIONAL_IDS, BASE, MEMBERS, UNTAGGED, WEBLIO_WORDS, cards, words")
start = source.index("COMPARISONS = {")
end = source.index("sys.path.insert", start)
source = source[:start] + """selection_forms = json.loads((EVIDENCE / "final" / "selection.json").read_bytes())["requestedForms"]
COMPARISONS = {form: ids[0] for form, ids in selection_forms.items() if ids}
for word, forms in ADDITIONAL_FORMS.items():
    ids = {eid for form in forms for eid in selection_forms[form]}
    assert ids
    ADDITIONAL_IDS[word] = sorted(set(ADDITIONAL_IDS.get(word, [])) | ids)
CARD_EXTRA_IDS = {"撲": ["1401360"], "擁": ["2843701"]}
""" + source[end:]
replace("assert len(absent) == 490", "assert len(absent) == 470")
replace("    assert priorities, word", "    assert priorities or word in UNTAGGED, word")
replace(
    "for word, value in words.items():",
    '''for word, value in words.items():
    family = families[value[1]]
    family_forms = {x.text for x in family.findall("k_ele/keb") + family.findall("r_ele/reb")}
    existing_family_articles = sorted(form for form in family_forms if (ROOT / "words" / (form + ".md")).exists())
    assert not existing_family_articles, (word, existing_family_articles)''')
replace('                readingPriorityTags=[x.text for x in r.findall("re_pri")])',
        '                readingPriorityTags=[x.text for x in r.findall("re_pri")],\n'
        '                **({"untaggedJustification": UNTAGGED[word]} if not priorities else {}))')
replace(
    '        last = read(name).split("## Common words\\n", 1)[1].split("\\n## ", 1)[0].strip().splitlines()[-1]\n'
    '        edit(name, last, last + f"\\n- [{word}](../words/{word}.md) {reading} — {title}")',
    '''        section = read(name).split("## Common words\\n", 1)[1].split("\\n## ", 1)[0].strip()
        existing_rows = [line for line in section.splitlines() if line.startswith("- " + word + " ")]
        assert len(existing_rows) <= 1
        if existing_rows:
            line = existing_rows[0]
            edit(name, line, line.replace("- " + word + " ", f"- [{word}](../words/{word}.md) ", 1))
        else:
            last = section.splitlines()[-1]
            edit(name, last, last + f"\\n- [{word}](../words/{word}.md) {reading} — {title}")''')
replace(
    "    projections.append(projection)",
    '''    if c == "撲":
        common.append("- [相撲](../words/相撲.md) すもう — sumo wrestling; a whole-word reading")
    projections.append(projection)''')
replace(
    """f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}; "
        f"[Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}).\\n"
""",
    """f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}.\\n"
""")
start = source.index('edit("kanji/稚.md",')
end = source.index("for c in dict.fromkeys", start)
source = source[:start] + '''
edit("words/相撲.md", "撲 has a striking association.", "[撲](../kanji/撲.md) has a striking association.")
edit("words/勇ましい.md", "勇敢 (ゆうかん) also means brave", "[勇敢](勇敢.md) (ゆうかん) also means brave")
edit("words/虫.md", "昆虫 (こんちゅう) is the more specific", "[昆虫](昆虫.md) (こんちゅう) is the more specific")
edit("kanji/模.md", "as in 模擬 もぎ,", "as in [模擬](../words/模擬.md) もぎ,")
edit("kanji/盛.md",
     "| セイ | on | 盛大 せいだい — grand; magnificent; lavish; no word article yet, not selected for questions here |",
     "| セイ | on | [旺盛](../words/旺盛.md) おうせい — vigorous; brimming with energy; retained for recognition, not selected for questions here |")
edit("kanji/盛.md", "Practice selects も.る and さか.る, the readings with linked word articles;",
     "Practice continues to select も.る and さか.る;")
edit("kanji/盛.md", "セイ and ジョウ are retained from KANJIDIC2 and illustrated with dictionary words.",
     "セイ is also illustrated by the linked 旺盛 (おうせい), while ジョウ is illustrated by the unlinked 繁盛 (はんじょう); neither is selected here.")
maps.append(dict(kanji="撲", article="words/相撲.md", newArticle=False, primaryReading="すもう",
                 entryIds=["1401360"], senseNumbers=[1, 2], priorityTags=["ichi1", "news1"],
                 readingPriorityTags=["ichi1", "news1"],
                 note="Existing N2 word identity, reading, title and type preserved. Whole-word jukujikun, not 撲 = もう. Common-word backlink, not a selected ボク example."))

''' + source[end:]
replace("assert len(words) == 15 and len(set(x[\"article\"] for x in changes)) == 14",
        "assert len(words) == 11 and len(set(x[\"article\"] for x in changes)) == 11")
replace("assert len(maps) == 15 and len(supplementary) == 11 and len(dispositions) == 22",
        "assert len(maps) == 12 and len(supplementary) == 8 and len(dispositions) == 19")
replace("First ten absent Joyo rows after the verified B171 publication.", "First ten absent Joyo rows after the verified B173 publication.")
replace("All 52 complete packet families were read", "All 87 complete packet families were read")
replace("news2/spec2 qualify under issue #60 comment 7112026459; 稚拙 and 挑む use these tags. ",
        "news2/spec2 qualify under issue #60 comment 7112026459; 旺盛 uses news2/spec1. "
        "斤 uses the explicitly allowed row-specific untagged route from comment 7058679348, with a reviewed rationale required. ")
replace("publishedPendingRecordsWithCards=738, publishedN1Additions=732",
        "publishedPendingRecordsWithCards=758, publishedN1Additions=752")
replace("n2Placements=6, undelivered=490, localUnreviewedDrafts=10, notStarted=480",
        "n2Placements=6, undelivered=470, localUnreviewedDrafts=10, notStarted=460")
replace('    limits=["Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",',
        '    exceptionalSupport={"斤": UNTAGGED["斤"]},\n'
        '    limits=["Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",')
exec(compile(source, str(files / "b174-render-effective.py"), "exec"))
