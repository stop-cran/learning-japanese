"""Archive B178's actual reports, corrected quiz proofs and integrated evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_close.py").read_text("utf-8")
source = source.replace("b175", "b178").replace("B175", "B178").replace("batch-175", "batch-178")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change('len(trace["completeSharedArticlesVerified"]) == 20', 'len(trace["completeSharedArticlesVerified"]) == 21')
change('len(proof["newArticleLintWarnings"]) == 2', 'len(proof["newArticleLintWarnings"]) == 0')
change('len(proof["preExistingLint"]["draft"]["errors"]) == 11', 'len(proof["preExistingLint"]["draft"]["errors"]) == 9')
change('len(proof["preExistingLint"]["draft"]["warnings"]) == 41', 'len(proof["preExistingLint"]["draft"]["warnings"]) == 39')
change('"batch": 175', '"batch": 178')
change('reviewClosedPendingRecordsWithCards=778', 'reviewClosedPendingRecordsWithCards=808')
change('"newArticleLintWarnings": 2', '"newArticleLintWarnings": 0')
change('"explainedKanaWarnings": proof["newArticleLintWarnings"],', '"newArticleWarnings": proof["newArticleLintWarnings"],')
change(
    "Eleven pre-existing reading-row omissions and 41 surviving pre-existing warnings; two additional explained kana-reuse warnings. Exact-base comparison and committed integrated rerun retained.",
    "Nine pre-existing reading-row omissions and 39 surviving pre-existing warnings; zero new-article warnings. The base has 42 warnings, reduced by three added metadata lines. Exact-base comparison and committed integrated rerun retained.")
change(
    "One 朴/ハク superset flag; exact tested pools have no free fallback slot.",
    "The older reading-options superset retains one classical 浸す/かす flag; exact full/Starter/Starter-plus-貸 pools have no free fallback slot after the author correction. The printed 香水/こうずい flag predates the batch; no new target reading problem.")
change(
    "Zero production, Starter-only or ordinary/non-name one-holder hits; 14 latent nondrawable inventory collisions retained.",
    "Zero production, Starter-only or ordinary/non-name one-holder hits; ten latent nondrawable inventory collisions retained. Three reverse KANJIDIC2 name-only observations involving 津/つ are disclosed separately.")
change('"exactCommittedRuntimeHashesVerified": 10339', '"exactCommittedRuntimeHashesVerified": 10429')
change(
    "Eleven pre-existing scoped legacy-lint errors, 41 surviving baseline warnings and two explained new kana-headword warnings remain explicit.",
    "Nine pre-existing scoped legacy-lint errors and 39 surviving baseline warnings remain explicit; all 21 new articles are lint-clean.")
change(
    "The older reading-options superset reports one unreachable 朴/ハク candidate; bounded exact-pool proofs and sampled partial-pool word regressions are not native or arbitrary-pool execution.",
    "The older reading-options superset retains its かす flag; exact tested pools cannot draw it. The 香水/こうずい word flag predates the batch. Three new reverse name-only observations are not ordinary reading metadata. Bounded ports and samples are not native or arbitrary-pool execution.")
change("twenty new articles", "twenty-one new articles")
change('"publishedAdditions": 768, "remaining": 460', '"publishedAdditions": 798, "remaining": 430')
change('    "b178_publish.py", "b178_trace.py", "b178_manifest_evidence.py",',
       '''    "b178_publish.py", "b178_trace.py", "b178_manifest_evidence.py",
    "b178_gate_equality.py", "b178_confirmation.py", "b178_sync_review.py",
    "b178_review_meaning.py", "b178-review-meaning-regressions.json",
    "b178-meaning-regressions.json", "b178-reverse-kanji.json",
    "b178-execution-notes.json",''')
change('"b178-tool-tests-corrected.txt"', '"b178-tests-review-fixes.txt"')
change('ledger["limits"] = [',
       '''ledger["wordQuizAudit"]["evidence"] = (
    "29 direct pairs, 11600 full-pool and 5800 four-word partial-pool draws; "
    "the two review-added pairs additionally have 800 actual-initial-snapshot comparisons and "
    "400 partial-pool draws. No newly reachable cutoff label in their four directions. "
    "Complete native-source port, label results and exact-string reading proofs retained; not native execution.")
ledger["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-178-closure/reports",
    "status": "All three original reviewers confirmed their assigned facets and scoped coverage; original source-access limits retained."
}
ledger["limits"] = [''')
exec(compile(source, str(files / "b178-close-effective.py"), "exec"))
