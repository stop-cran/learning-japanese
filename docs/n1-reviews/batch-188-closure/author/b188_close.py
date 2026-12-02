"""Archive B188 only after accepted confirmations and a compliant full correctness replay."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_close.py").read_text("utf-8")
source = source.replace("b187", "b188").replace("B187", "B188").replace("batch-187", "batch-188")


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace(
    '        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1',
    '        expected_calls = 0 if stage == "coverage" else (2 if name == "claude" and stage == "initial" else 1)\n'
    '        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected_calls')
replace(
    'for stage, snapshot in (("initial", state["snapshot"]), ("followup", review)):\n'
    '    for name, (model, facet) in PROFILES.items():',
    'for stage, names in (("initial", list(PROFILES)), ("followup", ["claude", "gpt"]),\n'
    '                     ("coverage", ["gpt"]), ("followup", ["grok"])):\n'
    '    snapshot = state["snapshot"] if stage == "initial" else review\n'
    '    for name in names:\n'
    '        model, facet = PROFILES[name]')
replace(
    '        else:\n'
    '            assert not trace["confirmationFilesWithoutExactFullReturn"]\n'
    '            assert len(trace["confirmationFilesVerified"]) == (69 if name == "gpt" else 24)',
    '        elif stage == "coverage":\n'
    '            assert trace["confirmationFilesWithoutExactFullReturn"] == ["confirm-ledger-requiredReciprocalPairs.txt"]\n'
    '            assert not trace["confirmationFilesVerified"] and not trace["reads"]\n'
    '        elif name == "gpt":\n'
    '            assert trace["confirmationFilesWithoutExactFullReturn"] == ["confirm-ledger-requiredReciprocalPairs.txt"]\n'
    '            assert len(trace["confirmationFilesVerified"]) == 72\n'
    '        else:\n'
    '            assert not trace["confirmationFilesWithoutExactFullReturn"]\n'
    '            assert len(trace["confirmationFilesVerified"]) == 25')
replace(
    '            "maxConcurrentToolCalls": 1, "maxToolRequestsPerResponse": 1,\n'
    '            "serialityCompliant": True,',
    '            "maxConcurrentToolCalls": expected_calls, "maxToolRequestsPerResponse": expected_calls,\n'
    '            "serialityCompliant": expected_calls <= 1,\n'
    '            "nonEvidentiaryAttempt": stage == "coverage",')
replace(
    '    "b188-gates-confirmation", "b188-gates-confirmation-final",',
    '    "b188-gates-confirmation",')
source = source.replace('10766', '10806')
replace(
    '    "b188_native_sources.py", "b188_gates.py",',
    '    "b188_native_sources.py", "b188_gates.py", "b188_reading_reconciliation.py",\n'
    '    "b188-reading-reconciliation.json", "b188-reading-plan.json",\n'
    '    "b188-reading-plan-first-failure.json", "b188_refreeze_source.py",\n'
    '    "b188-correction-freeze-before-lint-precision.json",\n'
    '    "b188_ci_run.py", "b188_ci_run_test.py", "b188-ci-discovery-regression-live.json",\n'
    '    "b188-confirmation-final-validation.txt", "b188-manifest-0302e4c5a6d0.json",\n'
    '    "b188-package-check-0302e4c5a6d0.txt", "b187_close.py", "b187_proofs.py",\n'
    '    "b188_complete_coverage.py", "b188_reconcile_coverage.py",\n'
    '    "b188-coverage-author-audit.json",')
replace(
    'for directory in (\n',
    'coverage = json.loads((runs / "gpt-confirmation-coverage.json").read_bytes())\n'
    'assert coverage["snapshot"] == review and coverage["confirmationFilesWithoutExactFullReturn"] == ["confirm-ledger-requiredReciprocalPairs.txt"]\n'
    'assert coverage["stageCounts"] == {"followup": 72, "coverage": 0}\n'
    'assert coverage["gateDisposition"] == "bounded-redundant-extract-limit"\n'
    'assert coverage["authorVerifiedExactPairSetEquality"] and coverage["sourceMappings"] == 39\n'
    'assert coverage["authorAuditSha256"] == sha((files / "b188-coverage-author-audit.json").read_bytes())\n'
    'assert set(coverage["confirmationFilesVerified"]) | set(coverage["confirmationFilesWithoutExactFullReturn"]) == set(json.loads((packet / "confirmation-inventory.json").read_bytes())["files"])\n'
    'for stage, digest in coverage["traces"].items():\n'
    '    assert sha((runs / f"gpt-{stage}-trace.json").read_bytes()) == digest\n'
    'plan(runs / "gpt-confirmation-coverage.json", "author/gpt-confirmation-coverage.json")\n'
    'plan(packet / "gpt-coverage-task.txt", "confirmation-packet/gpt-coverage-task.txt")\n'
    'for directory in (\n')
replace('== len(proof["verifiedLegacyAliasWarnings"]) == 2',
        '== len(proof["verifiedLegacyAliasWarnings"]) == 3')
replace('len(proof["preExistingLint"]["base"]["errors"]) == 11',
        'len(proof["preExistingLint"]["base"]["errors"]) == 5')
replace('len(proof["preExistingLint"]["base"]["warnings"]) == 69',
        'len(proof["preExistingLint"]["base"]["warnings"]) == 72')
replace('len(proof["preExistingLint"]["draft"]["errors"]) == 11',
        'len(proof["preExistingLint"]["draft"]["errors"]) == 5')
replace('len(proof["preExistingLint"]["draft"]["warnings"]) == 62',
        'len(proof["preExistingLint"]["draft"]["warnings"]) == 69')
start = source.index('identity = (\n')
end = source.index('\nledger["integration"]', start)
source = source[:start] + '''identity = (
    "Verified request/dispatch/response families: claude-sonnet-5.5 correctness, "
    "gpt-6.2-sol consistency and quiz safety, grok-4.7 comprehensibility; each includes scoped "
    "coverage. Three blind initial reviews, three original-reviewer confirmations and one "
    "non-evidentiary same-reviewer coverage attempt. Initial "
    "Claude's two-tool response remains noncompliant and preserved; its confirmation is a "
    "complete serial correctness replay, not a diff-only check. All other tool traces and all "
    "reviewer process intervals were serial. All30 initial new articles returned fully. "
    "Every confirmation returned all25 common payloads. Consistency returned72 of73 payloads "
    "initially; a misaddressed outside-packet read was denied. Its bounded completion attempt "
    "made no tool calls and added no evidence. The strict73-file gate remains failed for one "
    "unread derived pair checklist. Both complete mapping lists were read; the current author "
    "audit verifies all39 reciprocal pairs and exact equality with that required set. This "
    "documented redundant-extract limit is not a fabricated complete read or independent "
    "linguistic review. No denied request was retried and no permission was expanded. Claude's "
    "every-confirm-file wording is bounded by the25-file trace. Complete sources comprise244 "
    "pinned families. Delivery hashes/ranges establish "
    "evidence delivery, not comprehension, native-speaker or device acceptance."
)''' + source[end:]
replace('"batch": 187', '"batch": 188')
replace('reviewClosedPendingRecordsWithCards=898', 'reviewClosedPendingRecordsWithCards=908')
replace('"newArticleLintWarnings": 2, "verifiedLegacyAliasWarnings": 2',
        '"newArticleLintWarnings": 3, "verifiedLegacyAliasWarnings": 3')
replace(
    '"Exact base11 errors/69 warnings; candidate retains11 errors/62 inherited warnings, plus2 explicitly verified alternate-array warnings on new cards. Raw combined lint is11/64."',
    '"Exact base5 errors/72 warnings; candidate retains5 errors/69 inherited warnings, plus3 explicitly verified alternate-array warnings on new cards. Raw combined lint is5/72. Missing-Metadata warnings on店,行 and足 were removed. The original source wording conflated remaining and base counts; originals are preserved."')
replace(
    '"Zero raw problems; exposure has zero production/Starter/non-name one-holder hits, six latent collisions and two additional name-only one-holder cases."',
    '"Raw exit1 retains one static膜/ばく over-approximation and zero sampled PROBLEM lines. Six exact pools,22 one-holder cases and600 samples reconcile it. Exposure has zero production/Starter/non-name one-holder hits, ten latent collisions and zero additional name-only one-holder cases. Not native or arbitrary-pool certification."')
replace('"cardScopedOfferedReadings": 14', '"cardScopedOfferedReadings": 15')
replace('"readingDispositions": 25', '"readingDispositions": 19')
replace('"Ten meaning prompts and22 reading checks; no new meaning options or reading collision."',
        '"Ten meaning prompts and six reading checks; no new meaning options or reading collision."')
replace(
    '"Only肝 and肝心 gain two direct exclusion pairs. No title, reading, curated key, primary identity or level changes. 肥\'s deduplication stemこ is distinct from queued answerこえる."',
    '"Only胴 gains one direct exclusion,額. No title, reading, curated key, primary identity or level changes. The earlier unreviewed細胞 word quiz remains withdrawn because it generated validさいほう as wrong; both readings remain in recognition text."')
start = source.index('ledger["wordQuizAudit"]["evidence"] = (\n')
end = source.index('\nledger["sources"]["reviewCorrections"]["status"]', start)
source = source[:start] + '''ledger["wordQuizAudit"]["evidence"] = (
    "39 direct pairs,15600 full-pool and7800 partial-pool draws;20 word-reading targets/2000 draws "
    "bound to the committed manifest and all5599 word files. The unfiltered label dossier has46 "
    "targets/4600 draws and2721 indexed word/title records. Actual-initial/current regression "
    "covers the new胴/額 pair in both directions,400 full and400 partial draws,zero corrected "
    "forbidden hits. Sparse fixtures retain fewer choices. Complete pinned1454010 sense3 and "
    "1207500 sense1 support the ambiguous English frame label, not Japanese synonymy."
)''' + source[end:]
replace(
    '"status": "All processes/tools serial. Prior external observations remain author-attributed; no denied fetch was retried.",',
    '"status": "All confirmation processes/tools serial, including the complete correctness replay. The noncompliant initial Claude response remains preserved. External observations remain author-attributed; no denied fetch was retried.",')
replace('"publishedAdditions": 888, "remaining": 340',
        '"publishedAdditions": 898, "remaining": 330')
effective = files / "b188-close-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
