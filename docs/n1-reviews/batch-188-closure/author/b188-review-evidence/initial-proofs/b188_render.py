"""Adapt the inspected renderer, replacing all batch-specific teaching/evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187-render-effective.py").read_text("utf-8")
source = source.replace("b187", "b188").replace("B187", "B188").replace("batch-187", "batch-188")


def replace(before, after):
    global source
    assert source.count(before) == 1, (before, source.count(before))
    source = source.replace(before, after)


replace("ADDITIONAL_IDS, BASE, COMMON_EXTRA,", "ADDITIONAL_IDS, BASE, CARD_EXTRA_FORMS, COMMON_EXTRA, WORD_EXTRA_FORMS,")
replace("assert len(absent) == 340", "assert len(absent) == 330")
source = source.replace('EVIDENCE / "final"', 'EVIDENCE / "expanded"')
replace('"expansionPartsFullyRead": 1', '"expansionPartsFullyRead": 2')
replace(
    '"Exact-query no-matches are not assertions of nonexistence. 耐震工事 is an author-written productive compound, not a claimed JMdict headword; complete 耐震 and 工事 entries are retained."',
    '"Exact-query no-matches are not assertions of nonexistence. 舗く has separately inspected Kanjipedia evidence, not a claimed JMdict family."',
)
replace(
    '    refs = reference_ids(body, {eid} | set(ADDITIONAL_IDS.get(word, [])))',
    '    refs = reference_ids(body, {eid} | set(ADDITIONAL_IDS.get(word, [])))\n'
    '    refs.update(e for form in WORD_EXTRA_FORMS.get(word, []) for e in selection["requestedForms"][form])',
)
start = source.index('    links = {')
end = source.index('\ndispositions, projections, quiz_labels = [], [], {}', start)
source = source[:start] + r'''
    links = {
        "胞子": "https://www.kanjipedia.jp/kotoba/0006372200",
        "脅かす": "https://www.kanjipedia.jp/kotoba/0001513700",
        "脚本": "https://www.kanjipedia.jp/kotoba/0001353400",
        "行脚": "https://www.kanjipedia.jp/kotoba/0002173100",
    }
    if word in links:
        out[f"words/{word}.md"] += f"Further reading: [Kanjipedia, {word}]({links[word]}).\n"

edit("words/肝.md",
     "The common dictionary family also contains 胆, but its reading たん is restricted to that spelling, not 肝. Learn 肝 as きも here. A food discussion, a fixed expression and an explanation of a key point can activate different senses of the same word.",
     "[胆](../kanji/胆.md) (きも) is another spelling in the shared dictionary "
     "family; this article maps it specifically to courage or nerve, sense 2. "
     "The primary spelling and examples above remain 肝, rather than a rule "
     "that every 肝 expression can be respelled 胆. Kanjipedia also records "
     "a gallbladder sense for 胆. The reading たん is restricted to 胆, not 肝. "
     "A food discussion, a fixed expression and an explanation of a key point "
     "can activate different senses of 肝.")
edit("words/肝.md",
     "Further reading: [Kanjipedia, 肝](https://www.kanjipedia.jp/kotoba/0001033400).",
     "Further reading: [Kanjipedia, 肝](https://www.kanjipedia.jp/kotoba/0001033400); "
     "[胆/きも](https://www.kanjipedia.jp/kotoba/0004596800).")
edit("words/おどかす.md",
     "脅かす is the written form of おどかす. There is only one kanji, not a multi-character compound. The kana headword keeps `kanji: []`; the alternative spelling does not change that metadata.",
     "脅かす is a written form of おどかす: [脅](../kanji/脅.md) "
     "writes おど, followed by the kana かす. There is only one kanji, "
     "not a multi-character compound. This article keeps its kana headword "
     "and empty primary kanji list; the explicit alternative does not "
     "rename the word.")
edit("words/おどかす.md",
     "脅す (おどす) overlaps in threatening.",
     "[脅す](脅す.md) (おどす) overlaps in threatening.")
edit("words/おどかす.md",
     "The spelling 脅かす also represents a different dictionary entry read おびやかす, including threatening or endangering something such as peace.",
     "The spelling [脅かす](脅かす.md) also represents a different "
     "dictionary entry read おびやかす, including frightening/intimidating "
     "and threatening or endangering something such as peace.")
edit("words/足.md",
     "- Close: 脚 あし (leg), 足首 あしくび (ankle).",
     "- Close: [脚](../kanji/脚.md) あし (leg; supporting leg), 足首 あしくび (ankle).")
edit("words/足.md",
     "足 covers both \"foot\" and \"leg\" in everyday speech. 脚 (あし) is also used for a person's legs and the legs of tables or chairs.",
     "足 covers both \"foot\" and \"leg\" in everyday speech. 脚 (あし) "
     "is also used for a person's legs and the legs of tables or chairs. "
     "Here the explicit 脚 mapping is limited to that leg/support branch, "
     "not the means-of-transport sense, which JMdict restricts to 足. "
     "The English foot/leg contrast is not a rigid Japanese spelling rule.")
edit("kanji/足.md",
     "Japanese separates 足 (foot and leg, from ankle or thigh down) from 脚 きゃく (leg, as of a table or a limb in formal usage); 足 is the ordinary word. Use 足す for adding numbers.",
     "足 and [脚](脚.md) can both write あし. 足 covers feet and legs "
     "in ordinary usage, including crossing one's legs; 脚 is also used "
     "for a person's legs and furniture supports. Do not turn the English "
     "foot/leg distinction into an absolute spelling rule. キャク is an "
     "on reading of 脚, used for example in the chair counter, not a "
     "replacement for every あし. Use 足す for adding numbers.")
last = original("kanji/足.md").rstrip().splitlines()[-1]
edit("kanji/足.md", last, last + "\n\nUsage contrast: "
     "[Kanji Cafe, newspaper usage discussion](https://www.kanjicafe.jp/detail/9740.html). "
     f"Reading evidence: {JM}, entries 1404630 and 2083950.")
edit("kanji/行.md",
     "| アン | on | 行脚 あんぎゃ, 行灯 あんどん (rare, from older Chinese readings) |",
     "| アン | on | [行脚](../words/行脚.md) あんぎゃ — pilgrimage; walking tour; 行灯 あんどん — paper-covered lamp |")
edit("kanji/威.md",
     "beside the main spelling 脅す; no word article yet, not selected for questions here",
     "beside the main spelling [脅す](../words/脅す.md); retained but not selected for questions here")
edit("kanji/炎.md",
     "| エン | on | 胃炎 いえん — gastritis; gastric catarrh; no word article yet, not selected for questions here |",
     "| エン | on | [肺炎](../words/肺炎.md) はいえん — pneumonia; 炎 supplies エン. This existing card still does not select エン for questions. |")
edit("kanji/炎.md",
     "エン is shown with a dictionary example and is not asked here;",
     "エン is now illustrated by the linked 肺炎 article but is not asked here;")
''' + source[end:]
replace(
    "    refs = reference_ids(text, refs)",
    '    refs = reference_ids(text, refs)\n'
    '    refs.update(e for form in CARD_EXTRA_FORMS.get(c, []) for e in selection["requestedForms"][form])',
)
replace("assert len(support) == 23 and len(supplementary) == 18",
        "assert len(support) == 23 and len(supplementary) == 16")
replace('assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 41',
        'assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 39')
replace("assert len(dispositions) == 25", "assert len(dispositions) == 19")
replace('"schemaVersion": 1, "batch": "187", "selectionBase": BASE, "baseCommit": BASE,',
        '"schemaVersion": 1, "batch": "188", "selectionBase": BASE, "baseCommit": BASE,')
start = source.index("ledger = {")
end = source.index('\nout["docs/n1-sources/batch-188-membership.json"]', start)
source = source[:start] + r'''
ledger = {
    "schemaVersion": 1, "batch": "188", "governingIssue": 60, "base": BASE,
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "membership": MEMBERS,
    "drafted": MEMBERS, "runtimePublished": False, "status": "unreviewed draft",
    "selectionReason": "Next ten absent Joyo rows after the verified B187 receipt; no name-use or out-of-scope constituents added.",
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in all_mappings],
    "changedReusedPassages": changes,
    "wordQuizAudit": {
        "directExclusions": [{"word": word, "exclude": value[6]} for word, value in words.items()],
        "evidence": "Direct draft meaning comparisons from complete pinned families and actual articles; bounded option proofs and independent review pending.",
    },
    "kanjiQuizAudit": {"directExclusions": [{"kanji": c, "exclude": value[2]} for c, value in cards.items()]},
    "dictionaryPackets": [{"selection": "batch-188-jmdict-selection.json", "xml": "batch-188-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz_labels,
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": "All 242 complete families inspected in ten initial parts and two bounded expansion parts, including spelling/reading restrictions and sense-local flags. All mapped baseline constituent cards, three accepted reused words and actual linked/excluded comparison articles were read.",
        "externalEvidence": "batch-188-external-evidence.json",
        "strokeEvidence": "batch-188-stroke-evidence.json",
        "characterEntries": character_entries,
        "priorityDecision": "news2/spec2 qualify under issue60 comment7112026459, including the selected 胞子 spelling and reading. New support articles carry no inferred JLPT level.",
        "readingSafetyAdditions": {
            "胆": ["トウ"], "胎": ["はら.む"], "胞": ["はら"], "胴": ["トウ"],
            "脅": ["おび.える"], "膜": ["バク"], "舗": ["フ", "みせ", "し.く"],
        },
        "readingSafetyEvidence": {
            "all": "Actual Kanjipedia reading headers and applicable complete JMdict families ground the supplemental recognition inventory. It neither changes frozen metadata nor proves present-day frequency.",
            "胎": "胎む1611300 is a rare spelling of a usually-kana word; neither qualification is dropped.",
            "胞": "胞衣/えな and 同胞/はらから are whole-word readings, not new constituent readings. 細胞1295740 recognizes さいぼう andさいほう, so its drafted word quiz is withdrawn after the modeled selector generated the latter as wrong. Recognition text preserves both; 胞子 supports the same frozen ホウ key.",
            "脅": "1578070/おどかす and1578075/おびやかす overlap in frightening/intimidating, but are not unrestricted substitutes. おど.す andおど.かす share one normalizedおど key.",
            "脚": "行脚1281900 is あんぎゃ, not the search-only spelling in the separate 行き足2864722 family. 脚気1226820 illustrates frozen カク with sound change; it is unprioritized, not asserted rare.",
            "腸": "1428960/ちょう,2863260/はらわた and2863261/わた are separate families. Both native families are usually-kana; unprioritized spellings remain source-only without a fabricated exception.",
            "舗": "舗く has actual Kanjipedia evidence but no exact pinned family;1497020/敷く does not establish that spelling. 老舗1585290/しにせ is whole-word, whereas2864063/ろうほ is a separate formal/literary family. Frozen 人9 is preserved despite Kanjipedia's 舌135 indexing."
        },
        "reuseDecisions": {
            "肝": "Primary spelling,きも,kanji[肝] and all examples retained; alternate胆/きも1214630 maps only courage sense2, not unrestricted respelling of anatomical or crux examples.",
            "おどかす": "N2 kana primary identity and empty kanji array retained; explicit脅かす1578070 senses1-2 explains おど plus かす. Separateおびやかす gets its own article.",
            "足": "N5 word identity and [足] retained; explicit脚1404630 maps only leg/support sense2, not transport sense6 restricted to足. The dependent kanji足 contrast no longer asserts a rigid English foot/leg spelling partition or treatsきゃく as the default native leg reading.",
            "rejectedHomophones": "Existingはい/yes andどう/how are not the 肺/lung and胴/torso identities. 空胴 is search-only and not selected support.",
            "deferredWordQuiz": "細胞 is retained as recognition text, not a runtime word article: generatedさいほう is a valid alternate in1295740. This is a current selector limitation, not missing priority or dictionary evidence, and no kanji reading or batch member is dropped.",
            "baselineCuration": "炎's existing emptyquizOnyomi and威's existing emptyquizKunyomi are preserved despite new related article links. 行's unsupported blanket rarity label is removed from the touchedアン row.",
            "directPairs": "Each direct exclusion is considered independently against actual labels and ordinary secondary senses, not a transitive topic clique. Mirrored new-new declarations are stored once.",
            "hashConventions": "Raw Git-blob SHA256 and canonical manifest SHA256 are separately named. Manifest hashing normalizes CRLF; inherited line endings are preserved.",
            "fontScope": "No new rare Han codepoints are intended. Existing Android#147 gaps remain for the owner-directed post-N1 font task.",
            "legacyLintBoundary": "Current batch audit and strict new-article lint have no errors. Three legacy primary-array warnings for胆/肝,脅/おどかす and脚/足 are verified by the current spelling/sense auditor. Exact-base scope retains five inherited errors and69 warnings; the raw combined report remains red.",
            "legacyReadingOptionsBoundary": "The raw reading_options report retains one static膜/ばく HIT and no sampled problem. Its analyse function includes fallback candidates even when all three slots are filled. b188-reading-reconciliation.json verifies all eight curated outcomes, six exact pools,22 one-holder pools and600 sampled draws. This scoped false positive is not relabeled a successful raw run or native execution."
        },
        "authorCorrections": json.loads((EVIDENCE / "external-observations.json").read_bytes())["authorCorrections"],
    },
    "accounting": {
        "frozenPendingRecords": 1228, "publishedPendingRecordsWithCards": 898, "publishedN1Additions": 892,
        "n2Placements": 6, "undelivered": 330, "localUnreviewedDrafts": 10, "notStarted": 320,
        "overallN1TaskComplete": False,
    },
    "limits": [
        "Unpublished, unreviewed draft; not native-speaker, phone or Android acceptance.",
        "Dictionary restrictions and whole-word exceptions are explicit; source-backed extra readings do not alter frozen metadata.",
        "Quiz proofs and independent reviews are pending; no native execution is claimed.",
        "Android#147's existing rare-glyph compatibility gap remains separate. Package limits, not legacy ZIP aggregates, are hard gates.",
    ],
}
''' + source[end:]
replace('"batch": 187, "kanji": 10, "newWords": 20, "reusedWords": 3,',
        '"batch": 188, "kanji": 10, "newWords": 20, "reusedWords": 3,')
replace(
    '    assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"])',
    '    assert set(previous["files"]) - (set(out) | set(binary) | {"manifest.json"}) == {"words/細胞.md", "kanji/細.md"}\n'
    '    assert (set(out) | set(binary) | {"manifest.json"}) <= set(previous["files"])',
)
replace(
    'print(dump({',
    'if previous:\n'
    '    (ROOT / "kanji/細.md").write_bytes(git("show", BASE + ":kanji/細.md"))\n'
    '    (ROOT / "words/細胞.md").unlink()\n'
    'print(dump({',
)
replace('"retireAfterRender": [],',
        '"retireAfterRender": ["words/細胞.md"], "restoredBaseline": ["kanji/細.md"],')
assert "b187" not in source and "batch-187" not in source
(files / "b188-render-effective.py").write_text(source, "utf-8", newline="\n")
exec(compile(source, str(files / "b188-render-effective.py"), "exec"))
