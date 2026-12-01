"""Archive B179's complete reports, source reconciliation and final checks."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b178_close.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
exec(compile(adapter, str(files / "b178-close-adapter.py"), "exec"))
source = source.replace("b178", "b179").replace("B178", "B179").replace("batch-178", "batch-179")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change('len(trace["completeSharedArticlesVerified"]) == 21', 'len(trace["completeSharedArticlesVerified"]) == 26')
change('len(proof["preExistingLint"]["draft"]["errors"]) == 9', 'len(proof["preExistingLint"]["draft"]["errors"]) == 37')
change('len(proof["preExistingLint"]["draft"]["warnings"]) == 39', 'len(proof["preExistingLint"]["draft"]["warnings"]) == 54')
change('"batch": 178', '"batch": 179')
change('reviewClosedPendingRecordsWithCards=808', 'reviewClosedPendingRecordsWithCards=818')
change(
    "Nine pre-existing reading-row omissions and 39 surviving pre-existing warnings; zero new-article warnings. The base has 42 warnings, reduced by three added metadata lines. Exact-base comparison and committed integrated rerun retained.",
    "37 pre-existing reading-row errors and 54 surviving pre-existing warnings; zero new-article warnings. The base has 59 warnings, reduced by five added metadata lines. Exact-base comparison and committed integrated rerun retained.")
change(
    "The older reading-options superset retains one classical 浸す/かす flag; exact full/Starter/Starter-plus-貸 pools have no free fallback slot after the author correction. The printed 香水/こうずい flag predates the batch; no new target reading problem.",
    "The older reading-options superset retains one 漆/しち flag. Eight exact before/after checks preserve the original Starter-padding hit and its correction; current full/Starter/one-holder checks have no drawable collision. No new target word-reading problem.")
change(
    "Zero production, Starter-only or ordinary/non-name one-holder hits; ten latent nondrawable inventory collisions retained. Three reverse KANJIDIC2 name-only observations involving 津/つ are disclosed separately.",
    "Zero production, Starter-only or ordinary/non-name one-holder hits; four latent nondrawable inventory collisions retained. Eleven reverse meaning prompts and 22 reverse reading checks found no newly reachable ordinary or name-only collisions.")
change('"exactCommittedRuntimeHashesVerified": 10429', '"exactCommittedRuntimeHashesVerified": 10465')
change(
    "Nine pre-existing scoped legacy-lint errors and 39 surviving baseline warnings remain explicit; all 21 new articles are lint-clean.",
    "37 pre-existing scoped legacy-lint errors and 54 surviving baseline warnings remain explicit; all 26 new articles are lint-clean.")
change(
    "The older reading-options superset retains its かす flag; exact tested pools cannot draw it. The 香水/こうずい word flag predates the batch. Three new reverse name-only observations are not ordinary reading metadata. Bounded ports and samples are not native or arbitrary-pool execution.",
    "The older reading-options superset retains its 漆/しち flag; exact tested pools cannot draw it. Meaning exclusions do not protect word-reading choices, whose builder uses exact-string deduplication. Bounded ports and samples are not native or arbitrary-pool execution.")
change("twenty-one new articles", "twenty-six new articles")
change('"publishedAdditions": 798, "remaining": 430', '"publishedAdditions": 808, "remaining": 420')
change(
    '    "b179-execution-notes.json",',
    '    "b179-execution-notes.json", "b179-gpt-followup-single-read-trace.json",')
change(
    '"29 direct pairs, 11600 full-pool and 5800 four-word partial-pool draws; "\n'
    '    "the two review-added pairs additionally have 800 actual-initial-snapshot comparisons and "\n'
    '    "400 partial-pool draws. No newly reachable cutoff label in their four directions. "',
    '"46 direct pairs, 18400 full-pool and 9200 four-word partial-pool draws; "\n'
    '    "the three review-added pairs additionally have 1200 actual-initial-snapshot comparisons and "\n'
    '    "600 partial-pool draws. No newly reachable cutoff or sampled label in their six directions. "')
exec(compile(source, str(files / "b179-close-effective.py"), "exec"))
