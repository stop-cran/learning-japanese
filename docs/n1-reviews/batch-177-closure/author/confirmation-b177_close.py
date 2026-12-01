"""Close B177 with its actual original reports, protocol exception and final evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_close.py").read_text("utf-8")
source = source.replace("b175", "b177").replace("B175", "B177").replace("batch-175", "batch-177")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change('        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1',
       '''        expected_maximum = 2 if stage == "initial" and name == "grok" else 1
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected_maximum''')
change('len(trace["completeSharedArticlesVerified"]) == 20', 'len(trace["completeSharedArticlesVerified"]) == 18')
change('len(proof["preExistingLint"]["draft"]["errors"]) == 11',
       'len(proof["preExistingLint"]["draft"]["errors"]) == 4')
change('len(proof["preExistingLint"]["draft"]["warnings"]) == 41',
       'len(proof["preExistingLint"]["draft"]["warnings"]) == 55')
change(
    "Three serial blind initial reviews and three serial same-reviewer bounded confirmations; one tool request per response.",
    "Three serial blind initial review processes and three serial same-reviewer bounded confirmations. Grok's initial run had one two-call concurrent response reading the same 沼 card; its failed strict trace is retained and disclosed. All confirmation tools were serial; later compliance does not erase the initial exception.")
change('"batch": 175', '"batch": 177')
change('reviewClosedPendingRecordsWithCards=778', 'reviewClosedPendingRecordsWithCards=798')
change('"explainedKanaWarnings": proof["newArticleLintWarnings"],',
       '"qualifiedSpellingReuseWarnings": proof["newArticleLintWarnings"],')
change(
    "Eleven pre-existing reading-row omissions and 41 surviving pre-existing warnings; two additional explained kana-reuse warnings. Exact-base comparison and committed integrated rerun retained.",
    "Four pre-existing 約/職 reading-row omissions and 55 surviving pre-existing warnings; two additional qualified 殖/増える and 殴/なぐる spelling-reuse warnings. Exact-base comparison and committed integrated rerun retained.")
change(
    "One 朴/ハク superset flag; exact tested pools have no free fallback slot.",
    "Zero static reading-option problems and zero word-reading problems in the modeled pools, including independently sourced 水槽/みずぶね and 日没/にちもつ alternatives.")
change(
    "Zero production, Starter-only or ordinary/non-name one-holder hits; 14 latent nondrawable inventory collisions retained.",
    "Zero production, Starter-only or ordinary/non-name one-holder hits; five latent nondrawable inventory collisions retained.")
change('"exactCommittedRuntimeHashesVerified": 10339', '"exactCommittedRuntimeHashesVerified": 10398')
change(
    "Eleven pre-existing scoped legacy-lint errors, 41 surviving baseline warnings and two explained new kana-headword warnings remain explicit.",
    "Four pre-existing scoped legacy-lint errors, 55 surviving baseline warnings and two qualified spelling-reuse warnings remain explicit; diagnostic print order is not a change of finding.")
change(
    "The older reading-options superset reports one unreachable 朴/ハク candidate; bounded exact-pool proofs and sampled partial-pool word regressions are not native or arbitrary-pool execution.",
    "Thirty-one note-location warnings and five latent nondrawable reading collisions remain explicit. One added meta-scan substring is not a whole-word citation gap. Bounded exact-pool proofs and partial-pool regressions are not native or arbitrary-pool execution.")
change(
    "Reviewer public fetch restrictions are preserved; the author's precise source rechecks are not relabeled as reviewers' independent fresh inspections.",
    "Reviewer public fetch denials, GPT's eight initially incorrect local paths, and Grok's initial two-call serialization deviation remain explicit. Correct-path serial confirmations do not erase that history; author source rechecks are not reviewers' fresh fetches.")
change("twenty new articles", "eighteen new articles")
change('"publishedAdditions": 768, "remaining": 460', '"publishedAdditions": 788, "remaining": 440')
change('ledger["limits"] = [',
       '''ledger["wordQuizAudit"]["evidence"] = (
    "Reviewed actual labels and sixteen direct pairs in both orientations; 6400 full-pool and "
    "3200 four-word partial-pool draws retained with exact-string reading and reverse proofs. "
    "GPT's initial review and same-session confirmation cover this facet; not arbitrary-pool or native execution.")
ledger["reviewCorrections"]["confirmation"] = {
    "snapshot": review, "reports": "../n1-reviews/batch-177-closure/reports",
    "status": "All three original reviewers confirmed their own assigned facets; original access and serialization limits retained."
}
ledger["limits"] = [''')
change('    "b177_publish.py", "b177_trace.py", "b177_manifest_evidence.py",',
       '''    "b177_publish.py", "b177_trace.py", "b177_manifest_evidence.py",
    "b177_gate_equality.py", "b177_confirmation.py", "b177_sync_review.py",''')
exec(compile(source, str(files / "b177-close-effective.py"), "exec"))
