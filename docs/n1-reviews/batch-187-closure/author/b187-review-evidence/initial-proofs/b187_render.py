"""Adapt the inspected bounded renderer; assert every batch-specific replacement."""
from pathlib import Path

FILES = Path(__file__).parent
source = (FILES / "b186-render-effective.py").read_text("utf-8")
source = source.replace("b186", "b187").replace("B186", "B187").replace("batch-186", "batch-187")


def replace(before, after):
    global source
    assert source.count(before) == 1, before
    source = source.replace(before, after, 1)


replace('assert sys.argv[1:] in (["--refresh"], ["--refresh", "six-options"])',
        'assert sys.argv[1:] == ["--refresh"]')
replace("assert len(absent) == 350", "assert len(absent) == 340")
replace("assert len(words) == 19 and len(REUSES) == 3",
        "assert len(words) == 20 and len(REUSES) == 3")
source = source.replace('EVIDENCE / "expanded"', 'EVIDENCE / "final"')
replace("and len(families) == 214", "and len(families) == 242")
replace('"completeFamiliesRead": 214, "initialPartsFullyRead": 7, "expansionPartsFullyRead": 4',
        '"completeFamiliesRead": 242, "initialPartsFullyRead": 10, "expansionPartsFullyRead": 1')
replace("All 214 complete families inspected", "All 242 complete families inspected")
replace("Exact-query no-matches are not assertions of nonexistence; Kanjipedia independently verifies 罷る; same-reading 負かる is not that word.",
        "Exact-query no-matches are not assertions of nonexistence. 耐震工事 is an author-written productive compound, not a claimed JMdict headword; complete 耐震 and 工事 entries are retained.")
start = source.index("    links = {")
end = source.index("\ndispositions, projections, quiz_labels = [], [], {}", start)
source = source[:start] + '''
    links = {
        "翁": "https://www.kanjipedia.jp/kotoba/0000525800",
        "肝": "https://www.kanjipedia.jp/kotoba/0001033400",
        "肝心": "https://www.kanjipedia.jp/kotoba/0001032000",
    }
    if word in links:
        out[f"words/{word}.md"] += f"Further reading: [Kanjipedia, {word}]({links[word]}).\\n"

edit("words/たえる.md",
     "this kana-headed article is mapped to 堪える for [堪](../kanji/堪.md).",
     "this kana-headed article retains its 堪える link for [堪](../kanji/堪.md) "
     "and also supports 耐える for [耐](../kanji/耐.md). "
     "In 耐える, 耐 writes た and える remains kana.")
edit("words/聞く.md",
     "Spelling variants: 聴く きく (listen attentively, to music or a lecture), 訊く きく (ask, a rare spelling), while 利く／効く きく (be effective) are only homophones, not spellings of 聞く.",
     "聴く (きく) is a spelling for attentive listening: [聴](../kanji/聴.md) "
     "writes き and く remains kana. The same dictionary family also permits "
     "聴く for asking in legal or official contexts; it is not an absolute "
     "rule that only 聞く can ever express asking. 訊く (きく), asking or "
     "inquiring, is recorded in a separate dictionary entry. 利く／効く "
     "(きく, be effective) are homophones, not alternative spellings of this word.")
last = original("words/聞く.md").rstrip().splitlines()[-1]
edit("words/聞く.md", last, last + f"\\n\\nDictionary: {JM}, entries 1591110 "
     "(hearing/listening and official questioning), 2843441 (訊く), and "
     "1591150 (聞こえる).")
edit("kanji/聞.md",
     "- 聞く covers three ideas: hear (音楽を聞く), listen to, and ask (先生に聞く). 聴く きく (listen attentively, music or a lecture) and 訊く きく (ask, a rarer spelling) are variants.",
     "- 聞く covers hearing, listening and asking. 聴く (きく) especially "
     "marks attentive listening; [聴](聴.md) writes き. JMdict also permits "
     "聴く for asking in legal or official contexts. 訊く (きく), asking "
     "or inquiring, is recorded separately in entry 2843441; no rarity "
     "claim is inferred from its different spelling.")
edit("words/太る.md",
     'but it is a different grammatical word.',
     'but it is a different grammatical word.\\n\\n'
     '肥る (ふとる) is a rare spelling in this same dictionary family. '
     '[肥](../kanji/肥.md) writes ふと and る remains kana. This article '
     'keeps 太る as its primary spelling; the alternate is recognition information, '
     'not a new reading of 肥える (こえる).')
''' + source[end:]
replace("assert len(support) == 23 and len(supplementary) == 19",
        "assert len(support) == 23 and len(supplementary) == 18")
