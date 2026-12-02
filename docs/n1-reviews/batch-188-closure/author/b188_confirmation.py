"""Bind B188's corrected sample, complete sources and unfiltered selector evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b186_confirmation.py").read_text("utf-8")
source = source.replace("b186", "b188").replace("B186", "B188").replace("batch-186", "batch-188")


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace('len(trace["completeSharedArticlesVerified"]) == 29',
        'len(trace["completeSharedArticlesVerified"]) == 30')
replace('len(changed) == 14', 'len(changed) == 18')
replace('len(new_articles) == 29 and len(reused) == 22',
        'len(new_articles) == 30 and len(reused) == 19')
replace('len(ledger["requiredReciprocalPairs"]) == 42',
        'len(ledger["requiredReciprocalPairs"]) == 39')
replace('comparisons = ["words/溶け込む.md", "words/浸る.md", "words/凝る.md",\n'
        '               "words/対立.md", "words/通信.md", "words/止む.md"]',
        'comparisons = ["words/額.md", "words/はい.md", "words/胸.md", "words/商店.md",\n'
        '               "words/病気.md", "words/どう.md", "words/散歩.md", "words/敷く.md"]')
replace("len(entries) == 218", "len(entries) == 244")
replace("len(index) == 218", "len(index) == 244")
replace('    "focusedEntryLocations": {key: index[key] for key in (',
        '    "originalCharacterEntries": ledger["sources"]["characterEntries"],\n'
        '    "focusedEntryLocations": {key: index[key] for key in (')
replace(
    '"1239070", "1362570", "1410290", "1546090", "1505010", "1505040",\n'
    '        "1320660", "1376630", "1610220", "1957080", "1685060", "1849240",\n'
    '        "1364950", "1364970"',
    '"1454010", "1207500", "1207510", "1419050", "1214630", "1404630",\n'
    '        "1295740", "1578070"')
replace('manifest["verifiedRuntimeHashes"] == 10726', 'manifest["verifiedRuntimeHashes"] == 10806')
replace('"total 10727 files"', '"total 10807 files"')
replace('assert not local["newArticleLintErrors"] and not local["newArticleLintWarnings"]',
        'assert not local["newArticleLintErrors"]\n'
        'assert len(local["newArticleLintWarnings"]) == len(local["verifiedLegacyAliasWarnings"]) == 3')
replace('{"errors": 14, "warnings": 76}', '{"errors": 5, "warnings": 72}')
replace('{"errors": 14, "warnings": 71}', '{"errors": 5, "warnings": 69}')
replace(
    '"Raw exit1:14 inherited errors and71 remaining warnings, versus14/76 at the exact base. New articles clean."',
    '"Raw exit1:5 inherited errors and72 warnings, consisting of69 inherited warnings and3 verified alternate-primary-array warnings on new cards. Exact base has5 errors and72 warnings; missing-Metadata warnings on店,行 and足 were removed. The original source wording conflated the remaining inherited count with the base count. New articles have no errors; raw alias diagnostics remain visible."')
replace('regression_name = f"b188-reading-regressions-{head[:12]}-{manifest[\'contentVersion\']}.json"\n', '')
replace('    (regression_name, "confirm-reading-regressions"),',
        '    ("b188-reading-reconciliation.json", "confirm-reading-reconciliation"),')
replace('dossier["newTargets"] == 19', 'dossier["newTargets"] == 20')
replace('len(meaning["pairs"]) == 54 and len(meaning["partialPoolChecks"]) == 108',
        'len(meaning["pairs"]) == 39 and len(meaning["partialPoolChecks"]) == 78')
replace('"fullPairDraws": 21600, "partialPairDraws": 10800',
        '"fullPairDraws": 15600, "partialPairDraws": 7800')
replace('The separate four-pair delta uses the actual initial corpus.',
        'The separate one-pair delta uses the actual initial corpus.')
replace('"b188-meaning-label-dossier.json", regression_name)',
        '"b188-meaning-label-dossier.json", "b188-reading-reconciliation.json")')
replace(
    '"counts": {"families": 218, "frozenRows": 22, "selectedRows": 15, "cardScopedKeys": 13,\n'
    '               "reciprocalPairs": 42, "publishedAdditions": 878, "absentAdditions": 350}',
    '"counts": {"families": 244, "frozenRows": 19, "selectedRows": 16, "cardScopedKeys": 15,\n'
    '               "reciprocalPairs": 39, "publishedAdditions": 898, "absentAdditions": 330}')
replace(
    '"Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact19-path freeze. Manifest, packages, word reading, four reading regressions and full labels ran on the committed candidate. Not native/device execution."',
    '"Local/meaning/reverse and exact initial/current meaning delta ran on the corrected working tree before its byte-exact23-path freeze. A subsequent source-only commit clarified the baseline lint count without changing runtime bytes. Manifest, packages, word reading, reading reconciliation and full labels ran on the final committed candidate. Raw reading-options exit1 is preserved and reconciled, not suppressed. Not native/device execution."')
replace(
    '"Followups expose only view. No denied fetch is retried and no permission is expanded. Existing Kanjipedia observations and the new Daijisen observation are attributed author evidence, not fresh reviewer retrieval."',
    '"Followups expose only view. No denied fetch is retried and no permission is expanded. All inventory-listed files are permitted evidence; file groups are navigation aids, not exclusive allowlists. Existing Kanjipedia observations and the newly inspected short Daijisen clause are attributed author evidence, not fresh reviewer retrieval. Original unsuccessful tool calls remain preserved."')
start = source.index('common = (\n')
end = source.index('\nfor name in PROFILES:', start)
source = source[:start] + '''
common = (
    f"Original-reviewer confirmation of B188 {head} against {initial}. "
    f"Read only in the exact absolute directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains in this session; no other review is supplied. "
    "Every inventory-listed file is permitted evidence; the grouped lists are navigation aids, "
    "not exclusive allowlists. Read every common file below completely: all30 new and19 reused "
    "articles, the18-article diff, eight unchanged comparison articles, all244 full pinned families, "
    "frozen metadata and attributed source evidence. Reconcile each own finding, optional suggestion "
    "and consequential limit as resolved, partially resolved, unresolved, withdrawn or optional. "
    "Give distinct assigned-facet and scoped-coverage verdicts and explicit per-article dispositions; "
    "unassigned facets remain unreviewed. Check changed passages for regressions. ONLY ONE view "
    "call per response, serially: do not batch even independent reads. No commands, edits, "
    "delegation, web requests or new permissions. Do not retry denied access. Distinguish supplied "
    "source observations from independent fresh retrieval. No native/device approval or finding "
    "quota. Common files:\\n" + "\\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial trace contained a two-call concurrent response, so this is a COMPLETE "
        "serial correctness replay, not a diff-only confirmation. Reassess all30 new articles "
        "and the changed reused scope. D1 now explicitly leaves the threatened person's compliance "
        "unstated. For U1 and U2 inspect confirm-source-evidence and confirm-external, including "
        "the original characterEntries observations you did not read initially. They identify "
        "the actual author-inspected entries for胞's cell/womb association and脚's physical-support "
        "use. These are attributed observations, not a successful retry of your denied fetch. "
        "Assess their fit to the precise bounded claims; preserve consequential uncertainty if "
        "they remain insufficient. Do not equate omission from frozen English glosses with a "
        "contradiction or invent a new learner rule merely to close a source question. The "
        "gallbladder example uses pinned胆のう/たんのう1419050. 脅かす now includes one brief "
        "cited person-intimidation clause from the explicitly labeled Daijisenおびやかす sense1, "
        "with only its lemma mark expanded; distinguish it from the two endangering examples. "
        "The Kanjipedia humanity example was NOT used as intimidation evidence. Verify translation, "
        "anatomy/figurative branches, lexical allocation, source-only rows and navigation. The "
        "脅威 pattern note matches its example; the vague historical胴 aside is removed. "
        "Other optional examples were not required changes. No frozen reading or primary identity changed."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Only胴's selector header "
        "changed, adding額 to quiz_exclusions. Full pinned1454010 sense3 (drum frame),1207500 "
        "sense1 (picture frame) and the separate1207510 forehead family were inspected together "
        "with the actual額 card. This is ambiguous displayed English, not a Japanese synonym "
        "claim. The exact initial/current delta checks both directions:400 full-pool and400 "
        "partial draws, with two wrong choices retained instead of restoring the excluded label. "
        "Inspect every current unfiltered label and membership, including fallback promotions, "
        f"for{dossier['allTargets']} targets. There are39 word pairs,34 kanji pairs,39 required "
        "mappings,19 frozen rows,16 selected rows and15 scheduled keys. All eight comparison "
        "links are added, plus the optional newly available胆 link from肝. Current raw reading "
        "options still exits1 for膜/ばく: the static approximation does not subtract already-filled "
        "curated slots. Check the exact native-order reconciliation, production/Starter and "
        "one-holder exposure and its bounded samples; do not convert it to native or arbitrary-pool "
        "certification. Characterトウ is not by itself evidence for lexical胴/とう; pinned1454010 "
        "hasどう only. 細胞 remains withheld because its validさいほう alternate is generated as "
        "a reading distractor, not because the word is rare or invalid. Raw Git and canonical "
        "manifest hashes remain distinct. Raw lint has5 inherited errors and72 warnings:69 "
        "inherited plus3 verified alternate-primary-array warnings. The exact base had72 warnings; "
        "the three removed warnings were missing Metadata lines on店,行 and足. The original source "
        "wording and its repeated69-base claim were inaccurate; the immutable initial packet "
        "and reports are preserved rather than rewritten. Check content/source/count "
        "consistency and actual changed reused passages, including the restored original肝 EOF. "
        "All filenames below are relative to the exact packet directory; prepend it for view:\\n"
        + "\\n".join(all_files)
    ),
    "grok": (
        "Reassess all four original findings. 胆 now illustrates the organ with胆のう/たんのう, "
        "while identifying大胆/落胆 as the courage branch;肝 explains胆/きも's recognition-only "
        "gallbladder/spirit branches without mapping/sense-number jargon. 脅かす now contrasts a "
        "brief cited person-intimidation pattern from the actual Daijisenおびやかす sense1 with "
        "the two endangering examples. The source observation expands only the lemma marker, "
        "not an invented collocation or a machine-generated Weblio example. Assess whether the "
        "readings and sense labels make the contrast usable. 脚/腸 replace process terminology "
        "with recognition/practice guidance, retaining the auditor-required source-only marker, "
        "the word/readings and the not-a-rarity-judgment qualification. 行's summary no longer "
        "limitsアン to Buddhist/old use. Optional changes clarify the competitor gloss in脅威, "
        "translate文字 as characters, and link newly available胆 from肝. Other optional extra "
        "examples and spacing changes are not claimed as required defects. Read the actual "
        "changed passages and complete related source evidence; preserve any remaining material concern."
    ),
}
''' + source[end:]
effective = files / "b188-confirmation-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
