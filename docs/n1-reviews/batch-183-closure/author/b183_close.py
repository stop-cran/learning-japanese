"""Archive B183's accepted reports and byte-exact evidence before publication."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b182_close.py").read_text("utf-8")
source = source.replace("b182", "b183").replace("B182", "B183").replace("batch-182", "batch-183")


def once(before, after):
    global source
    assert source.count(before) == 1, before
    source = source.replace(before, after)


once('len(trace["completeSharedArticlesVerified"]) == 25',
     'len(trace["completeSharedArticlesVerified"]) == 28')
start = source.index('for directory in ("b183-preflight-original"')
end = source.index('\n    source = files / directory', start)
source = source[:start] + '''for directory in (
    "b183-initial-runtime-draft", "b183-before-review-corrections",
    "b183-gates-draft", "b183-gates-corrected", "b183-gates-prefreeze",
    "b183-gates-review-supplement", "b183-gates-confirmation",
):''' + source[end:]
start = source.index("names = [")
end = source.index("\nfor name in names:", start)
source = source[:start] + '''
names = [
    "b183-acceptance.json", "b183-integration-evidence.json",
    "b183-local-proofs.json", "b183-reverse-kanji.json", "b183-word-reading-proof.json",
    "b183-meaning-regressions.json", "b183-kanji-meaning-proof.json",
    "b183-meaning-label-dossier.json", "b183-blind-regression.json", "b183-native-source.json",
    f"b183-manifest-{review[:12]}.json", f"b183-package-check-{review[:12]}.txt",
    "b183_proofs.py", "b183_option_dossier.py", "b183_sync_review.py",
    "b183_confirmation.py", "b183_panel.py", "b183_trace.py",
    "b183_integration.py", "b183_publish.py", "b183_close.py",
    "b183_blind_regression.py", "b183_native.py", "b183_gates.py",
    "b183_sync_initial.py", "b183_content.py", "b183_render.py", "b183_prepare.py",
    "b183-native-Words.kt", "b183-native-QuizBuilder.kt", "b183-native-KanjiReadings.kt",
    "b173_local_proofs.py", "b180_reverse_kanji.py", "b171_reverse_kanji.py",
    "b181_word_reading_proof.py", "b173_word_reading_proof.py",
    "b181_meaning_regressions.py", "b176_meaning_regressions.py", "b173_meaning_regressions.py",
    "b181_kanji_meaning_proof.py", "b181_manifest_evidence.py", "b171_manifest_evidence.py",
    "b180_freeze.py", "b182_close.py", "b181_panel.py", "b171_panel.py",
    "b182_trace.py", "b179_trace.py", "b177_trace.py", "b171_trace.py",
    "b175_integration.py", "b181_publish.py", "b171_publish.py",
]
''' + source[end:]
once('all 25 new articles fully returned', 'all 28 new articles fully returned')
once('"batch": 182,', '"batch": 183,')
once('    "intermediateCorrectionSnapshot": "fbbf6bcabad7c05ac8839a430fa2cf00ac64a7a6",\n', '')
once('len(proof["preExistingLint"]["draft"]["errors"]) == 19',
     'len(proof["preExistingLint"]["draft"]["errors"]) == 24')
once('len(proof["preExistingLint"]["draft"]["warnings"]) == 95',
     'len(proof["preExistingLint"]["draft"]["warnings"]) == 80')
once('manifest["verifiedRuntimeHashes"] == 10575', 'manifest["verifiedRuntimeHashes"] == 10613')
once('reviewClosedPendingRecordsWithCards=848', 'reviewClosedPendingRecordsWithCards=858')
start = source.index('ledger["finalCandidateChecks"] = {')
end = source.index('\nledger["sources"]["reviewCorrections"]["state"]', start)
source = source[:start] + '''
ledger["finalCandidateChecks"] = {
    "snapshot": review, "contentVersion": manifest["contentVersion"], "contentValidatorErrors": 0,
    "newArticleLintErrors": 0, "newArticleLintWarnings": 0, "batchAudit": "passed",
    "legacyLint": "24 unchanged inherited errors and 80 warnings; new-article lint is clean.",
    "readingExposure": "Zero production, Starter or one-holder hits; six latent nondrawable inventory cases.",
    "readingOptionsApproximation": "Raw exit 1 retained: fallback-key analysis ignores filled curated slots for 盲. Exact reachability and native-order sampling show no final collision in the named pools.",
    "cardScopedOfferedReadings": 14, "readingDispositions": 26, "dictionaryFamilies": 201,
    "reverse": "Ten meaning prompts and 28 reading cases; no newly exposed non-name collision. Six one-holder cases are explicitly nanori-only.",
    "indexedPackageCheckPassed": True, "exactCommittedRuntimeHashesVerified": 10613,
    "selectorInputsEqualInitialReview": True,
    "evidence": "docs/n1-reviews/batch-183-closure/author",
}
ledger["wordQuizAudit"]["evidence"] = (
    "28 direct word pairs, 11200 full-pool and 5600 four-word partial-pool draws; "
    "18 word-reading targets/1800 draws on the corrected candidate, bound to its manifest and all 5506 word files. "
    "The complete deduplicated label dossier covers all 18 new words and all pair counterparts: "
    "45 targets, 4500 additional samples and 4083 distinct labels including outside-tier samples. "
    "The original consistency reviewer inspected every confirmation payload. Earlier selector probes carry "
    "forward by exact metadata equality, not as fresh execution. Conservative tiers and samples do not certify arbitrary future pools.")
''' + source[end:]
start = source.index('ledger["limits"] = [')
end = source.index("\nsave(ledger_path, ledger)", start)
source = source[:start] + '''
ledger["limits"] = [
    "Three independent families and bounded confirmations; no native-speaker, phone, native-selector or whole-set acceptance.",
    "24 unchanged inherited lint errors and 80 warnings remain; new-article lint is clean.",
    "The retained reading-options report still exits 1 because its fallback approximation ignores filled curated slots. Original and intermediate collisions and the final exact bounded proof remain archived.",
    "Initial failed calls and two GPT confirmation failures remain preserved. All required confirmation payloads returned completely; this proves return coverage, not comprehension.",
    "Three short source clauses are recovered from prior successful author fetches, not fresh reviewer retrieval. Other author-observed dictionary claims retain their original attribution. No full proprietary entry is reproduced.",
    "Earlier all-pair/kanji/reverse/deduplicated-label samples carry forward by byte-identical selector headers after nine prose edits, not as fresh execution. Word-reading and manifest/package checks were rerun on the corrected candidate; six diagnostics matched byte-for-byte.",
    "Android #147 is separate; no checked RareHan codepoints occur in the 28 new articles. The user directed adding needed glyphs to app fonts after all N1 content is complete, rather than rewriting cards; that work has not started.",
    "Package limits, not legacy aggregate ZIP thresholds, remain the hard delivery gates. Publication receipts are separate.",
]
''' + source[end:]
once('"publishedAdditions": 838, "remaining": 390', '"publishedAdditions": 848, "remaining": 380')
exec(compile(source, str(files / "b183-close-effective.py"), "exec"))
