"""Adapt the inspected exact-base renderer for the B185 spelling/sense boundaries."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import zipfile

files = Path(__file__).parent
refresh = sys.argv[1:] == ["--refresh"]
assert refresh or not sys.argv[1:]
if refresh:
    root = Path.cwd()
    ledger = json.loads((root / "docs/n1-sources/batch-185-progress.json").read_bytes())
    paths = {f"kanji/{c}.md" for c in ledger["membership"]}
    paths |= {f"strokes/{c}.json" for c in ledger["membership"]}
    paths |= {r["article"] for r in ledger["supportMappings"] if r["newArticle"]}
    paths |= {r["article"] for r in ledger["changedReusedPassages"]}
    paths |= {"manifest.json"} | {f"docs/n1-sources/batch-185-{name}" for name in (
        "membership.json", "progress.json", "jmdict-selection.json", "jmdict.xml",
        "external-evidence.json", "stroke-evidence.json")}
    actual = set(subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "ls-files", "-m", "-o", "--exclude-standard"]
    ).decode("utf-8").splitlines())
    assert actual == paths and len(paths) == 68
    assert not subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "diff", "--cached", "--name-only"]).strip()
    assert not ledger["runtimePublished"] and ledger["status"] == "unreviewed draft"
    archive_path = files / "b185-author-draft-before-reading-corrections.zip"
    assert not archive_path.exists()
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(paths):
            archive.writestr(name, (root / name).read_bytes())
    (files / "b185-author-draft-before-reading-corrections.json").write_text(json.dumps({
        "baseCommit": ledger["baseCommit"], "uncommittedDraft": True,
        "archiveSha256": hashlib.sha256(archive_path.read_bytes()).hexdigest(),
        "files": {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in sorted(paths)},
    }, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
source = (files / "b184-render-effective.py").read_text("utf-8")
source = source.replace("b184", "b185").replace("B184", "B185").replace("batch-184", "batch-185")
source = source.replace('"184"', '"185"').replace('"batch": 184', '"batch": 185')


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after)

if refresh:
    replace('previous = None\nassert not sys.argv[1:]\nassert not git("status", "--porcelain"), "Render requires the clean accepted base"',
            "previous = " + repr({"files": sorted(paths)}) + '\nassert sys.argv[1:] == ["--refresh"]')
    replace("for name in out:\n",
            'assert set(out) | set(binary) | {"manifest.json"} == set(previous["files"])\nfor name in out:\n')

replace("assert len(absent) == 370", "assert len(absent) == 360")
replace("assert len(words) == 17 and len(REUSES) == 1",
        "assert len(words) == 18 and len(REUSES) == 4")
replace('EVIDENCE / "final" / "selection.json"', 'EVIDENCE / "expanded" / "selection.json"')
replace('EVIDENCE / "final" / "families.xml"', 'EVIDENCE / "expanded" / "families.xml"')
replace('len(families) == 216', 'len(families) == 179')
replace('"completeFamiliesRead": 216, "initialPartsFullyRead": 9, "expansionPartsFullyRead": 1,',
        '"completeFamiliesRead": 179, "initialPartsFullyRead": 8, "expansionPartsFullyRead": 2,')
replace("All 216 complete families inspected,", "All 179 complete families inspected,")
replace("Kanjipedia independently verifies 祥い and 禅る.",
        "Kanjipedia independently verifies 窃む and 粛む.")
replace("recognitionOnly=word in REUSES", 'recognitionOnly=REUSES.get(word, {}).get("recognitionOnly", False)')
replace('    if word in {"硫黄"}:\n'
        '        row["readingAllocation"] = "Whole-word spelling and reading; no independent character reading is inferred."\n',
        "")
replace('    whole = " (whole-word reading)" if word in {"硫黄"} else ""', '    whole = ""')
replace('    qualifier = " (rare recognition spelling)"',
        '    if spelling != word:\n'
        '        title = REUSES.get(word, {}).get("supportGloss", title)\n'
        '    qualifier = " (rare recognition spelling)"')
start = source.index("\n\n    if word in WEBLIO_WORDS:")
end = source.index("\ndispositions, projections, quiz_labels", start)
source = source[:start] + '''

    links = {
        "窯": "https://www.kanjipedia.jp/kotoba/0006976300",
        "窯業": "https://www.kanjipedia.jp/kotoba/0006976500",
    }
    if word in links:
        out[f"words/{word}.md"] += f"Further reading: [Kanjipedia, {word}]({links[word]}).\\n"

edit("words/極める.md",
     "める is okurigana. The conjugation stem is 極め (きわめ).",
     "める is okurigana. The conjugation stem is 極め (きわめ).\\n\\n"
     "Rare 窮める (きわめる), written with [窮](../kanji/窮.md), is another spelling in the same "
     "dictionary family for the extreme/peak senses taught here. 窮 writes きわ "
     "and める remains kana. The spelling note does not change this article's primary "
     "極める identity or merge it with 究める (きわめる), investigate thoroughly.")
edit("words/個所.md",
     "箇 is an alternative first character; it has no separate card here.",
     "[箇](../kanji/箇.md) is the alternative first character in 箇所 (かしょ), "
     "also using カ. Both spellings refer to the same word; this article keeps 個所 "
     "as its primary spelling.")
edit("words/厚い.md",
     "The spelling 篤い occurs in some figurative uses, but 厚い is the spelling to learn for physical thickness.",
     "The spelling [篤](../kanji/篤.md)い (あつい) shares the warmhearted or kind sense, "
     "not physical thickness. For example, 友情に篤い (ゆうじょうにあつい) describes "
     "devotion to one's friends. A separate dictionary sense of 篤い describes serious "
     "illness; it is restricted to that spelling. In both spellings the kanji writes あつ "
     "and い remains kana. Keep 厚い for a physically thick book.")
edit("words/厚い.md",
     "entry 1275320, senses 1–2.",
     "entry 1275320, senses 1–2; spelling note also covers sense 3, restricted to 篤い. "
     "Recognition: [Kanjipedia, 篤い](https://www.kanjipedia.jp/kotoba/0005311500).")
edit("words/ねばねば.md",
     "## Synonyms and antonyms",
     "## How the kanji combine\\n\\n"
     "The word is usually written in kana. Rare 粘々 and 粘粘 are "
     "dictionary-listed spellings: [粘](../kanji/粘.md) supplies ねば and 々 repeats the preceding character. "
     "These are recognition spellings, not a reason to replace the usual ねばねば.\\n\\n"
     "## Synonyms and antonyms\\n\\n"
     "[粘る](粘る.md) (ねばる) describes being sticky and also, figuratively, persisting.")
''' + source[end:]
replace("including the explicitly mapped rare spelling of the reused kana article.",
        "including the exact alternate spellings and selected senses of all four reuses.")
replace("assert len(support) == 18 and len(supplementary) == 17",
        "assert len(support) == 22 and len(supplementary) == 20")
replace("assert len(dispositions) == 26", "assert len(dispositions) == 27")
replace('assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 35',
        'assert len({(row["kanji"], row["article"]) for row in all_mappings}) == 42')
replace("Next ten absent Joyo rows after the verified B183 receipt;",
        "Next ten absent Joyo rows after the verified B184 receipt;")
start = source.index('    "sources": {')
end = source.index('    "accounting": {', start)
sources = {
    "dictionaryPin": "continuation-20261201-inputs.json",
    "dictionaryChecks": "All 179 complete families inspected in eight initial and two expansion parts, including restrictions and sense-local flags. All twenty mapped baseline kanji, four reused word articles and actual comparison articles were read.",
    "externalEvidence": "batch-185-external-evidence.json",
    "strokeEvidence": "batch-185-stroke-evidence.json",
    "priorityDecision": "news2/spec2 qualify under issue #60 comment 7112026459, including 窯業 and 篤志家. New support articles have no guessed JLPT level.",
    "readingSafetyAdditions": {
        "窃": ["ひそ.かに"], "窒": ["ふさ.がる"], "窮": ["グ", "グウ", "キョ"],
        "竜": ["リン"], "箇": ["つ"], "簿": ["ホ"], "粘": ["デン"],
    },
    "readingSafetyEvidence": {
        "窃": "Actual Kanjipedia adverb 窃かに has ひそ-かに, in addition to frozen adjectival ひそ.か.",
        "窒": "Actual Kanjipedia character header records ふさがる; this is additional reading-inventory evidence, not a new selected word article.",
        "窮": "Conservative sensitivity inventory from the explicitly attributed Wiktionary panel returned within Weblio, not Daijisen or Kanjipedia. These are not promoted to frozen metadata or learner practice.",
        "竜": "Actual Kanjipedia header records リン. ロウ/いせ inventory repetitions are not independent lexical corroboration; irregular whole-word 竜蝦 is not used to invent a productive character allocation.",
        "箇": "Complete pinned 2220330 records rare 箇/つ as a bound native counter. No new kun metadata or practice row is added.",
        "簿": "Actual Kanjipedia header records ホ. Historical 名簿/みょうぶ remains a whole-word record, not an inferred character reading.",
        "粘": "Actual Kanjipedia header records デン. Whole-word 粘土 alternatives are not allocated to individual characters.",
    },
    "reuseDecisions": {
        "極める": "Primary spelling, reading and existing senses preserved. Rare 窮める1591970 supports senses1-2, not the separate きめる verb or unrestricted 究める meanings.",
        "個所": "N2 primary 個所 and kanji array [個, 所] preserved. Qualifying 箇所1590250 supports カ in the same explicitly taught word, not a separate duplicate article.",
        "厚い": "N5 physical-thickness identity preserved. Alternate 篤い maps only shared kindness sense2; its distinct illness sense3 is explained, and the support-cell gloss is not 'thick'.",
        "ねばねば": "Primary kana spelling, reading and empty kanji array preserved. Rare 粘々 and 粘粘 are explained without implying that every use visibly forms threads.",
        "falseCandidate": "Existing ここ1288810 is not 個々/箇々/箇箇1593190. Shared pronunciation does not establish coverage.",
        "sourceOnly": "All27 frozen rows retained; no modern words manufactured for キョウ, ロウ or スク. いせ is tied only to qualified inventory and irregular whole-word evidence.",
        "radical": "竜 retains frozen 立117; the prose discloses Kanjipedia's 龍212 indexing rather than silently correcting the metadata.",
        "alternateReadings": "竜1629170 and 粘土1469760 alternatives retain sense/spelling restrictions. Separate historical 名簿2639540 is distinguished from modern1531830.",
        "missingFutureCards": "No 膜 for 粘膜 or 塞 as an exclusion target is introduced. Absent IDs are not allowed in runtime exclusions.",
        "baselineGlyph": "Reused 危 already contains U+353E; preserve it rather than changing published teaching to evade the separate font task. No new rare Han glyph is intended.",
        "primaryDragonReading": "The unpublished 竜 article selects ordinary native たつ, sense1 of1629170; りゅう remains explicitly accepted and supports the on-reading question through 恐竜. Only the spelling has the qualifying news1 tag for たつ; no reading-priority or frequency claim is made. The retained current-selector port showed りょう as a wrong option for the initial りゅう draft, but not for たつ in the inspected full corpus. This is bounded content selection, not an app fix or arbitrary-pool guarantee.",
        "curatedChoices": "Three available Starter comparison cards replace incomplete reading-choice sets for 窮, 竜, 簿 and 粘. Full/Starter/one-holder checks must confirm the observed exposure is removed; extra dictionary readings remain outside frozen metadata, not erased.",
        "legacyLint": "The retained linter recognizes only a word's primary kanji array and warns for selected 箇所 linked to primary 個所. Preserve that raw warning and validate the explicit alternate spelling, shared sense and reading with the canonical batch auditor; do not corrupt the primary array to silence it.",
    },
}
source = source[:start] + '    "sources": ' + repr(sources) + ',\n' + source[end:]
replace('"publishedPendingRecordsWithCards": 858, "publishedN1Additions": 852',
        '"publishedPendingRecordsWithCards": 868, "publishedN1Additions": 862')
replace('"undelivered": 370, "localUnreviewedDrafts": 10, "notStarted": 360',
        '"undelivered": 360, "localUnreviewedDrafts": 10, "notStarted": 350')
replace('"newWords": 17, "reusedWords": 1', '"newWords": 18, "reusedWords": 4')
effective = files / "b185-render-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
