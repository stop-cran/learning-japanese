"""Adapt the fully inspected renderer, retaining its exact-base and link assertions."""
import json
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183-render-effective.py").read_text("utf-8")
source = source.replace("b183", "b184").replace("B183", "B184").replace("batch-183", "batch-184")
source = source.replace('"183"', '"184"').replace('"batch": 183', '"batch": 184')


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after)


replace("SUPPORT_SPELLINGS, cards, words,", "SUPPORT_SPELLINGS, WEBLIO_WORDS, cards, words,")
replace("assert len(absent) == 380", "assert len(absent) == 370")
replace("assert len(words) == 18 and len(REUSES) == 5", "assert len(words) == 17 and len(REUSES) == 1")
replace("assert list(families) == selection[\"entryIds\"] and len(families) == 200",
        "assert list(families) == selection[\"entryIds\"] and len(families) == 216")
replace('"completeFamiliesRead": 200, "initialPartsFullyRead": 8, "expansionPartsFullyRead": 1,',
        '"completeFamiliesRead": 216, "initialPartsFullyRead": 9, "expansionPartsFullyRead": 1,')
replace('"All 200 complete families inspected, including restrictions and sense-local flags. "',
        '"All 216 complete families inspected, including restrictions and sense-local flags. "')
replace('"Exact-query no-matches are not assertions of nonexistence; Kanjipedia independently verifies 瞭らか."',
        '"Exact-query no-matches are not assertions of nonexistence; Kanjipedia independently verifies 祥い and 禅る."')
source = source.replace('{"眼鏡", "ガラス"}', '{"硫黄"}')
start = source.index('\n\n\nedit("words/天皇.md"')
end = source.index("\ndispositions, projections, quiz_labels", start)
source = source[:start] + '''

    if word in WEBLIO_WORDS:
        out[f"words/{word}.md"] += (
            f"Further reading: [Digital Daijisen, {word}](https://www.weblio.jp/content/{word}).\\\\n"
        )
    elif word == "秩序":
        out[f"words/{word}.md"] += (
            "Further reading: [Digital Daijisen, 秩序](https://kotobank.jp/word/%E7%A7%A9%E5%BA%8F-96298).\\\\n"
        )

edit("words/ほめる.md",
     "The native word is the same; no two-kanji compound needs to be decomposed.",
     "Rare [称](../kanji/称.md)める is also listed in the same dictionary family. In that spelling, 称 writes ほ and める remains kana. "
     "These are spellings of the same native word, not different praise verbs; this article retains its usual kana identity. "
     "No two-kanji compound needs to be decomposed.")
edit("words/ほめる.md",
     "## Synonyms and antonyms",
     "## Synonyms and antonyms\\\\n\\\\n[称賛](称賛.md) (しょうさん) means praise or admiration; 称賛する overlaps with ほめる.")
edit("kanji/黄.md",
     "| オウ | on | 硫黄 いおう - sulfur; learn the complete word reading |",
     "| オウ | on | [硫黄](../words/硫黄.md) いおう - sulfur; a special whole-word reading, not a productive allocation to its individual characters |")
''' .replace("\\\\n", "\\n") + source[end:]
replace("including the baseline constituents of the five reused word articles.",
        "including the explicitly mapped rare spelling of the reused kana article.")
replace("assert len(support) == 23 and len(supplementary) == 22",
        "assert len(support) == 18 and len(supplementary) == 17")
replace('assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 45',
        'assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 35')
replace("Next ten absent Joyo rows after the verified B182 receipt;",
        "Next ten absent Joyo rows after the verified B183 receipt;")
