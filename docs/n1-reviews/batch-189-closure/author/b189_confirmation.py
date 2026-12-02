"""Bind the revised B189 sample and complete sources to original-reviewer confirmation."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b186_confirmation.py").read_text("utf-8")
source = source.replace("b186", "b189").replace("B186", "B189").replace("batch-186", "batch-189")


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace('len(trace["completeSharedArticlesVerified"]) == 29',
        'len(trace["completeSharedArticlesVerified"]) == 26')
replace('len(changed) == 14', 'len(changed) == 13')
replace('len(new_articles) == 29 and len(reused) == 22',
        'len(new_articles) == 26 and len(reused) == 11')
replace('len(ledger["requiredReciprocalPairs"]) == 42',
        'len(ledger["requiredReciprocalPairs"]) == 29')
replace('comparisons = ["words/溶け込む.md", "words/浸る.md", "words/凝る.md",\n'
        '               "words/対立.md", "words/通信.md", "words/止む.md"]',
        'comparisons = ["words/中心.md", "words/最近.md", "words/香水.md",\n'
        '               "words/船.md", "words/舟.md"]')
replace('len(entries) == 218', 'len(entries) == 211')
replace('len(index) == 218', 'len(index) == 211')
replace('    "focusedEntryLocations": {key: index[key] for key in (',
        '    "originalCharacterEntries": ledger["sources"]["characterEntries"],\n'
        '    "focusedEntryLocations": {key: index[key] for key in (')
replace(
    '"1239070", "1362570", "1410290", "1546090", "1505010", "1505040",\n'
    '        "1320660", "1376630", "1610220", "1957080", "1685060", "1849240",\n'
    '        "1364950", "1364970"',
    '"1365010", "1475450", "1517760", "1549400", "1578885", "1589820",\n'
    '        "1589830", "1214740", "1214760", "1247370", "2464550", "1208780",\n'
    '        "1695530", "1424550", "1293780", "2004710", "1602800", "2146300",\n'
    '        "1283060", "1517740", "2073750"')
replace('manifest["verifiedRuntimeHashes"] == 10726', 'manifest["verifiedRuntimeHashes"] == 10842')
replace('"total 10727 files"', '"total 10843 files"')
replace('assert not local["newArticleLintErrors"] and not local["newArticleLintWarnings"]',
        'assert len(local["newArticleLintErrors"]) == 18\n'
        'assert len(local["verifiedLegacyStructureErrors"]) == 10\n'
        'assert len(local["newArticleLintWarnings"]) == len(local["verifiedLegacyAliasWarnings"]) == 1')
replace('{"errors": 14, "warnings": 76}', '{"errors": 2, "warnings": 43}')
replace('{"errors": 14, "warnings": 71}', '{"errors": 2, "warnings": 39}')
replace(
    '"Raw exit1:14 inherited errors and71 remaining warnings, versus14/76 at the exact base. New articles clean."',
    '"Raw exit1:20 errors and40 warnings. Eighteen new errors reflect the retained obsolete fixed structure prefix/unknown optional phonetic key; one new warning is the explicitly verified薫/香る alternate-primary-array mapping. Exact base has2 errors/43 warnings; the reused candidate retains2 errors/39 warnings. Added metadata resolves missing-Metadata warnings on来,船,風 and the no-JMdict-ids warning on類. Full raw diagnostics and current contract remain supplied; this is not a green raw lint result."')
replace('regression_name = f"b189-reading-regressions-{head[:12]}-{manifest[\'contentVersion\']}.json"',
        'invariant_name = "b189-correction-invariants.json"')
replace('    ("b189-meaning-delta.json", "confirm-meaning-delta"),\n', '')
replace('    (regression_name, "confirm-reading-regressions"),',
        '    (invariant_name, "confirm-correction-invariants"),')
replace('document("confirm-meaning-delta-port", (files / "b189_meaning_delta.py").read_text("utf-8"))',
        'document("confirm-correction-invariants-port", (files / "b189_correction_invariants.py").read_text("utf-8"))')
replace('dossier["newTargets"] == 19', 'dossier["newTargets"] == 16')
replace('len(meaning["pairs"]) == 54 and len(meaning["partialPoolChecks"]) == 108',
        'len(meaning["pairs"]) == 33 and len(meaning["partialPoolChecks"]) == 66')
replace('"fullPairDraws": 21600, "partialPairDraws": 10800',
        '"fullPairDraws": 13200, "partialPairDraws": 6600')
replace('The separate four-pair delta uses the actual initial corpus.',
        'Exact initial/current invariants show zero selector-header changes; there is no new exclusion-pair delta.')
replace('"b189-meaning-regressions.json", "b189-meaning-delta.json", "b189-word-reading-proof.json",',
        '"b189-meaning-regressions.json", "b189-word-reading-proof.json",')
replace('"b189-meaning-label-dossier.json", regression_name)',
        '"b189-meaning-label-dossier.json", invariant_name)')
replace(
    '"counts": {"families": 218, "frozenRows": 22, "selectedRows": 15, "cardScopedKeys": 13,\n'
    '               "reciprocalPairs": 42, "publishedAdditions": 878, "absentAdditions": 350}',
    '"counts": {"families": 211, "frozenRows": 19, "selectedRows": 13, "cardScopedKeys": 13,\n'
    '               "reciprocalPairs": 29, "publishedAdditions": 908, "absentAdditions": 320}')
replace(
    '"Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact19-path freeze. Manifest, packages, word reading, four reading regressions and full labels ran on the committed candidate. Not native/device execution."',
    '"Local/meaning/reverse checks ran on the corrected working tree before its byte-exact18-path freeze. Manifest, packages, word reading, exact correction invariants and all unfiltered labels ran on the signed candidate. Thirteen article bodies changed; no header, selector, membership or reciprocal mapping changed. Not native/device execution."')
replace(
    '"Followups expose only view. No denied fetch is retried and no permission is expanded. Existing Kanjipedia observations and the new Daijisen observation are attributed author evidence, not fresh reviewer retrieval."',
    '"Followups expose only view. No denied URL or out-of-packet path is retried and no permission is expanded. Use the exact packet directory, not its parent or the session root. All inventory-listed payloads are permitted evidence; grouped lists are navigation, not exclusive allowlists. Kanjipedia observations are attributed author evidence, not fresh reviewer retrieval. Original unsuccessful calls remain preserved."')
start = source.index('common = (\n')
end = source.index('\nfor name in PROFILES:', start)
source = source[:start] + '''
common = (
    f"Original-reviewer confirmation of B189 {head} against {initial}. "
    f"Read only in the exact absolute directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains available; no other review is supplied. "
    "Every inventory-listed file is permitted evidence. Grouped lists are navigation aids, not "
    "exclusive allowlists. Read every common file below completely: all26 new and11 reused "
    "articles, the13-article diff, five complete comparison articles, all211 complete pinned "
    "families, frozen metadata and attributed source observations. Exact focused family locations "
    "are in confirm-source-evidence.json; do not assume an entry is missing without checking "
    "that index. Reconcile each own finding, optional item and consequential limit as resolved, "
    "partially resolved, unresolved, withdrawn or optional. Keep distinct assigned-facet and "
    "scoped-coverage verdicts and explicit per-article dispositions; unassigned facets remain "
    "unreviewed. Check changed passages for regressions. ONLY ONE view call per response, "
    "serially: never batch reads. No commands, edits, delegation, web requests or new permissions. "
    "Do not retry denied access, use parent directories or treat a supplied observation as fresh "
    "retrieval. No native/device approval, frequency invention or finding quota. Common files:\\n"
    + "\\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial two-read concurrent response was noncompliant. This is a COMPLETE serial "
        "correctness replay of all26 new articles and the changed reused scope, not a diff-only "
        "confirmation. Reassess the fragrance concern using the actualかんばしい Kanjipedia "
        "entry0006341500: its short flower/fragrance model is now attributed, with kana and "
        "translation. The separately inspectedかぐわしい entry does not invalidateかんばしい "
        "or establish comparative frequency; no unsupported rare/literary claim was added. "
        "Inspect originalCharacterEntries, not only frozen glosses. 薪 now distinguishes the "
        "standard-use table from validまき, preserves1365010 sense restrictions, and avoids "
        "kindling-branch jargon. 舟's small/hand-propelled tendency is qualified. ボートレース "
        "now cites complete2004710 and its broad boat-race gloss without making it exclusive to "
        "motorboats. The English kunpuu romanization is removed. 舶来's proposed dated register "
        "remains unverified optional polish, not a learner claim. Verify the newなかご comparison, "
        "usually-kanaつづらふじ plant sense, seasonal phrase parsing and all changed translations. "
        "No header, frozen reading, selection, title, primary identity or mapped support changed."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Both original navigation "
        "findings are corrected: 茎 explicitly contrastsなかご1695530's中子/中心/茎 spellings "
        "with linked中心/ちゅうしん1424550; 細菌 links最近1293780. 芳香 also links香水. "
        "The exact committed correction-invariants proof checks13 changed bodies, zero changed "
        "headers, unchanged reused articles,29 reciprocal mappings,19 frozen rows and13 selected "
        "rows/keys. Two complete comparison families were added; all209 original families are "
        "preserved. There is NO new exclusion-pair delta. Inspect all current unfiltered labels "
        f"and target membership for{dossier['allTargets']} targets, including fallback promotions. "
        "There are33 direct word pairs,26 kanji pairs and5615 bound word files. Raw lint remains "
        "20 errors/40 warnings with the explicit obsolete-schema and alternate-array boundaries. "
        "Exact base is2 errors/43 warnings, with2 errors/39 warnings retained in reused cards "
        "after the four metadata-reference improvements on来,船,風 and類; "
        "current validation/audit pass. Raw reading options has zero problems. Name-only exposure "
        "is not promoted to non-name evidence. Your initial13 denied file requests addressed "
        "incorrect parent/outside-packet paths, and one web fetch was denied. Preserve these "
        "limits; use only the correct inventory-listed files inside the exact packet directory, "
        "without any permission expansion. No denied path or web request is retried. Hash "
        "delivery and Python ports are not native/device or exhaustive semantic certification. "
        "Files below are relative to the exact packet directory; prepend it for each view:\\n"
        + "\\n".join(all_files)
    ),
    "grok": (
        "Reassess all four original concerns. 薪's word and kanji prose now explains overlapping "
        "firewood uses without dictionary-branch jargon; complete1365010 gives the exact "
        "たきぎ-only second sense. 香る names the薫 spelling and parses風薫る as describing "
        "五月, without unexplained predicate terminology. 茎 explainsなかご's actual spellings "
        "and links the distinct中心/ちゅうしん card. 藤 names the usually-kana Chinese-moonseed "
        "sense ofつづらふじ2464550 separately fromかっとう1208780. Your previously unlocated "
        "primary entries and2464550 are explicitly indexed and fully supplied: this is a source "
        "discovery limit, not evidence that the frozen packet lacked them. Confirm the full "
        "entries rather than removing an attested reading. Optional improvements clarify艦艇's "
        "reinforcing combination, keep薪能 within2146300's night/by-fire scope, and simplify "
        "source-only prose while retaining required markers. The existingかんばしくない reading "
        "and evaluation explanation remain explicit; optional extra風/来/態 explanations were "
        "not treated as demonstrated defects. No dated舶来 or rag/tatter learner claim was added. "
        "Read the actual revised bodies and full sources; preserve any remaining consequential concern."
    ),
}
''' + source[end:]
effective = files / "b189-confirmation-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
