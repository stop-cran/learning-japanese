"""Adapt the exact-base renderer for B186 without inheriting B185 exceptions."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185-render-effective.py").read_text("utf-8")
source = source.replace("b185", "b186").replace("B185", "B186").replace("batch-185", "batch-186")
source = source.replace('"185"', '"186"').replace('"batch": 185', '"batch": 186')


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after)


start = source.index("previous = ")
end = source.index("\nindex = ", start)
source = source[:start] + (
    'previous = None\n'
    'if sys.argv[1:]:\n'
    '    assert sys.argv[1:] in (["--refresh"], ["--refresh", "six-options"])\n'
    '    label = sys.argv[2] if len(sys.argv) > 2 else "before-corrections"\n'
    '    capture = json.loads((FILES / f"b186-author-draft-{label}.json").read_bytes())\n'
    '    assert capture["baseCommit"] == BASE\n'
    '    for name, digest in capture["files"].items():\n'
    '        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name\n'
    '    actual = set(git("-c", "core.quotepath=false", "ls-files", "-m", "-o", "--exclude-standard").decode("utf-8").splitlines())\n'
    '    assert actual == set(capture["files"])\n'
    '    previous = {"files": list(capture["files"])}\n'
    'else:\n'
    '    assert not git("status", "--porcelain"), "Render requires the clean accepted base"'
) + source[end:]
replace("assert len(absent) == 360", "assert len(absent) == 350")
replace("assert len(words) == 18 and len(REUSES) == 4",
        "assert len(words) == 19 and len(REUSES) == 3")
replace("len(families) == 179", "len(families) == 214")
replace('"completeFamiliesRead": 179, "initialPartsFullyRead": 8, "expansionPartsFullyRead": 2,',
        '"completeFamiliesRead": 214, "initialPartsFullyRead": 7, "expansionPartsFullyRead": 4,')
replace("All 179 complete families inspected,", "All 214 complete families inspected,")
replace("Kanjipedia independently verifies 窃む and 粛む.",
        "Kanjipedia independently verifies 罷る; same-reading 負かる is not that word.")
start = source.index("\n\n    links = {")
end = source.index("\ndispositions, projections, quiz_labels", start)
source = source[:start] + '''

    links = {
        "糾弾": "https://www.kanjipedia.jp/kanji/0001395300",
        "紡績": "https://www.kanjipedia.jp/kotoba/0006439700",
        "紳士": "https://www.kanjipedia.jp/kotoba/0003638000",
        "罷免": "https://www.kanjipedia.jp/kotoba/0005849500",
    }
    if word in links:
        out[f"words/{word}.md"] += f"Further reading: [Kanjipedia, {word}]({links[word]}).\\n"

edit("words/茂る.md",
     "繁る is another dictionary spelling.",
     "繁る (しげる) is another spelling in the same dictionary family, "
     "with [繁](../kanji/繁.md) writing しげ and る remaining in kana. "
     "It is not marked rare in that entry.")
edit("words/煩雑.md",
     "繁雑 (はんざつ) is another dictionary spelling of this family.",
     "繁雑 (はんざつ) is another spelling of this same dictionary family; "
     "[繁](../kanji/繁.md) supplies ハン and 雑 ザツ. The alternate spelling is not marked rare. "
     "This article keeps 煩雑 as its primary spelling.")
edit("words/辞める.md",
     "employment or role-related meaning.",
     "employment or role-related meaning.\\n\\n"
     "罷める (やめる) is another dictionary spelling in this job-leaving "
     "family; [罷](../kanji/罷.md) writes や and める remains kana. It is not marked rare in the pinned "
     "entry. This does not make it an unrestricted replacement for 止める in every "
     "action-stopping sense; the primary spelling here remains 辞める.")
edit("kanji/績.md",
     "the character does not say whether the results are good or bad.",
     "the character does not say whether the results are good or bad.\\n\\n"
     "In [紡績](../words/紡績.md) (ぼうせき), textile spinning, 績 instead contributes "
     "spinning thread, a separate sense recorded by "
     "[Kanjipedia](https://www.kanjipedia.jp/kanji/0003979200). "
     "Do not insert the achievement gloss into that compound.")
edit("kanji/弾.md",
     'The other kanji in the common words is [劾](劾.md), "censure; impeach," in 弾劾.',
     'The other kanji in the common words are [劾](劾.md), "censure; impeach," in 弾劾, '
     'and [糾](糾.md), "entangle; investigate," in [糾弾](../words/糾弾.md) '
     '(きゅうだん), censure or denunciation.')
edit("kanji/信.md",
     "What is believed must be supplied by the word or sentence around the character.",
     "What is believed must be supplied by the word or sentence around the character.\\n\\n"
     "Not every compound concerns belief: 通信 (つうしん) means communication or "
     "transmission, and [通信網](../words/通信網.md) (つうしんもう) a communications network. "
     "These are whole-word meanings, not a reason to translate every 信 as trust.")
''' + source[end:]
replace("including the exact alternate spellings and selected senses of all four reuses.",
        "including the exact alternate spellings and selected senses of all three reuses.")
replace("assert len(support) == 22 and len(supplementary) == 20",
        "assert len(support) == 23 and len(supplementary) == 19")
replace("assert len(dispositions) == 27", "assert len(dispositions) == 22")
replace("Next ten absent Joyo rows after the verified B184 receipt;",
        "Next ten absent Joyo rows after the verified B185 receipt;")
start = source.index('    "sources": {')
end = source.index('    "accounting": {', start)
sources = {
    "dictionaryPin": "continuation-20261201-inputs.json",
    "dictionaryChecks": "All214 complete families inspected in seven initial and four expansion parts, including restrictions and sense-local flags. All19 mapped baseline kanji, three accepted reused words, the rejected same-spelling/reading candidates and actual linked/excluded comparison articles were read.",
    "externalEvidence": "batch-186-external-evidence.json",
    "strokeEvidence": "batch-186-stroke-evidence.json",
    "priorityDecision": "news2/spec2 qualify under issue60 comment7112026459, including 糾弾 and 紡ぐ. New support articles carry no guessed JLPT level.",
    "readingSafetyAdditions": {
        "糾": ["あざな.う"], "紋": ["ブン", "あや"],
        "紛": ["みだ.れる", "まが.う", "まぐ.れ"],
        "紡": ["ホウ"], "累": ["しば.る", "かさ.ねる", "かさ.なる", "しきり.に", "わずら.わす"],
        "紳": ["おおおび"], "網": ["ボウ"], "繁": ["わずら.わしい"],
        "繊": ["チン", "ほそ.い", "ちい.さい", "しな.やか"],
        "罷": ["つか.れる", "まか.る", "や.む"],
    },
    "readingSafetyEvidence": {
        "all": "The ten actual Kanjipedia headers provide the additional inventories; dots express spelling boundaries and are normalized only for quiz sensitivity. These do not modify frozen metadata or prove present-day frequency.",
        "糾": "Complete pinned2007160 independently verifies 糾う/あざなう.",
        "紛": "1611590's まぐれ is a separate luck family from1640840's まぎれ suffix. Ordinary 紛らわす1505000 is retained despite its untagged spelling.",
        "繁": "Pinned2765890 and2012010 verify しげく and 足しげく; the former is usually kana. Kanjipedia's header need not duplicate every frozen row.",
        "罷": "Rare 罷む1310640 independently supplies やむ; it does not support frozen やめる. Kanjipedia verifies independent 罷る, whereas the matching phonetic query 負かる2854284 concerns price reduction. Historical phonetic discussion is not silently promoted to an extra ハイ reading.",
    },
    "reuseDecisions": {
        "茂る": "Primary spelling, N2 level, しげる reading and [茂] array preserved. Alternate 繁る1533740 is untagged, not rare.",
        "煩雑": "Primary identity and [煩,雑] array preserved. Alternate 繁雑1481970 supports the same sense and はんざつ reading, without a duplicate article or rarity assertion.",
        "辞める": "Primary N3 identity and [辞] array preserved. Alternate 罷める1318950 is limited to job/role leaving, not unrestricted 止める or the separate 止む.",
        "rejected文": "Existing 文1505090 is ぶん/sentence, not 紋/文1957010's もん/crest. No identity or level is repurposed.",
        "rejectedもう": "Existing もう1012480 is an adverb, not 網2434690's bound network suffix. 通信網 provides direct on-reading support.",
        "unselected止む": "The rare 罷む spelling is genuinely in1310640, but its やむ reading does not cover the frozen や.める row. It remains a disclosed additional safety reading rather than a mapped support article.",
        "sourceOnly": "All22 frozen rows remain. Seven source-only rows and the extra inventory retain exact lexical and spelling boundaries; no lack of priority is translated as rarity.",
        "nativeNetSupport": "網戸 supplies useful practical あみ support and explicit と-to-ど voicing, alongside 通信網 for モウ. No unsupported frequency or observed app-bug claim motivates the selection.",
        "missingFutureCards": "No 羅,膜,頻 or溜 card is introduced. Existing word articles with an absent constituent remain usable word comparisons; absent glyph IDs are not new exclusions.",
        "baselineGlyph": "Reused 績 and細 retain U+2EAF. No new checked rare Han is intended; this is not font acceptance.",
        "directPairs": "Each direct exclusion is considered independently against current displayed labels and ordinary secondary senses. In particular 糾弾/切る and罷免/切る are separate pairs, and紛らす/散らす guards the latter's attention-diverting sense.",
        "hashConventions": "Raw Git-blob SHA256 and canonical manifest SHA256 are separately named. Manifest hashing normalizes CRLF to LF; inherited line endings are preserved.",
        "curatedChoices": "Exactly three distinct Starter comparison cards are used for 紋, 紛, 網 and 繊. Their simple shapes are compared explicitly, while closer thread-side comparisons remain in Notes. Full, Starter and one-holder checks are required; no arbitrary-pool safety is inferred.",
    },
}
sources["authorCorrections"] = [
    "The initial draft's linked constituent interrupted the literal alternate spellings 繁る,繁雑,罷める. Each now appears as a complete word beside its separate constituent link; source identities and shared senses are unchanged.",
    "The initial retained reading ports exposed 紋/ブン,紛/みだれる,網/ボウ,繊/チン in named small pools. Original target bytes and raw logs are preserved for two-state comparison.",
    "An intermediate six-distractor attempt eliminated those exposures but failed the exact-three N1 batch contract. The intermediate bytes/logs are preserved. Three Starter choices replace it without weakening validation or changing frozen readings.",
]
source = source[:start] + '    "sources": ' + repr(sources) + ',\n' + source[end:]
replace('"publishedPendingRecordsWithCards": 868, "publishedN1Additions": 862',
        '"publishedPendingRecordsWithCards": 878, "publishedN1Additions": 872')
replace('"undelivered": 360, "localUnreviewedDrafts": 10, "notStarted": 350',
        '"undelivered": 350, "localUnreviewedDrafts": 10, "notStarted": 340')
replace('"newWords": 18, "reusedWords": 4', '"newWords": 19, "reusedWords": 3')
replace('assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"])\n',
        'if previous:\n    assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"])\n')
effective = files / "b186-render-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
