"""Archive B176 with its actual initial serialization exception, never relabel it."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_close.py").read_text("utf-8")
source = source.replace("b175", "b176").replace("B175", "B176").replace("batch-175", "batch-176")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change('        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1',
       '''        expected_maximum = 2 if stage == "initial" and name == "claude" else 1
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == expected_maximum''')
change('len(trace["completeSharedArticlesVerified"]) == 20', 'len(trace["completeSharedArticlesVerified"]) == 21')
change('len(proof["newArticleLintWarnings"]) == 2', 'not proof["newArticleLintWarnings"]')
change('len(proof["preExistingLint"]["draft"]["errors"]) == 11',
       'len(proof["preExistingLint"]["draft"]["errors"]) == 1')
change('len(proof["preExistingLint"]["draft"]["warnings"]) == 41',
       'len(proof["preExistingLint"]["draft"]["warnings"]) == 16')
change(
    "Three serial blind initial reviews and three serial same-reviewer bounded confirmations; one tool request per response.",
    "Three serial blind initial review processes and three serial same-reviewer bounded confirmations. Claude's initial run had one two-call concurrent response; its failed strict trace is retained and disclosed. All confirmation tools were serial; later compliance does not erase the initial exception.")
change('"batch": 175', '"batch": 176')
change('reviewClosedPendingRecordsWithCards=778', 'reviewClosedPendingRecordsWithCards=788')
change('"newArticleLintWarnings": 2', '"newArticleLintWarnings": 0')
change('"explainedKanaWarnings": proof["newArticleLintWarnings"],',
       '"newArticleWarnings": proof["newArticleLintWarnings"],')
change(
    "Eleven pre-existing reading-row omissions and 41 surviving pre-existing warnings; two additional explained kana-reuse warnings. Exact-base comparison and committed integrated rerun retained.",
    "One pre-existing 病/ヘイ omission and sixteen surviving pre-existing warnings. Exact-base comparison and committed integrated rerun retained.")
change(
    "One 朴/ハク superset flag; exact tested pools have no free fallback slot.",
    "Zero new-target problems; the printed word audit's 卯/ぼう is already drawable at base, as is 鵬/ぼう in the reverse proof.")
change(
    "Zero production, Starter-only or ordinary/non-name one-holder hits; 14 latent nondrawable inventory collisions retained.",
    "Zero production, Starter-only or ordinary/non-name one-holder hits; one latent nondrawable inventory collision retained.")
change('"exactCommittedRuntimeHashesVerified": 10339', '"exactCommittedRuntimeHashesVerified": 10370')
change(
    "Eleven pre-existing scoped legacy-lint errors, 41 surviving baseline warnings and two explained new kana-headword warnings remain explicit.",
    "One pre-existing scoped 病/ヘイ omission and sixteen surviving baseline warnings remain explicit; all 21 new articles are lint-clean.")
change(
    "The older reading-options superset reports one unreachable 朴/ハク candidate; bounded exact-pool proofs and sampled partial-pool word regressions are not native or arbitrary-pool execution.",
    "The old 卯/ぼう printed word flag and one latent nondrawable kanji-reading collision remain explicit. Bounded exact-pool proofs and partial-pool regressions are not native or arbitrary-pool execution.")
change(
    "Reviewer public fetch restrictions are preserved; the author's precise source rechecks are not relabeled as reviewers' independent fresh inspections.",
    "Reviewer public fetch restrictions and Claude's initial two-call serialization deviation are preserved. Strictly serial confirmations do not erase that history; author source rechecks are not reviewers' fresh fetches.")
change("twenty new articles", "21 new articles")
change('"publishedAdditions": 768, "remaining": 460', '"publishedAdditions": 778, "remaining": 450')
change(
    'ledger["limits"] = [',
    '''ledger["wordQuizAudit"]["reviewCorrections"]["verification"] = (
    "Passed exact initial-to-correction checks: four pairs, both orientations, 1600 full-pool "
    "before/after draws and 800 four-word partial-pool draws; original-reviewer confirmation retained.")
ledger["limits"] = [''')
exec(compile(source, str(files / "b176-close-effective.py"), "exec"))
