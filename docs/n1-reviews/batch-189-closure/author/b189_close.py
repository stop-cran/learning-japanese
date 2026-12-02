"""Archive B189 after complete serial confirmations, preserving original deviations."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_close.py").read_text("utf-8")
source = source.replace("b187", "b189").replace("B187", "B189").replace("batch-187", "batch-189")


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace(
    '        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1',
    '        expected_calls = 2 if name == "claude" and stage == "initial" else 1\n'
    '        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected_calls')
replace(
    'for stage, snapshot in (("initial", state["snapshot"]), ("followup", review)):\n'
    '    for name, (model, facet) in PROFILES.items():',
    'for stage, names in (("initial", list(PROFILES)), ("followup", list(PROFILES)),\n'
    '                     ("coverage", ["grok"])):\n'
    '    snapshot = state["snapshot"] if stage == "initial" else review\n'
    '    for name in names:\n'
    '        model, facet = PROFILES[name]')
replace('len(trace["completeSharedArticlesVerified"]) == 30',
        'len(trace["completeSharedArticlesVerified"]) == 26')
replace(
    '        else:\n'
    '            assert not trace["confirmationFilesWithoutExactFullReturn"]\n'
    '            assert len(trace["confirmationFilesVerified"]) == (69 if name == "gpt" else 24)',
    '        elif stage == "coverage":\n'
    '            assert not trace["confirmationFilesWithoutExactFullReturn"]\n'
    '            assert trace["confirmationFilesVerified"] == ["confirm-families-8.txt"]\n'
    '        elif name == "grok":\n'
    '            assert trace["confirmationFilesWithoutExactFullReturn"] == ["confirm-families-8.txt"]\n'
    '            assert len(trace["confirmationFilesVerified"]) == 20\n'
    '        else:\n'
    '            assert not trace["confirmationFilesWithoutExactFullReturn"]\n'
    '            assert len(trace["confirmationFilesVerified"]) == (69 if name == "gpt" else 21)')
replace(
    '            "maxConcurrentToolCalls": 1, "maxToolRequestsPerResponse": 1,\n'
    '            "serialityCompliant": True,',
    '            "maxConcurrentToolCalls": expected_calls, "maxToolRequestsPerResponse": expected_calls,\n'
    '            "serialityCompliant": expected_calls == 1,')
replace(
    '    "b189-review-evidence", "b189-gates-initial", "b189-gates-author-final",\n'
    '    "b189-gates-confirmation", "b189-gates-confirmation-final",',
    '    "b189-review-evidence", "b189-gates---help", "b189-gates-author-corrected",\n'
    '    "b189-gates-author-final", "b189-gates-confirmation", "b189-evidence",\n'
    '    "b189-author-initial", "b189-author-six-choice", "b189-confirmation-build-incomplete",')
replace(
    'for directory in (\n',
    'coverage = json.loads((runs / "grok-confirmation-coverage.json").read_bytes())\n'
    'assert coverage["snapshot"] == review and not coverage["confirmationFilesWithoutExactFullReturn"]\n'
    'assert coverage["stageCounts"] == {"followup": 20, "coverage": 1}\n'
    'assert len(coverage["confirmationFilesVerified"]) == 21\n'
    'for stage, digest in coverage["traces"].items():\n'
    '    assert sha((runs / f"grok-{stage}-trace.json").read_bytes()) == digest\n'
    'plan(runs / "grok-confirmation-coverage.json", "author/grok-confirmation-coverage.json")\n'
    'plan(packet / "grok-coverage-task.txt", "confirmation-packet/grok-coverage-task.txt")\n'
    'access = json.loads((files / "b189-review-access-audit.json").read_bytes())\n'
    'assert len(access["reports"]) == 7 and not access["successfulCallsAfterSameTargetDenial"]\n'
    'assert len(access["repeatedDeniedTargets"]) == 1\n'
    'assert access["repeatedDeniedTargets"][0]["reviewer"] == "gpt"\n'
    'assert access["repeatedDeniedTargets"][0]["stage"] == "initial"\n'
    'for directory in (\n')
source = source.replace('10766', '10842')
start = source.index('names = [\n')
end = source.index('\nfor name in names:', start)
source = source[:start] + '''
names = [
    "b187_close.py", "b187_proofs.py", "b188_publish.py", "b188_ci_run.py",
    "b188_ci_run_test.py", "b188_integration.py", "b182_checkpoint.py",
    "b185_followup_trace.py", "b184_serial_followup.py", "b183_proofs.py",
    "b183_option_dossier.py", "b183_gates.py", "b172_gates.py", "b173_local_proofs.py",
    "b180_reverse_kanji.py", "b171_reverse_kanji.py", "b181_word_reading_proof.py",
    "b173_word_reading_proof.py", "b181_meaning_regressions.py",
    "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py",
    "b171_manifest_evidence.py", "b180_freeze.py", "b171_panel.py",
    "b184-panel-effective.py", "b186_confirmation.py", "b186_capture_initial_proofs.py",
    "b185_freeze_corrections.py", "b183_trace.py", "b182_trace.py", "b179_trace.py",
    "b177_trace.py", "b171_trace.py", "b175_integration.py", "b181_publish.py",
    "b171_publish.py", "b188-panel-effective.py",
]
names += sorted(path.name for path in files.glob("b189*")
                if path.is_file() and path.suffix in (".py", ".json", ".txt", ".kt", ".log")
                and path.name != "b189-issue-body.txt")
assert len(set(names)) == len(names)
''' + source[end:]
replace('assert not proof["newArticleLintErrors"]',
        'assert len(proof["newArticleLintErrors"]) == 18\n'
        'assert len(proof["verifiedLegacyStructureErrors"]) == 10')
replace('== len(proof["verifiedLegacyAliasWarnings"]) == 2',
        '== len(proof["verifiedLegacyAliasWarnings"]) == 1')
replace('len(proof["preExistingLint"]["base"]["errors"]) == 11',
        'len(proof["preExistingLint"]["base"]["errors"]) == 2')
replace('len(proof["preExistingLint"]["base"]["warnings"]) == 69',
        'len(proof["preExistingLint"]["base"]["warnings"]) == 43')
replace('len(proof["preExistingLint"]["draft"]["errors"]) == 11',
        'len(proof["preExistingLint"]["draft"]["errors"]) == 2')
replace('len(proof["preExistingLint"]["draft"]["warnings"]) == 62',
        'len(proof["preExistingLint"]["draft"]["warnings"]) == 39')
start = source.index('identity = (\n')
end = source.index('\nledger["integration"]', start)
source = source[:start] + '''identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness, "
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; each includes scoped "
    "coverage. Three blind initial reviews, three original-reviewer confirmations and one "
    "bounded same-reviewer source-coverage addendum. Initial "
    "Claude's concurrent two-read response remains noncompliant and preserved; its confirmation "
    "is a complete serial correctness replay, not a diff-only check. All other tool traces "
    "and all reviewer process intervals are serial. Each initial review returned all26 new "
    "articles. Correctness returned all21 common payloads; consistency returned all69 "
    "confirmation payloads. Comprehensibility returned20 of21, then one complete previously "
    "partial family file in its addendum. Their verified union supplies all21 common payloads "
    "and all211 full families, not a fresh21-file replay. Initial "
    "GPT's label classification was sampled, not exhaustive. Its13 incorrect out-of-packet "
    "file requests and one web fetch were denied. Other unsuccessful calls and original "
    "reports remain preserved. No denied URL was retried and no permission was expanded. "
    "The access audit shows one initial GPT mistaken parent path was requested twice after "
    "denial, with no resource content returned. Broad no-denied-path-retried wording in "
    "earlier source/reviewer summaries is therefore superseded, not silently endorsed. "
    "Initial Grok did not locate some already-supplied primary entries and2464550; exact "
    "confirmation locations and full returns address that discovery limit. Delivery hashes "
    "and ranges prove evidence delivery, not comprehension, native-speaker or device acceptance."
)''' + source[end:]
replace('"batch": 187', '"batch": 189')
replace('reviewClosedPendingRecordsWithCards=898', 'reviewClosedPendingRecordsWithCards=918')
replace('"newArticleLintErrors": 0, "newArticleLintWarnings": 2, "verifiedLegacyAliasWarnings": 2',
        '"newArticleLintErrors": 18, "verifiedLegacyStructureDiagnostics": 18,\n'
        '    "newArticleLintWarnings": 1, "verifiedLegacyAliasWarnings": 1')
replace(
    '"Exact base11 errors/69 warnings; candidate retains11 errors/62 inherited warnings, plus2 explicitly verified alternate-array warnings on new cards. Raw combined lint is11/64."',
    '"Exact base2 errors/43 warnings; reused candidate retains2 errors/39 warnings. Added metadata resolves four reference warnings on来,船,風,類. New cards produce18 obsolete fixed-schema diagnostics and one source-verified alternate-primary-array warning. Raw combined lint remains20 errors/40 warnings, not green; current validator and batch auditor pass."')
replace(
    '"Zero raw problems; exposure has zero production/Starter/non-name one-holder hits, six latent collisions and two additional name-only one-holder cases."',
    '"Zero raw problems; exposure has zero production/Starter/non-name one-holder hits,16 latent collisions and one additional name-only one-holder case. Bounded ports, not arbitrary-pool or native certification."')
replace('"cardScopedOfferedReadings": 14, "selectedReadingRows": 16',
        '"cardScopedOfferedReadings": 13, "selectedReadingRows": 13')
replace('"readingDispositions": 25, "dictionaryFamilies": 244',
        '"readingDispositions": 19, "dictionaryFamilies": 211')
replace('"Ten meaning prompts and22 reading checks; no new meaning options or reading collision."',
        '"Ten meaning prompts and8 reading checks; no new meaning options or non-name reading collision. Newly reachable蒔/まき through薪 and鮎/あい through藍 are explicitly name-only."')
replace('"selectorInputsEqualInitialReview": False', '"selectorInputsEqualInitialReview": True')
replace(
    '"Only肝 and肝心 gain two direct exclusion pairs. No title, reading, curated key, primary identity or level changes. 肥\'s deduplication stemこ is distinct from queued answerこえる."',
    '"Exact signed initial/current invariants verify13 changed bodies and zero changed headers, membership, reciprocal mappings or reused passages. Before initial review,態 changed its curated trio to月/北/小 to prevent validてい from becoming wrong through new艇; original prose, readings, curation and six meaning exclusions remain."')
start = source.index('ledger["wordQuizAudit"]["evidence"] = (\n')
end = source.index('\nledger["sources"]["reviewCorrections"]["status"]', start)
source = source[:start] + '''ledger["wordQuizAudit"]["evidence"] = (
    "33 direct pairs,13200 full-pool and6600 partial-pool draws;16 word-reading targets/1600 "
    "draws and one reverse check bound to the committed manifest and all5615 word files. "
    "The complete unfiltered label dossier has39 targets/3900 draws and3668 distinct labels. "
    "No review-correction selector header changed; exact signed invariants retain all direct "
    "pairs and existing families. Sparse fixtures retain fewer choices. These are bounded "
    "ports and supplied evidence, not native or exhaustive semantic certification."
)''' + source[end:]
replace(
    '"status": "All processes/tools serial. Prior external observations remain author-attributed; no denied fetch was retried.",',
    '"status": "All confirmation processes/tools serial, including the complete correctness replay and one-file comprehensibility completion. Noncompliant initial Claude and the repeated denied GPT parent path remain preserved. No denied resource was obtained or permission expanded.",')
replace(
    'ledger["limits"] = acceptance["limits"]',
    'ledger["sources"]["reviewCorrections"]["reviewProcess"] += (\n'
    '    " Final access audit correction: one mistaken GPT parent path was denied twice in "\n'
    '    "the initial run. The earlier no-denied-path-retried wording is inaccurate; both "\n'
    '    "attempts returned no resource content. No permissions expanded or denied URL retried. "\n'
    '    "Grok confirmation skipped lines251-499 of one source file; a bounded same-reviewer "\n'
    '    "full-file addendum completed it, preserving the original failed coverage gate."\n'
    ')\n'
    'ledger["limits"] = acceptance["limits"]')
replace('"publishedAdditions": 888, "remaining": 340',
        '"publishedAdditions": 908, "remaining": 320')
effective = files / "b189-close-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
