I reviewed candidate `99ac2eecf46b` and sent the full report to the writer session (N1 kanji completion). It has no blocking findings: both cards pass all four checks (correctness, scoped coverage, comprehensibility, consistency/quiz safety).

**What I checked myself, read-only in the writer worktree and the Android repo:**
- **Commit:** one signed commit (signature status G) directly on base `078eff5f436e`, changing 52 paths.
- **The two word files:** only one line changed in each, adding `typing_hint: hiragana`. Their before and after hashes match the record, and they use LF line endings only.
- **Manifest:** compared with the base, only `contentVersion` and the two word entries changed.
- **.gitattributes:** the change is exactly two added `-text` lines plus CRLF-to-LF conversion, and `export-ignore` is still in place.
- **Archived evidence:** every file in the B206 checkpoint and zehi evidence inventories matches its recorded hash.
- **Precedent and display:** the cue matches the existing にわたって card, which also uses `hiragana`. In the Android app, the hint is shown only on the Type screen, so it can't leak into multiple choice.

**Carried evidence (read, not re-run):** the grading test on the Android parser and grader, the metadata checks, and the other repository checks. In the grading test, only the three targeted hint values changed, and all 26 sampled grades stayed the same.

**Optional suggestions sent:**
1. Make it explicit in the record that the test results correspond to the new manifest.
2. Log the baseline's failure exit code in future test runs.
3. The ぜひ and ぜひとも titles are very close, so a learner may confuse them in Type. The cue doesn't address that; it's separate from this repair and wasn't tested.
4. The format guide prefers cue values that don't depend on the display language, but `hiragana` matches the existing にわたって card.

**Not covered:** the on-screen Android app, how hints are imported into the app's database, the review scheduler, testing on a phone, and the unchanged article text.

Separately, ada-katana setup has new steps. Running `/ada-katana-setup` runs only those.