start = source.index('    "sources": {')
end = source.index('    "accounting": {', start)
sources = {
    "dictionaryPin": "continuation-20261201-inputs.json",
    "dictionaryChecks": "All 216 complete families were read in nine initial and one expansion part, including restrictions and sense-local flags. Existing identities and levels are preserved. Exact-query no-matches do not prove nonexistence.",
    "externalEvidence": "batch-184-external-evidence.json",
    "strokeEvidence": "batch-184-stroke-evidence.json",
    "priorityDecision": "news2/spec2 qualify under issue #60 comment 7112026459; 硫酸, 禍根 and 戦禍 use news2/spec2. New support articles have no guessed JLPT level.",
    "readingSafetyAdditions": {
        "硫": ["ル"], "礁": ["かくれいわ"], "祉": ["さいわい", "チ"],
        "祥": ["さち", "さいわ.い", "きざ.し"], "禅": ["ゆず.る"],
        "禍": ["まが"], "租": ["みつぎ", "ちんがり"], "秩": ["ついで", "ふち"],
        "称": ["ほ.める"],
    },
    "readingSafetyEvidence": {
        "硫": "Kanjipedia's character header records ル in addition to リュウ. 硫黄/いおう is treated only as a special whole-word reading.",
        "礁": "Kanjipedia's character header records かくれいわ.",
        "祉": "Kanjipedia records さいわい. チ is a conservative safety inventory inferred from actual pinned 福祉/ふくち and 福/フク; no fresh character entry is claimed to list チ. It is not promoted into frozen metadata or a teaching key.",
        "祥": "Kanjipedia records さち and きざし; its lexical entry verifies 祥い/さいわい. Historical よい/つまびらか evidence is Jitsu, not this character header.",
        "禅": "Kanjipedia's lexical entry verifies 禅る/ゆずる with written kana る. 禅譲/ぜんじょう is not a セン example.",
        "禍": "Kanjipedia records まが, and JMdict's matching whole-word family is archaic.",
        "租": "Kanjipedia records みつぎ and ちんがり.",
        "秩": "Kanjipedia records ついで and ふち.",
        "称": "JMdict verifies rare 称める/ほめる, with actual boundary ほ-める. The frozen ほめ.る string remains unchanged but does not override the written spelling.",
    },
    "reuseDecisions": {
        "falseCandidate": "Existing 曲/きょく1239700 is unrelated to archaic 禍/曲/まが2261020; shared spelling is not verified coverage.",
        "recognition": "Existing ほめる1603550 supports rare 称める. Its primary kana identity, reading, N4 level, empty kanji array and other spellings are preserved.",
        "wholeWord": "硫黄1552840 selects いおう as a whole special reading, with ゆおう recognized. No 硫=い or productive 黄=おう allocation is inferred from that word.",
        "alternateReadings": "碑1702990 selects いしぶみ while recording ひ; 福祉1501060 selects ふくし without declaring ふくち wrong.",
        "separateVerbs": "称える1351230/たたえる and1351240/となえる are separate families; 唱える1347490 has chanting/advocacy senses and is not merged.",
        "senseSelection": "発祥1477520 selects modern origin sense1, not archaic imperial senses2-3. 座禅1291910 is tagged noun, not automatically a suru-verb.",
        "historicalGlosses": "祥/よい/つまびらか, 禅/しずか and 称/はかり/あげる/かなう retain qualified historical character-gloss evidence, without invented modern word spellings.",
        "externalSpellings": "Actual Kanjipedia lexical entries verify 祥い/さいわい and imperial 禅る/ゆずる despite exact pinned no-matches.",
        "missingFutureCards": "No 無秩序 or 詐称 support article is added: 無 and 詐 are absent. No constituents outside the selected ten are introduced.",
    },
}
source = source[:start] + '    "sources": ' + repr(sources) + ',\n' + source[end:]
replace('"publishedPendingRecordsWithCards": 848, "publishedN1Additions": 842',
        '"publishedPendingRecordsWithCards": 858, "publishedN1Additions": 852')
replace('"undelivered": 380, "localUnreviewedDrafts": 10, "notStarted": 370',
        '"undelivered": 370, "localUnreviewedDrafts": 10, "notStarted": 360')
replace('\nout["docs/n1-sources/batch-184-membership.json"]',
        '\nledger["sources"]["characterEntries"] = character_entries\n\nout["docs/n1-sources/batch-184-membership.json"]')
replace('"newWords": 18, "reusedWords": 5', '"newWords": 17, "reusedWords": 1')
effective = files / "b184-render-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