replace("assert len(dispositions) == 22", "assert len(dispositions) == 25")
replace('for row in all_mappings}) == 42', 'for row in all_mappings}) == 41')
source = source.replace('"batch": "186"', '"batch": "187"').replace('"batch": 186', '"batch": 187')
replace("verified B185 receipt", "verified B186 receipt")
start = source.index('    "sources": {')
end = source.index('\n    "accounting": {', start)
source = source[:start] + '''    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": "All 242 complete families inspected in ten initial parts and one expansion part, including spelling/reading restrictions and sense-local flags. All eighteen mapped baseline kanji, three accepted reused words and actual linked/excluded comparison articles were read. Fifty-one additional comparison kanji were read in full, including the subsequently added direct 耐/抵 pair.",
        "externalEvidence": "batch-187-external-evidence.json",
        "strokeEvidence": "batch-187-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue 60 comment 7112026459, including 四肢 and the selected 肥 native words. New support articles carry no inferred JLPT level.",
        "readingSafetyAdditions": {
            "羅": ["あみ", "つら.なる", "うすぎぬ"],
            "肖": ["に.る", "かたど.る"],
            "肢": ["てあし", "あし"],
            "肪": ["ホウ", "あぶら"],
        },
        "readingSafetyEvidence": {
            "all": "Actual Kanjipedia reading headers and complete applicable JMdict families provide the additional inventories. These do not modify frozen metadata or prove present-day frequency.",
            "羅": "Frozen うすもの is independently verified by JMdict1690510, although absent from the Kanjipedia kun header. The whole ateji 羅馬/ローマ does not create an unrestricted constituent ロ reading.",
            "聖": "聖人/しょうにん2838665 and 聖人/せいじん1380350 are separate families; no unrestricted swap.",
            "聴": "視聴1312070 explicitly marks してい obsolete. 聴す1232870 is search-only and is not mapped as support. Neither the passive/active contrast nor the permission spelling is universal.",
            "肢": "JMdict1404630 permits 肢/あし in the leg branch; transport is restricted to 足. Kanjipedia adds てあし; frozen kun metadata stays empty.",
            "肥": "こ.える,こ.やす,こ.やし yield one normalized こ key. 肥る1408220 is rare, whereas the selected native words are not assigned that flag."
        },
        "reuseDecisions": {
            "たえる": "Kana primary identity and empty primary kanji array retained; explicit 耐える1211310 senses1-2 added beside the preserved 堪える link. Separate こらえる is not assigned to 耐える.",
            "聞く": "N5 primary identity and [聞] retained; 聴く1591110 senses2-3 mapped with official-questioning qualification. Unsupported rarity language for separate 訊く2843441 removed in the touched word/kanji comparison without making a converse frequency claim.",
            "太る": "N4 primary identity,ふとる and [太] retained; 肥る1408220 is explicit rare recognition-only support.",
            "rejected許す": "聴す is search-only, so only a qualified source-only reading explanation is used, not a support mapping.",
            "rejectedせい": "Existing せい is fault/cause, not the separate 聖/せい identity.",
            "baselineCuration": "忍's existing empty quizOnyomi is preserved despite the new 忍耐 backlink.",
            "directPairs": "Each direct exclusion is considered independently against actual displayed labels and ordinary secondary senses, not a transitive topic clique. 象 actually displays image/shape as well as elephant.",
            "literalCompound": "No exact JMdict headword matched 耐震工事. The natural author-written example combines inspected 耐震 and 工事; it is not a source quotation or claim of dictionary attestation.",
            "hashConventions": "Raw Git-blob SHA256 and canonical manifest SHA256 are separately named. Manifest hashing normalizes CRLF; inherited line endings are preserved.",
            "fontScope": "No new rare Han codepoints are intended. Existing Android #147 gaps remain for the owner-directed post-N1 font task.",
            "legacyLintBoundary": "Legacy primary-array lint warns for 耐/たえる and 聴/聞く. The explicit alternates and selected senses pass the current batch auditor and dedicated source-backed alias checks; primary identities remain unchanged. The two raw warnings are retained, not relabeled as absent."
        },
        "authorCorrections": [
            "Initial 羅 choices contained the existing excluded 罪/罰 pair. 四 replaces 罰 in the curated trio; the established exclusion remains untouched.",
            "Mirrored new-new exclusions are stored on one side only while preserving the same symmetric protection for 肝/肝臓,肥料/肥やし and肥/肪.",
            "The local capture helper initially lacked command-local long-path support and stopped before capture; it now uses core.longpaths=true. No missing file was recreated or altered to bypass that failure."
        ]
    },''' + source[end:]
for before, after in [
    ('"publishedPendingRecordsWithCards": 878', '"publishedPendingRecordsWithCards": 888'),
    ('"publishedN1Additions": 872', '"publishedN1Additions": 882'),
    ('"undelivered": 350', '"undelivered": 340'),
    ('"notStarted": 340', '"notStarted": 330'),
    ('"newWords": 19', '"newWords": 20'),
]:
    replace(before, after)
assert "B186" in source and "B185" not in source
assert "All214" not in source and "糾弾" not in source
effective = FILES / "b187-render-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
