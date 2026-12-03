"""Adapt the inspected renderer with B190-only evidence and decisions."""
from pathlib import Path
import sys

files = Path(__file__).parent
source = (files / "b189-render-effective.py").read_text("utf-8")
source = source.replace("b189", "b190").replace("B189", "B190").replace("batch-189", "batch-190")
source = source.replace('"189"', '"190"').replace('"batch": 189', '"batch": 190')


def change(before, after):
    global source
    assert source.count(before) == 1, (before, source.count(before))
    source = source.replace(before, after)


change("ROW_NOTES, SUPPORT_SPELLINGS, WEBLIO_WORDS",
       "ROW_NOTES, SUPPORT_SENSES, SUPPORT_SPELLINGS, RARE_SUPPORT_SPELLINGS, WEBLIO_WORDS")
change("assert len(absent) == 320", "assert len(absent) == 310")
change("assert len(words) == 16 and len(REUSES) == 1", "assert len(words) == 18 and len(REUSES) == 1")
change('EVIDENCE / "reverse-repair" / "selection.json"', 'EVIDENCE / "metadata" / "selection.json"')
change('EVIDENCE / "reverse-repair" / "families.xml"', 'EVIDENCE / "metadata" / "families.xml"')
change('and len(families) == 209', 'and len(families) == 175')
start = source.index('selection["inspection"] = {')
end = source.index("stroke_rows = ", start)
source = source[:start] + '''selection["inspection"] = {
    "completeFamiliesRead": 175, "initialPartsFullyRead": 7,
    "firstExpansionPartsFullyRead": 1, "secondExpansionPartsFullyRead": 1,
    "thirdExpansionPartsFullyRead": 1, "metadataSupplementNewFamilies": 0,
    "limits": "Complete pinned-family inspection, not frequency measurement or native acceptance.",
}
selection["limits"] = (
    "All175 complete families inspected, including spelling/reading restrictions and sense-local flags. "
    "No-match forms are discovery limits, not claims that a word does not exist."
)
candidates = json.loads((FILES / "b190-candidates.json").read_bytes())
assert candidates["baseCommit"] == BASE
assert candidates["dictionarySha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
assert candidates["results"]["虞"]["qualifyingCandidates"] == []
assert set(PRIORITY_EXCEPTIONS) == {"恐れ"}
external = json.loads((FILES / "b190-external-observations.json").read_bytes())
character_entries = {
    ch: dict(row, readings=row["on"] + row["kun"],
             additionalOutsideTable=row["outsideTable"])
    for ch, row in external["characterEntries"].items()
}
''' + source[end:]
change('    entry = families[eid]\n    spelling = spelling_for(c, word)',
       '    senses = SUPPORT_SENSES.get((c, word), senses)\n    entry = families[eid]\n    spelling = spelling_for(c, word)')
change('''        if not primary_tags:
            assert word == "薫風" and eid == "1247370" and word in PRIORITY_EXCEPTIONS
        assert not flags and not read_row.findall("re_inf")''',
       '''        assert primary_tags and not read_row.findall("re_inf")
        if (c, word) in RARE_SUPPORT_SPELLINGS:
            assert (c, word, spelling, eid, senses) == ("虞", "恐れ", "虞", "1236660", [2])
            assert flags == ["rarely used kanji form"] and not tags
        else:
            assert not flags''')
change('    if word in PRIORITY_EXCEPTIONS:\n        row["priorityException"]',
       '    if (c, word) in RARE_SUPPORT_SPELLINGS:\n        row["priorityException"]')
change('recognitionOnly=REUSES.get(word, {}).get("recognitionOnly", False))',
       'recognitionOnly=(c, word) in RARE_SUPPORT_SPELLINGS or REUSES.get(word, {}).get("recognitionOnly", False))')
change('    qualifier = " (rare recognition spelling)" if REUSES.get(word, {}).get("rare") else ""',
       '''    if (c, word) in RARE_SUPPORT_SPELLINGS:
        title = "risk of an unwanted event"
    qualifier = " (rare recognition spelling; usually kana)" if (c, word) in RARE_SUPPORT_SPELLINGS else ""''')
start = source.index('\n    links = {')
end = source.index('\ndispositions, projections, quiz_labels = ', start)
source = source[:start] + '''
    links = {
        "蛮勇": ("https://www.kanjipedia.jp/kotoba/0005783900", "Short model clause"),
        "衷心": ("https://www.kanjipedia.jp/kotoba/0004747700", "Short model clause"),
        "褐色": ("https://www.kanjipedia.jp/kotoba/0000980400", "Separate historical color word"),
        "折衷": ("https://www.kanjipedia.jp/kanji/0003987900", "Dividing sense of 折"),
    }
    if word in links:
        url, label = links[word]
        out[f"words/{word}.md"] += f"{label}: [Kanjipedia]({url}).\\n"

edit("words/いじめる.md",
     "The usual spelling is hiragana. 苛める and 虐める are dictionary spellings, but neither is needed to use this word.",
     "The usual spelling is hiragana. 苛める and 虐める are dictionary spellings, but neither is needed to use this word. "
     "In 虐める, [虐](../kanji/虐.md) writes いじ and める remains kana; "
     "this recognition spelling does not replace the usual kana form.")
''' + source[end:]
change("assert len(support) == 18 and len(supplementary) == 11",
       "assert len(support) == 19 and len(supplementary) == 13")
