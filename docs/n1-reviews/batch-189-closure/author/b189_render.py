"""Adapt the inspected renderer, retaining B189-only evidence and decisions."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187-render-effective.py").read_text("utf-8")
source = source.replace("b187", "b189").replace("B187", "B189").replace("batch-187", "batch-189")
source = source.replace('"187"', '"189"')


def change(before, after):
    global source
    assert source.count(before) == 1, (before, source.count(before))
    source = source.replace(before, after)

change('assert sys.argv[1:] == ["--refresh"]',
       'assert len(sys.argv) in (2, 3) and sys.argv[1] == "--refresh"')

change(
    "ADDITIONAL_IDS, BASE, COMMON_EXTRA, MEMBERS, REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SPELLINGS, WEBLIO_WORDS, cards, words,",
    "ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, COMMON_EXTRA, MEMBERS, ORIGINS, PRIORITY_EXCEPTIONS, REUSES, ROW_DISPLAY, ROW_NOTES, SUPPORT_SPELLINGS, WEBLIO_WORDS, WORD_EXTRA_FORMS, cards, words,",
)
change("assert len(absent) == 340", "assert len(absent) == 320")
change("assert len(words) == 20 and len(REUSES) == 3", "assert len(words) == 16 and len(REUSES) == 1")
change('selection = json.loads((EVIDENCE / "final" / "selection.json").read_bytes())',
       'selection = json.loads((EVIDENCE / "reverse-repair" / "selection.json").read_bytes())')
change('packet = (EVIDENCE / "final" / "families.xml").read_bytes()',
       'packet = (EVIDENCE / "reverse-repair" / "families.xml").read_bytes()')
change('assert list(families) == selection["entryIds"] and len(families) == 242',
       'assert list(families) == selection["entryIds"] and len(families) == 209')
start = source.index('selection["inspection"] = {')
end = source.index("character_entries = ", start)
source = source[:start] + '''selection["inspection"] = {
    "completeFamiliesRead": 209, "initialPartsFullyRead": 7,
    "firstExpansionPartsFullyRead": 1, "secondExpansionPartsFullyRead": 1,
    "reverseRepairPartsFullyRead": 1,
    "limits": "Complete pinned-family inspection, not frequency measurement or native acceptance.",
}
selection["limits"] = (
    "All 209 complete families inspected, including spelling/reading restrictions and sense-local flags. "
    "No-match forms are discovery limits, not claims that a word does not exist. "
    "芳しくない did match1517740; it is not misreported as a no-match."
)
candidates = json.loads((FILES / "b189-candidates.json").read_bytes())
assert candidates["baseCommit"] == BASE
assert candidates["dictionarySha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
assert candidates["results"]["薫"]["qualifyingCandidates"] == []
assert set(PRIORITY_EXCEPTIONS) == {"薫風"}
''' + source[end:]
change(
    "        assert primary_tags and not flags and not read_row.findall(\"re_inf\")",
    """        if not primary_tags:
            assert word == "薫風" and eid == "1247370" and word in PRIORITY_EXCEPTIONS
        assert not flags and not read_row.findall("re_inf")""",
)
change(
    '    if spelling != word:\n        row.update(',
    '''    if word in PRIORITY_EXCEPTIONS:
        row["priorityException"] = PRIORITY_EXCEPTIONS[word]
    if word in words and spelling != word:
        row["primarySpellingPriorityTags"] = primary_tags
        row["targetSpellingPriorityNote"] = "Primary-spelling tags are not inherited by this alternate spelling."
    if spelling != word:
        row.update(''',
)
change(
    'def spelling_for(c, word):',
    '''def extra_ids(forms):
    result = set()
    for form in forms:
        assert selection["requestedForms"].get(form), form
        result.update(selection["requestedForms"][form])
    return result


def spelling_for(c, word):''',
)
change(
    "    refs = reference_ids(body, {eid} | set(ADDITIONAL_IDS.get(word, [])))",
    "    refs = reference_ids(body, {eid} | set(ADDITIONAL_IDS.get(word, [])) | extra_ids(WORD_EXTRA_FORMS.get(word, [])))",
)
start = source.index("\n\n\n    links = {")
end = source.index("\ndispositions, projections, quiz_labels = ", start)
source = source[:start] + '''
    links = {
        "薫風": "https://www.kanjipedia.jp/kotoba/0001737800",
        "香る": "https://www.kanjipedia.jp/kotoba/0001737300",
    }
    if word in links:
        out[f"words/{word}.md"] += f"Further reading and quoted model clause: [Kanjipedia]({links[word]}).\\n"

edit("words/香り.md",
     "The dictionary also records 薫り and 馨り as rare written forms; they are not required replacements.",
     "The dictionary also records 薫り and 馨り as rare written forms; they are not required replacements. "
     "In 薫り, [薫](../kanji/薫.md) writes かお and り remains kana. "
     "This rare-spelling flag belongs to the noun, not automatically to the separate verb 薫る, "
     "explained in [香る](香る.md) (かおる).")
edit("kanji/香.md",
     "| かお.る | kun | 香る かおる - be fragrant; smell sweet |",
     "| かお.る | kun | [香る](../words/香る.md) かおる - be fragrant; smell sweet |")
edit("kanji/態.md", "distractors: [急, 能, 息]",
     "distractors: [月, 北, 小]")
edit("kanji/態.md",
     "  but have different tops and meanings.",
     "  but have different tops and meanings.\\n"
     "- For smaller shape comparisons, notice the [月](月.md)-like outline\\n"
     "  within 能 and the hooked strokes also seen in [北](北.md). The bottom\\n"
     "  心 has dots and a curved stroke, unlike [小](小.md)'s central vertical\\n"
     "  stroke. These are visual comparisons, not an origin account.")
''' + source[end:]
change(
    '    text = (\n        f"# {c}',
    '''    structure, phonetic, origin = ORIGINS[c]
    phonetic_fact = f" · **Phonetic:** {phonetic}" if phonetic else ""
    text = (
        f"# {c}''',
)
change(
    'f"(no. {meta[\'radicalNumber\']}) · **JLPT:** N1 (community list)\\n\\n"',
    'f"(no. {meta[\'radicalNumber\']}){phonetic_fact} · **JLPT:** N1 (community list)\\n\\n"',
)
change(
    'f"## Meaning and origin\\n\\n{meaning}\\n\\n**Modern-shape mnemonic, not etymology:** {cue}\\n\\n"',
    'f"## Meaning and origin\\n\\n{meaning}\\n\\n{origin}\\n\\n**Modern-shape mnemonic, not etymology:** {cue}\\n\\n"',
)
change("    refs = reference_ids(text, refs)",
       "    refs = reference_ids(text, refs | extra_ids(CARD_EXTRA_FORMS.get(c, [])))")
change('grade-{meta[\'grade\']}, structure-unclassified]',
       'grade-{meta[\'grade\']}, {structure}]')
change(
    'f"onyomi: {arr(meta[\'onyomi\'])}\\nkunyomi: {arr(meta[\'kunyomi\'])}\\n"',
    '(f"phonetic: {phonetic}\\n" if phonetic else "")\n'
    '        + f"onyomi: {arr(meta[\'onyomi\'])}\\nkunyomi: {arr(meta[\'kunyomi\'])}\\n"',
)
# A conditional field interrupts Python's implicit concatenation.
change(
    'f"strokes: {meta[\'strokes\']}\\nradical: {meta[\'radical\']}\\nradicalNumber: {meta[\'radicalNumber\']}\\n"\n        (f"phonetic:',
    'f"strokes: {meta[\'strokes\']}\\nradical: {meta[\'radical\']}\\nradicalNumber: {meta[\'radicalNumber\']}\\n"\n        + (f"phonetic:',
)
change("assert len(support) == 23 and len(supplementary) == 18",
       "assert len(support) == 18 and len(supplementary) == 11")
change("assert len(dispositions) == 25", "assert len(dispositions) == 19")
change('assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 41',
       'assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 29')
start = source.index("ledger = {")
end = source.index('\nledger["sources"]["characterEntries"]', start)
source = source[:start] + '''ledger = {
    "schemaVersion": 1, "batch": "189", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B188 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes,
    "reusedDistractorChanges": {
        "kanji/態.md": {
            "before": ["急", "能", "息"], "after": ["月", "北", "小"],
            "reason": "艇 newly exposes attested態/てい in Starter-plus-holder practice. Three inspected starter shape comparisons fill the curated reading slots; original comparison prose, frozen readings, curation and meaning exclusions remain unchanged.",
        },
    },
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Direct comparisons use complete pinned families and actual labels. Boat categories, fragrance/product and good/favorable gloss overlaps are guarded without asserting unrestricted Japanese substitution; modeled option proofs and independent review remain pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-189-jmdict-selection.json", "xml": "batch-189-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": "All 209 complete families inspected in seven initial parts and three expansion parts. All nine mapped baseline kanji and the retained 香り article were read, along with actual linked/excluded comparison articles. The initial 46 baseline kanji references and six subsequently added comparison cards were read completely. Reverse-repair inspection also read 態,月,北,小 and sixteen complete families; that is source inspection, not independent review.",
        "externalEvidence": "batch-189-external-evidence.json",
        "strokeEvidence": "batch-189-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue60 comment7112026459, including 舶来,芳香,芳しい,菌類 and薪炭. No JLPT level is inferred for new words. The exact 薫 scan has zero qualifying target spellings; 薫風 is an explicit untagged fallback, while 香る's primary tags are not assigned to its alternate 薫る.",
        "priorityExceptions": PRIORITY_EXCEPTIONS,
        "readingSafetyAdditions": {
            "舶": ["つむ"],
            "芳": ["かぐわ.しい", "こう.ばしい"],
            "薫": ["た.く", "かお.り"],
        },
        "readingSafetyEvidence": {
            "all": "Actual Kanjipedia headers plus complete lexical families provide supplementary inventories. They protect options, not changes to frozen metadata or frequency claims.",
            "舶": "Archaic 舶/つむ2246850 remains valid recognition evidence; it does not enter the empty frozen kun list.",
            "芳": "Separate 芳しい/かぐわしい2073750 and 芳ばしい/こうばしい1578880 preserve their actual written-kana boundaries. Neither is freely substituted for evaluativeかんばしい.",
            "茎": "Standaloneくき1251950 differs fromなかご1695530. 根茎1803840 verifiesケイ; frozenキョウ has no verified non-name example here.",
            "菌": "茸/菌1416010 hasきのこ/たけ and usually-kana qualification, not evidence that the 菌 spelling inherits 茸's priority.",
            "薪": "1365010 preservesまき andたきぎ with reading-restricted kindling sense2. Primaryまき uses sense1 only; practice selection does not invalidateたきぎ.",
            "薫": "薫る1589830 is unflagged, whereas 薫り1589820 is rare and bare薫 in that noun family is search-only. 薫く2394440 is independently verified by the actual lexical page.",
            "藍": "藍色1549410 hasあいいろ andらんしょく; this is a whole-word recognition example, not a general substitution rule.",
            "藤": "葛藤1208780/かっとう is separate from2464550/つづらふじ; no out-of-scope葛 article or constituent reading is invented. Frozenドウ remains explicitly unverified for a non-name example.",
        },
        "reuseDecisions": {
            "香り": "N3 primary spelling,かおり and[香] retained; rare薫り1589820 sense1 is an explicit recognition-only mapping. No rarity flag transfers to薫る.",
            "香る": "New primary香る1589830 remains one lexical identity; alternate薫る is explicit support for薫/かお.る, not a duplicate word file.",
            "rejected中心": "Existing中心/ちゅうしん is not the separate茎/なかご1695530 identity.",
            "rejectedくん": "Discovery of the kanaくん article does not verify its identity as薫/くん2651970; it is not reused.",
            "directPairs": "Each direct exclusion uses actual labels and ordinary senses; not a transitive topic clique. Vessel guards distinguish the English container/ship ambiguity. Lapis material labels do not establish an indigo synonym.",
            "formation": "Kanjipedia phonetic accounts are cited separately from modern-shape mnemonics; simplified茎/薫 omit a guessed literal modern phonetic field.",
            "hashConventions": "Raw Git bytes and normalized manifest hashes are separate; inherited CRLF and final newlines are preserved.",
            "fontScope": "No new rare-range Han is intended. Existing Android#147 work remains for the owner-directed post-N1 task.",
            "legacyLintBoundary": "Preserve raw legacy lint. Its obsolete fixed structure-unclassified prefix and missing optional phonetic key produce eighteen new schema diagnostics, reconciled against the actual sourced formations and current contract. The exact薫/香る alias warning is independently checked by the current spelling/sense auditor. Remaining baseline diagnostics are compared against exact Git blobs, not silently waived.",
            "reverseReadingRepair": "Adding艇 exposes attested態/てい1409160 in Starter plus target plus holder. Replace the curated trio with visual月/北/小, while preserving original急/能/息 comparison prose, frozen readings, curation and six meaning exclusions. The exact model reproduced the problem and removes it across all inspected holder cases. This is not a new character-reading claim or arbitrary-pool certification.",
        },
        "authorCorrections": [
            "Initial off-runtime preflight rejected missing柴,董,謄,騰; existing comparisons replaced them without scope expansion.",
            "The existing監/覧 meaning exclusion conflicts within the first艦 and藍 trios; inspected皿 replaces覧, retaining all prior exclusions.",
            "Actual fragrance, boat and good/favorable labels motivated direct protections. No existing spelling, level, curation or unrelated exclusion is overwritten.",
            "Broad English color associations did not justify initial藍/瑠/璃 material exclusions or藍/瑠璃 word exclusion; they were removed before rendering.",
            "After the initial byte-preserved draft, reverse checks found態/てい newly drawable through艇. The first six-choice repair was rejected by the current auditor's exactly-three replacement contract and retained lint. Preserve that draft; use a recorded three-choice replacement while retaining original comparison prose and all exclusions.",
            "The metadata scan found the separately inspected芳しくない1517740 absent from芳's citation line. Include it without changing the learner explanation.",
        ],
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 908, "publishedN1Additions": 902,
        "n2Placements": 6, "undelivered": 320, "localUnreviewedDrafts": 10, "notStarted": 310,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Source-onlyキョウ andドウ remain in metadata without a verified non-name practice word; absence of evidence is not invalidity.",
        "Quiz proofs and independent reviews are pending; no native execution is claimed.",
        "Android#147 remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}
''' + source[end:]
change('"batch": 187, "kanji": 10, "newWords": 20, "reusedWords": 3,',
       '"batch": 189, "kanji": 10, "newWords": 16, "reusedWords": 1,')
change("# including the exact alternate spellings and selected senses of all three reuses.",
       "# including the explicit alternate verb and rare noun spelling.")
change(
    'assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"])',
    'assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"]) | {"kanji/態.md"}',
)
assert "187" not in source
(files / "b189-render-effective.py").write_text(source, "utf-8", newline="\n")
compile(source, str(files / "b189-render-effective.py"), "exec")
exec(compile(source, str(files / "b189-render-effective.py"), "exec"))
