"""Prepare exact B190 corrections for original-reviewer serial confirmation."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b189-confirmation-effective.py").read_text("utf-8")
source = source.replace("b189", "b190").replace("B189", "B190").replace("batch-189", "batch-190")


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace('len(trace["completeSharedArticlesVerified"]) == 26',
        'len(trace["completeSharedArticlesVerified"]) == 28')
replace('expected = 2 if name == "claude" else 1', 'expected = 3 if name == "claude" else 1')
replace('len(changed) == 13', 'len(changed) == 7')
replace('len(new_articles) == 26 and len(reused) == 11',
        'len(new_articles) == 28 and len(reused) == 14')
replace('len(ledger["requiredReciprocalPairs"]) == 29',
        'len(ledger["requiredReciprocalPairs"]) == 32')
replace('comparisons = ["words/中心.md", "words/最近.md", "words/香水.md",\n'
        '               "words/船.md", "words/舟.md"]',
        'comparisons = ["words/諸侯.md", "words/しぼむ.md"]')
replace('len(entries) == 211', 'len(entries) == 177')
replace('len(index) == 211', 'len(index) == 177')
start = source.index('    "focusedEntryLocations":')
end = source.index('    "locationLimits":', start)
source = source[:start] + '''    "focusedEntryLocations": {key: index[key] for key in sorted(
        {entry for row in ledger["supportMappings"] for entry in row["entryIds"]}
        | {"1344250", "1427460", "1372430", "1481780", "2723690", "2842922",
           "1426810", "2843210", "1553100", "1236660", "2845719", "1585420", "1245270"})},
''' + source[end:]
replace('manifest["verifiedRuntimeHashes"] == 10842', 'manifest["verifiedRuntimeHashes"] == 10880')
replace('"total 10843 files"', '"total 10881 files"')
replace('len(local["newArticleLintErrors"]) == 18', 'len(local["newArticleLintErrors"]) == 14')
replace('{"errors": 2, "warnings": 43}', '{"errors": 26, "warnings": 55}')
replace('{"errors": 2, "warnings": 39}', '{"errors": 26, "warnings": 52}')
replace('gates = files / "b190-gates-confirmation"', 'gates = files / "b190-gates-correction"')
start = source.index('    "lint": "Raw exit1:')
end = source.index('\n    "wordQuiz":', start)
source = source[:start] + '''    "lint": "Raw exit1:40 errors/53 warnings. Fourteen new errors are the retained obsolete fixed structure prefix/unknown optional phonetic key; one new warning checks the primary恐れ array rather than the documented rare虞 alternate. Exact base has26 errors/55 warnings; reused candidate retains26 errors/52 warnings. Added metadata resolves three prior reference warnings on待,退,野. Current validation passes. This is not a green raw lint result.",
    "readingOptions": "Raw exit1:one conservative fallback-onlyサイ diagnostic. The retained approximation reserves three fallback slots without subtracting successful curated picks. Current日/中/口 fill all three slots in every enumerated outcome; the fresh26-pool reconciliation and unchanged kanji selector headers are supplied. Not arbitrary-pool certification.",''' + source[end:]
replace('dossier["newTargets"] == 16', 'dossier["newTargets"] == 18')
replace('len(meaning["pairs"]) == 33 and len(meaning["partialPoolChecks"]) == 66',
        'len(meaning["pairs"]) == 44 and len(meaning["partialPoolChecks"]) == 88')
replace('"fullPairDraws": 13200, "partialPairDraws": 6600',
        '"fullPairDraws": 17600, "beforeAndAfterPartialPairDraws": 17600')
replace('Exact initial/current invariants show zero selector-header changes; there is no new exclusion-pair delta.',
        'The separate actual initial/current delta checks both new edges in both directions and reports promoted labels. Identical-title blocking for均衡/バランス is not credited to its explicit exclusion.')
replace('    (invariant_name, "confirm-correction-invariants"),',
        '    (invariant_name, "confirm-correction-invariants"),\n'
        '    ("b190-meaning-delta.json", "confirm-meaning-delta"),\n'
        '    ("b190-reading-reconciliation.json", "confirm-reading-reconciliation"),')
replace(
    'document("confirm-correction-invariants-port", (files / "b190_correction_invariants.py").read_text("utf-8"))',
    'document("confirm-correction-invariants-port", (files / "b190_correction_invariants.py").read_text("utf-8"))\n'
    'document("confirm-meaning-delta-port", (files / "b190-meaning-delta-effective.py").read_text("utf-8"))\n'
    'retained_functions = (files / "b173_meaning_regressions.py").read_text("utf-8")\n'
    'document("confirm-word-selector-functions", retained_functions[\n'
    '    retained_functions.index("def summary("):retained_functions.index("\\nrows = []")])')
replace('"b190-meaning-label-dossier.json", invariant_name)',
        '"b190-meaning-label-dossier.json", invariant_name,\n'
        '        "b190-meaning-delta.json", "b190-reading-reconciliation.json")')
replace(
    '"counts": {"families": 211, "frozenRows": 19, "selectedRows": 13, "cardScopedKeys": 13,\n'
    '               "reciprocalPairs": 29, "publishedAdditions": 908, "absentAdditions": 320}',
    '"counts": {"families": 177, "frozenRows": 25, "selectedRows": 14, "cardScopedKeys": 14,\n'
    '               "reciprocalPairs": 32, "publishedAdditions": 918, "absentAdditions": 310}')
replace(
    '"Local/meaning/reverse checks ran on the corrected working tree before its byte-exact18-path freeze. Manifest, packages, word reading, exact correction invariants and all unfiltered labels ran on the signed candidate. Thirteen article bodies changed; no header, selector, membership or reciprocal mapping changed. Not native/device execution."',
    '"Local/meaning/reverse, actual initial/current meaning delta and26-pool reading checks ran before the byte-exact12-path freeze. Manifest, packages, word reading, correction invariants and all unfiltered labels ran on the signed candidate. Seven articles changed, with exactly two exclusion-header additions. No reading, title, membership or reciprocal mapping changed. Not native/device execution."')
replace(
    '"One initial Claude response batched two reads, which ran concurrently. Its original remains noncompliant. A full serial correctness replay is required, not just a changed-line check."',
    '"Seven initial Claude responses batched reads, with a maximum of three concurrent calls. Its original remains noncompliant. A full serial correctness replay is required, not just a changed-line check."')
replace('common_files = sorted(p.name for prefix in (',
        '''guide = git("show", head + ":.github/copilot-instructions.md").decode()
large = guide[guide.index("## Large card expansions"):guide.index("### N1 kanji batches")]
scoped = git("show", head + ":.github/instructions/content-structure.instructions.md").decode()
document("confirm-contract", "Existing public large-expansion contract:\\n" + large
         + "\\nComplete applicable scoped format instructions:\\n" + scoped)
common_files = sorted(p.name for prefix in (''')
replace('"confirm-external", "confirm-frozen")',
        '"confirm-external", "confirm-frozen", "confirm-contract")')
start = source.index('common = (\n')
end = source.index('\nfor name in PROFILES:', start)
source = source[:start] + '''
common = (
    f"Original-reviewer confirmation of B190 {head} against {initial}. "
    f"Use only the exact absolute packet directory {packet}. FILE labels are citation labels, "
    "not alternative paths. Your own initial report remains available; no other review is supplied. "
    "Read every common file below completely: all28 new and14 reused articles, the7-article diff, "
    "two complete comparison articles, all177 complete pinned families, frozen metadata, "
    "attributed source observations and the complete applicable source-only contract. "
    "Exact entry locations are indexed; do not infer missing evidence from a failed search. "
    "Reconcile every own finding, optional item and consequential limit as resolved, partially "
    "resolved, unresolved, withdrawn or optional. Preserve separate assigned-facet and scoped-"
    "coverage verdicts and explicit per-article dispositions; unassigned facets are not reviewed. "
    "Check changed passages for regressions. ONLY ONE view call per response, sequentially; "
    "never batch tool calls. No commands, edits, delegation, web requests or new permissions. "
    "Do not retry denied targets or use parent directories. Inventory lists are navigation, not "
    "exclusive allowlists. Supplied author observations are not fresh reviewer retrieval. "
    "Do not invent frequency, native/device acceptance, examples or a finding quota. Common files:\\n"
    + "\\n".join(str(packet / name) for name in common_files)
)
specific = {
    "claude": (
        "Your initial seven batched responses were noncompliant. Perform a COMPLETE serial "
        "correctness replay of all28 new articles and the14 changed reused articles, not just "
        "the correction diff. F1 now has the exact lexical page0000980400 and short clause "
        "identifyingカチ as呉音; the learner note explains go-on without adding a practice key. "
        "F2's actual page0004747700 supplies the short model that expands to衷心より同情する; "
        "the original attribution remains and the evidence record is repaired. These fresh "
        "author observations are not independent fetches. 藩 now separates艸+潘 formation from "
        "the separately listed fence sense, with no chronological assertion. 虐 explains the "
        "いじ/める allocation and recognition-only boundary. Check the two new semantic "
        "comparisons against complete1344250/1481780 and1427460/1372430. 虞's shortened cells "
        "retain all seven unverified verbal rows and the qualified source-only boundary. "
        "Other optional expansions were not treated as mandatory defects. All175 initial "
        "families remain; inspect complete supplied families relevant to footer claims too. "
        "The initial report's phrase '28 new word articles' was a counting slip: there are "
        "10 kanji and18 words. Keep linguistic acceptance separate from trace compliance."
    ),
    "gpt": (
        "Read EVERY confirm-* evidence file listed below completely. Confirm G1藩主/諸侯 and "
        "G2衰える/しぼむ against both complete families and actual labels. Two direct edges "
        "were added; both directions and fewer-than-three-choice cases are tested against the "
        "actual initial corpus. Inspect newly promoted modeled and sampled labels as well as "
        f"all current unfiltered labels for{dossier['allTargets']} targets. There are44 word "
        "pairs,38 kanji pairs and5633 bound word files. Distinguish the existing identical-title "
        "block for均衡/バランス from explicit exclusions. For G3, the initial shortened rubric "
        "omitted the existing large-expansion paragraph allowing a qualified source-only "
        "explanation. Both that paragraph and the complete scoped format instructions are now "
        "supplied. Adjudicate their application explicitly: no new policy exception, fabricated "
        "虜/とりく or虞-written verbs, removed metadata or promoted practice keys. Those lexical "
        "uses remain unverified/unpracticed, even if qualified coverage is accepted. The exact "
        "invariants preserve25 raw reading rows,14 selected rows/keys and32 reciprocal pairs. "
        "Raw lint remains40 errors/53 warnings, with14 obsolete-schema errors and one verified "
        "alternate-array warning new. Exact base has26 errors/55 warnings; the reused scope "
        "retains26 errors/52 warnings after metadata references resolve three on待,退,野. "
        "Raw reading_options still has one conservativeサイ diagnostic; the deficit-aware "
        "26-pool proof and unchanged kanji headers remain explicit. No arbitrary-pool or native "
        "certification. Preserve original denied-path and denied-fetch limits. Use only exact "
        "packet files, never a parent/session-root path. The file names below are relative to "
        "the exact directory above; prepend that directory for every view:\\n" + "\\n".join(all_files)
    ),
    "grok": (
        "Reassess both findings: 虞 no longer points below and its seven source-only rows have "
        "short cells plus a shared qualification; every reading and explicit unverified/no-"
        "practice status remains. 平衡 replaces the unexplained street analogy with the "
        "reinforcing evenness/balance explanation. Check all changed passages, including two "
        "new overlap comparisons, the explained go-on label, separated藩 formation/sense and "
        "虐's exactいじ/める allocation. Some authoring vocabulary was replaced with practice "
        "wording; optional place-name/additional-noun examples, broader恐れ comparison and "
        "心 same-reading cue were not treated as defects. The original28-file sample and14 "
        "reused articles must receive explicit comprehensibility/coverage dispositions. "
        "Source-only qualification is not evidence that the unsupported verbs are natural. "
        "The supplied public contract was already present at the initial snapshot; it is not "
        "a weakened rule introduced for confirmation. No phone-rendering acceptance is claimed."
    ),
}
''' + source[end:]
effective = files / "b190-confirmation-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