change("assert len(dispositions) == 19", "assert len(dispositions) == 25")
change('for row in all_mappings}) == 29', 'for row in all_mappings}) == 32')
start = source.index("ledger = {")
end = source.index('\nledger["sources"]["characterEntries"]', start)
source = source[:start] + '''ledger = {
    "schemaVersion": 1, "batch": "190", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B189 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes, "reusedDistractorChanges": {},
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Actual comparison articles and complete families support direct protections for aquatic-growth, mistreatment, captivity, fear/risk, balance, decline, blending, feelings and brown-color overlaps. Direct protections are not unrestricted Japanese substitution rules. The preliminary in-memory reading probe covers18 targets and1800 sampled draws; final rendered-tree proofs and independent review remain pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-190-jmdict-selection.json", "xml": "batch-190-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": "All175 complete families inspected in seven initial parts and three expansion parts. The metadata supplement added no family: 封建 was already in the inspected packet. All69 inventoried baseline kanji were read completely, plus 行 for its phonetic-component link and 日/口 for the reading-safe small-shape comparisons. All13 supplementary mapped kanji and the retained kanaいじめる article were inspected, together with actual linked/excluded comparison articles. This is author inspection, not independent review.",
        "externalEvidence": "batch-190-external-evidence.json",
        "strokeEvidence": "batch-190-stroke-evidence.json",
        "priorityDecision": "news2/spec2 qualify under issue60 comment7112026459. All18 new primary spellings have qualifying tags; no JLPT level is inferred. The exact虞 scan has zero qualifying target spellings. Only its explicitly rare alternate mapping uses the disclosed exception, with sense2, no transferred priority tags, and the ordinary kana recommendation preserved.",
        "priorityExceptions": PRIORITY_EXCEPTIONS,
        "readingSafetyAdditions": {
            "虐": ["いじ.める"],
            "褐": ["カチ", "かち", "かつ", "かちん"],
        },
        "readingSafetyEvidence": {
            "all": "Actual character headers plus complete pinned families supply supplementary safety inventories without changing frozen metadata.",
            "虐": "虐める1195140 writesいじ with虐; める remains kana. The retained primary article staysいじめる with an empty kanji array.",
            "虜": "1585420/とりこ covers captivity and enthrallment;2845719/りょ is a separate archaic word. 屠戮2843210/とりく does not establish a虜 spelling. ロ remains sourced character recognition.",
            "虞": "1236660 primary恐れ teaches senses1–2. The rare虞 mapping selects only sense2, risk, usually kana. Kanjipedia independently verifiesおそれ. Seven verbal readings remain frozen source-only metadata without invented models.",
            "蛮": "The actual Kanjipedia lexical page verifies蛮/えびす; separate夷/戎 and Ebisu-deity families do not transfer their spellings or identities.",
            "褐": "1208800/かっしょく is brown.2723690 preservesかちいろ/かついろ/かちんいろ for separate dark indigo, and2842922 preserves bare褐 readingsかち/かつ/かちん with its own senses. Actual lexical entries distinguish the color words and identifyカチ as go-on.",
        },
        "reuseDecisions": {
            "いじめる": "Primary spelling,いじめる,N4 and empty kanji array are unchanged. Only the explicit虐める recognition link is added; no duplicate article or priority-tag transfer.",
            "恐れ": "One primary article, not a duplicate虞 word file. The primary spelling maps恐 to both taught senses; the explicit rare虞 mapping uses sense2 only.",
            "directPairs": "Read actual English labels and ordinary secondary senses. Protect direct ambiguity without treating exclusions as a transitive topic clique.",
            "formation": "Cited Kanjipedia accounts remain distinct from modern-shape mnemonics. Older alternatives for藻 are preserved; simplified forms do not receive invented modern phonetic fields.",
            "hashConventions": "Raw Git bytes and normalized manifest hashes are distinct; inherited CRLF and final newlines are preserved.",
            "fontScope": "Do not copy the rare historical glyphs U+F936,U+470C,U+FA60 from source pages. Android#147 font work remains owner-directed after N1 completion.",
        },
        "authorCorrections": external["authorCorrections"],
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 918, "publishedN1Additions": 912,
        "n2Placements": 6, "undelivered": 310, "localUnreviewedDrafts": 10, "notStarted": 300,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Frozen虜/とりく and seven虞 verbal readings have no verified written model here; absence of evidence is not invalidity.",
        "Final quiz proofs and independent reviews are pending; the preliminary Python-port probe is not native execution.",
        "Android#147 remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}
''' + source[end:]
change('(EVIDENCE / "external-observations.json").read_text("utf-8")',
       '(FILES / "b190-external-observations.json").read_text("utf-8")')
change('set(previous["files"]) | {"kanji/態.md"}', 'set(previous["files"])')
change('"newWords": 16', '"newWords": 18')
for stale in ("b189", "batch-189", '"batch": 189', "薫風", "香り", "kanji/態.md", "209"):
    assert stale not in source, stale
compile(source, str(files / "b190-render-effective.py"), "exec")
(files / "b190-render-effective.py").write_text(source, "utf-8", newline="\n")
if sys.argv[1:] == ["--inspect-only"]:
    print("B190 renderer generated and syntax checked; no runtime writes.")
else:
    exec(compile(source, str(files / "b190-render-effective.py"), "exec"))
