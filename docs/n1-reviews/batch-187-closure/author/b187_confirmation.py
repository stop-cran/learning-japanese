"""Bind B187's corrected full sample, sources, labels and exact input hashes."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b186_confirmation.py").read_text("utf-8")
source = source.replace("b186", "b187").replace("B186", "B187").replace("batch-186", "batch-187")


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace('len(trace["completeSharedArticlesVerified"]) == 29',
        'len(trace["completeSharedArticlesVerified"]) == 30')
replace('expected = 2 if name == "claude" else 1', 'expected = 1')
replace('len(changed) == 14', 'len(changed) == 13')
replace('len(new_articles) == 29 and len(reused) == 22',
        'len(new_articles) == 30 and len(reused) == 21')
replace('len(ledger["requiredReciprocalPairs"]) == 42',
        'len(ledger["requiredReciprocalPairs"]) == 41')
replace('comparisons = ["words/溶け込む.md", "words/浸る.md", "words/凝る.md",\n'
        '               "words/対立.md", "words/通信.md", "words/止む.md"]',
        'comparisons = ["words/臍.md", "words/主要.md"]')
replace("len(entries) == 218", "len(entries) == 244")
replace("len(index) == 218", "len(index) == 244")
replace('    "focusedEntryLocations": {key: index[key] for key in (',
        '    "originalCharacterEntries": ledger["sources"]["characterEntries"],\n'
        '    "focusedEntryLocations": {key: index[key] for key in (')
replace(
    '"1239070", "1362570", "1410290", "1546090", "1505010", "1505040",\n'
    '        "1320660", "1376630", "1610220", "1957080", "1685060", "1849240",\n'
    '        "1364950", "1364970"',
    '"1571170", "1326320", "1214630", "1590870", "1408220", "1312070",\n'
    '        "1312520", "1576720", "1232870", "1251620", "1404630", "1690510",\n'
    '        "1351450", "1591110", "1278130"')
replace('manifest["verifiedRuntimeHashes"] == 10726', 'manifest["verifiedRuntimeHashes"] == 10766')
replace('"total 10727 files"', '"total 10767 files"')
replace('assert not local["newArticleLintErrors"] and not local["newArticleLintWarnings"]',
        'assert not local["newArticleLintErrors"]\n'
        'assert len(local["newArticleLintWarnings"]) == len(local["verifiedLegacyAliasWarnings"]) == 2')
replace('{"errors": 14, "warnings": 76}', '{"errors": 11, "warnings": 69}')
replace('{"errors": 14, "warnings": 71}', '{"errors": 11, "warnings": 62}')
replace('files / "b187-gates-confirmation"', 'files / "b187-gates-confirmation-final"')
replace(
    '"Raw exit1:14 inherited errors and71 remaining warnings, versus14/76 at the exact base. New articles clean."',
    '"Raw exit1:11 inherited errors and64 warnings. The latter are62 inherited warnings and2 verified primary-array alias warnings on new cards. Exact base has11 errors and69 warnings; seven old warnings were removed. The alias proof and raw diagnostics are both retained."')
replace('regression_name = f"b187-reading-regressions-{head[:12]}-{manifest[\'contentVersion\']}.json"\n', '')
replace('    (regression_name, "confirm-reading-regressions"),\n', '')
replace('dossier["newTargets"] == 19', 'dossier["newTargets"] == 20')
replace('len(meaning["pairs"]) == 54 and len(meaning["partialPoolChecks"]) == 108',
        'len(meaning["pairs"]) == 29 and len(meaning["partialPoolChecks"]) == 58')
replace('"fullPairDraws": 21600, "partialPairDraws": 10800',
        '"fullPairDraws": 11600, "partialPairDraws": 5800')
replace('The separate four-pair delta uses the actual initial corpus.',
        'The separate two-pair delta uses the actual initial corpus.')
replace('"b187-meaning-label-dossier.json", regression_name)',
        '"b187-meaning-label-dossier.json")')
replace('"counts": {"families": 218, "frozenRows": 22, "selectedRows": 15, "cardScopedKeys": 13,\n'
        '               "reciprocalPairs": 42, "publishedAdditions": 878, "absentAdditions": 350}',
        '"counts": {"families": 244, "frozenRows": 25, "selectedRows": 16, "cardScopedKeys": 14,\n'
        '               "reciprocalPairs": 41, "publishedAdditions": 888, "absentAdditions": 340}')
replace(
    '"Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact19-path freeze. Manifest, packages, word reading, four reading regressions and full labels ran on the committed candidate. Not native/device execution."',
    '"Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact18-path freeze. Manifest, packages, word reading and complete labels ran on the committed candidate. Grouping stemこ is not queued answerこえる. Not native/device execution."')
replace(
    '"One initial Claude response batched two reads, which ran concurrently. Its original remains noncompliant. A full serial correctness replay is required, not just a changed-line check."',
    '"None: all three initial processes and tool traces were serial, with all30 shared articles fully returned. Original failed calls and reports remain archived."')
replace(
    '"Followups expose only view. No denied fetch is retried and no permission is expanded. Existing Kanjipedia observations and the new Daijisen observation are attributed author evidence, not fresh reviewer retrieval."',
    '"Followups expose only view. No denied fetch is retried and no permission is expanded. Prior Kanjipedia observations remain attributed author evidence, not fresh reviewer retrieval. A separate public-government search did not attest耐震工事 and is not evidence."')
start = source.index('common = (\n')
end = source.index('\nfor name in PROFILES:', start)
source = source[:start] + '''
common = (
    f"Original-reviewer confirmation of B187 {head} against {initial}. "
    f"Read only in the exact absolute directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains in this session; no other review is supplied. "
    "Read every common file below completely: all30 new and21 reused articles, the13-article diff, "
    "two unchanged comparison articles, all244 full pinned families, frozen metadata and attributed "
    "source evidence. Reconcile each own finding, optional suggestion and consequential limit as "
    "resolved, partially resolved, unresolved, withdrawn or optional. Give distinct assigned-facet "
    "and scoped-coverage verdicts and explicit per-article dispositions; unassigned facets remain "
    "unreviewed. Check changed passages for regressions. ONLY ONE view call per response, serially: "
    "do not batch even independent reads. No commands, edits, delegation or new permissions. "
    "Do not retry denied web access. Distinguish supplied source observations from fresh retrieval. "
    "No native/device approval or finding quota. Common files:\\n"
    + "\\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Reassess F1:太る no longer carries肥る's rare flag. F2 now says試聴 is a different word "
        "with the same reading, not a spelling variant. For U1 read confirm-external and "
        "confirm-source-evidence, plus the original sources-sources.txt where characterEntries "
        "records the actual author-inspected reading headers. Those supplied files were not read "
        "in your initial run; this is not a successful retry of your denied fetch. The original "
        "翁 lexical observation specifically supports the cultural uses; its JMdict family alone "
        "does not. Assess whether the attributed evidence supports the bounded claims, preserving "
        "any consequential uncertainty rather than automatically calling every unavailable fresh "
        "fetch a content defect. 経典's broader scripture sense is now explicit. 肝'sカン disposition "
        "directly names肝臓. The肥やし pattern remains valid withも replacingを; other optional "
        "extra contexts were not required changes. 耐震工事 is explicitly explained as a productive "
        "noun combination, not a pinned headword or a quoted public-source sentence. Two guarded "
        "meaning pairs use complete newly supplied families; do not broaden them into unrestricted "
        "synonymy. No frozen reading, level or primary identity changed."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Only肝 and肝心 selector "
        "headers changed, adding the two direct pairs from your sampled witnesses. Full pinned "
        "臍1571170 sense3 and主要1326320 sense1 were inspected, not merely their printed labels. "
        "The exact initial/current delta checks four directions in full and partial pools, with "
        "800 full-pool and800 partial draws and no corrected forbidden hits; two wrong choices "
        "remain rather than restoring an excluded label. Inspect all current unfiltered labels "
        f"and membership for{dossier['allTargets']} targets, including fallback promotions. "
        "There are29 word pairs,39 kanji pairs,41 mappings,25 frozen rows,16 selected rows and14 "
        "queued keys. 肥 uses grouping stemこ but queuesこ.える, with key/displayこえる. The initial "
        "snapshot's wording was wrong; its immutable packet is preserved, not silently rewritten. "
        "Check the rarity, register, lexical-identity and learner wording fixes and source records. "
        "Raw Git and canonical manifest hashes remain separately identified. Legacy lint has11 "
        "inherited errors and64 warnings:62 inherited plus2 verified alternate-mapping warnings. "
        "The exact base had69 warnings. The source-only marker is retained to satisfy the unchanged "
        "auditor, with the recognition/practice distinction stated in plain English. Raw reading "
        "options still has zero problems. No native or arbitrary-pool certification. All filenames "
        "below are relative to the exact packet directory; prepend it when calling view:\\n"
        + "\\n".join(all_files)
    ),
    "grok": (
        "Reassess all five original findings. 太る's rare qualifier is removed. 聞 again has a "
        "concrete 音楽を聞く/先生に聞く contrast, and both聞く sections distinguish everyday "
        "questions from聴く's official/legal questioning without dictionary-id commentary. "
        "羅,肖 and肢 replace process jargon with recognize-versus-practise guidance;薄物 has "
        "うすもの, and足's ride/transport sense is explained. The standalone textile noun羅/ら "
        "is distinguished from the whole wordsもうら/られつ: this does NOT deny theirラ constituent. "
        "肥 distinguishes shared grouping stemこ from the queued full answerこえる. 四肢 is "
        "marked anatomical/formal on四. The format-required source-only row labels remain, with "
        "their practical meaning explained. 耐震工事 is now explicitly a productive耐震+工事 "
        "combination, with construction-work meaning and no engineering guarantee. It is not "
        "claimed as a pinned headword, quotation, attested public sentence or native certification. "
        "A separate public-government search returned no exact phrase evidence; do not treat it "
        "as attestation. Assess your stated productive-combination remedy rather than assuming "
        "missing exact headword means the ordinary compound is invalid. Other optional extra "
        "examples were not required changes. Preserve any remaining consequential concern."
    ),
}
''' + source[end:]
effective = files / "b187-confirmation-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
