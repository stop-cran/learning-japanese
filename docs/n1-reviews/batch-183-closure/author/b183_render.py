"""Adapt the fully inspected B182 renderer to the exact B183 source decisions."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182-render-effective.py").read_text("utf-8")
source = source.replace("b182", "b183").replace("B182", "B183").replace("batch-182", "batch-183").replace('"182"', '"183"')


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


replace("assert len(absent) == 390", "assert len(absent) == 380")
replace("assert len(words) == 15 and len(REUSES) == 3", "assert len(words) == 18 and len(REUSES) == 5")
replace('and len(families) == 154', 'and len(families) == 200')
replace('"completeFamiliesRead": 154, "initialPartsFullyRead": 6, "expansionPartsFullyRead": 2',
        '"completeFamiliesRead": 200, "initialPartsFullyRead": 8, "expansionPartsFullyRead": 1')
replace(
    '"All 154 complete families inspected, including restrictions and sense-local flags. "\n'
    '    "Exact-query no-matches are not assertions of nonexistence; Kanjipedia independently verifies 痴か."',
    '"All 200 complete families inspected, including restrictions and sense-local flags. "\n'
    '    "Exact-query no-matches are not assertions of nonexistence; Kanjipedia independently verifies 瞭らか."')
replace(
    "def mapping(c, word):",
    '''def spelling_for(c, word):
    alternate = REUSES.get(word, {}).get("spelling")
    return SUPPORT_SPELLINGS.get((c, word), alternate if alternate and c in alternate else word)


def mapping(c, word):''')
old = 'SUPPORT_SPELLINGS.get((c, word), REUSES[word]["spelling"] if word in REUSES and c in MEMBERS else word)'
assert source.count(old) == 2
source = source.replace(old, "spelling_for(c, word)")
replace(
    '    key = (c, row["article"])',
    '''    if word in {"眼鏡", "ガラス"}:
        row["readingAllocation"] = "Whole-word spelling and reading; no independent character reading is inferred."
    key = (c, row["article"])''')
replace(
    '    return f"[{spelling}](../words/{word}.md) {reading} — {title}{qualifier}"',
    '''    whole = " (whole-word reading)" if word in {"眼鏡", "ガラス"} else ""
    return f"[{spelling}](../words/{word}.md) {reading} — {title}{qualifier}{whole}"''')

start = source.index('edit("words/速い.md",')
end = source.index("\ndispositions, projections, quiz_labels", start)
source = source[:start] + '''
edit("words/天皇.md", 'and 皇 "emperor."', 'and [皇](../kanji/皇.md) "emperor."')
edit("words/天皇.md", '皇帝 (こうてい) is the broader title "emperor."',
     '[皇帝](皇帝.md) (こうてい) is the broader title "emperor."')
edit("words/眼鏡.md", "眼 concerns the eye", "[眼](../kanji/眼.md) concerns the eye")
edit("words/目.md",
     "- Close: 眼 め (eye, more literary or technical), 瞳 ひとみ (pupil), 視力 しりょく (eyesight).",
     "- Close: [眼](../kanji/眼.md) め (eye; alternate spelling), [瞳](瞳.md) ひとみ (pupil; eyes), 視力 しりょく (eyesight).")
edit("words/目.md",
     "## Distinctive meaning",
     "The 眼 spelling is recognized here for the physical-eye sense. It does not make every use of 目 interchangeable with 眼. "
     "For the separate native reading まなこ, see [眼](眼.md); this article keeps the primary word 目 and reading め.\\n\\n"
     "## Distinctive meaning")
edit("words/目.md",
     "those of 日 are ニチ and ジツ.",
     "those of 日 are ニチ and ジツ.\\n\\n"
     + f"Dictionary: {JM}, entry 1604890, sense 1 for the recognized spelling 眼/め; separate entry 2662230 for 眼/まなこ.")
edit("words/誓う.md", "盟う is another dictionary spelling",
     "[盟](../kanji/盟.md)う is another dictionary spelling")
edit("words/ガラス.md",
     "The spelling 硝子 is also recorded, but ガラス is the useful everyday form.",
     "Rare [硝](../kanji/硝.md)[子](../kanji/子.md) is also recorded as a spelling of this whole loanword, "
     "but ガラス is the useful everyday form. Do not assign ガ and ラス as separate character readings.")
''' + source[end:]
start = source.index('                if (c, reading) == ("疫", "ヤク"):')
end = source.index("                row_kind = kind", start)
source = source[:start] + source[end:]
start = source.index('edit("kanji/愚.md",')
end = source.index("# Account for every", start)
source = source[:start] + source[end:]
source = source.replace("the baseline constituents of the three reused word articles",
                        "the baseline constituents of the five reused word articles")
replace("assert len(support) == 19 and len(supplementary) == 17",
        "assert len(support) == 23 and len(supplementary) == 22")
replace("assert len(dispositions) == 21", "assert len(dispositions) == 26")
replace('for row in all_mappings}) == 36', 'for row in all_mappings}) == 45')

start = source.index("ledger = {")
end = source.index('\nout["docs/n1-sources/batch-183-membership.json"]', start)
source = source[:start] + '''
ledger = {
    "schemaVersion": 1, "batch": "183", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B182 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes,
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Direct draft meaning comparisons from complete pinned families and actual articles; bounded option proofs and independent review pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-183-jmdict-selection.json", "xml": "batch-183-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json", "characterEntries": character_entries,
        "dictionaryChecks": "All 200 complete families were read in eight initial and one expansion part, including restrictions and sense-local flags. Existing identities and levels are preserved. No-match exact queries do not prove nonexistence.",
        "externalEvidence": "batch-183-external-evidence.json", "strokeEvidence": "batch-183-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue #60 comment 7112026459; 焦眉 uses news2 and 硝酸/硝煙 use news2/spec2. New support articles have no guessed JLPT level.",
        "readingSafetyAdditions": {
            "皇": ["きみ", "すめらぎ"], "盟": ["ちか.う"],
            "盲": ["ボウ", "くら.い"], "眉": ["ふち", "としより"],
            "矯": ["いつわ.る"]
        },
        "readingSafetyEvidence": {
            "皇": "Actual Kanjipedia character entry lists outside-table きみ/すめらぎ. 天皇's whole reading is not a productive ノウ allocation.",
            "盟": "Kanjipedia plus JMdict 1381210 verify 盟う/ちかう with written kana う.",
            "盲": "Actual Kanjipedia character entry lists ボウ/くらい; frozen めくら is separately sensitive.",
            "眉": "Actual Kanjipedia character entry lists additional ふち/としより. 眉間/びかん is a whole-word alternate already consistent with frozen ビ.",
            "矯": "Actual Kanjipedia character entry lists outside-table いつわる."
        },
        "reuseDecisions": {
            "falseCandidates": "Existing いる/居る1577980 and adverbもう1012480 are not archaic 癒る2729170 or noun盲2844205. Search-only 盲想 and 眼蓋 are not selected recognition aliases.",
            "recognition": "目/眼 uses the physical-eye sense, 誓う/盟う the oath sense, and ガラス/硝子 the rare whole-loanword spelling. Their primary identities, readings, levels and kanji arrays are unchanged.",
            "wholeWord": "眼鏡 keeps めがね/jukujikun. ガラス keeps its kana identity and empty primary kanji array. Both characters of the explicitly mapped 硝子 spelling are linked without invented constituent readings.",
            "alternateReadings": "皇子 selects おうじ1280410, not every sense of the separate みこ family1693760. 開眼 selects かいげん senses1,2,4, excluding eyesight sense3 restricted toかいがん; that alternate also occurs in figurative uses.",
            "sensitiveAndUntagged": "盲/めくら is sensitive in all pinned senses. The three 癒 kun labels represent two words and two okurigana boundaries. No priority tag is not evidence that 癒える/癒す/癒やす or the 睦 recognition words are archaic.",
            "externalSpelling": "Kanjipedia independently verifies 瞭らか/あきらか with boundary あき-らか despite the exact pinned no-match. Frozen undotted metadata is unchanged.",
            "missingFutureCard": "諭 is absent at the baseline and was not introduced as a distractor. The final draft uses existing 病 alongside 輸/愉 for 癒.",
        },
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 848, "publishedN1Additions": 842,
        "n2Placements": 6, "undelivered": 380, "localUnreviewedDrafts": 10, "notStarted": 370,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Dictionary reading restrictions and whole-word exceptions are explicit; source-backed extra readings do not alter frozen metadata.",
        "Quiz proofs and independent reviews are pending; no native execution is claimed.",
        "Android #147's existing rare-glyph compatibility gap remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}
''' + source[end:]
replace('"batch": 182, "kanji": 10, "newWords": 15, "reusedWords": 3,',
        '"batch": 183, "kanji": 10, "newWords": 18, "reusedWords": 5,')
assert "班" not in source and "疫" not in source and "B181" not in source
(files / "b183-render-effective.py").write_text(source, "utf-8", newline="\n")
exec(compile(source, str(files / "b183-render-effective.py"), "exec"))
