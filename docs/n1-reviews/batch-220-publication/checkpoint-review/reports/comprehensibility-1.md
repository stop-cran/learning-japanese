B220 issue-#60 checkpoint re-review — comprehensibility facet (`01-draft.md`, SHA-256 `6adb3c55c4db15effa48547ff4d71f56ed1f5d25e40629264a174e364fa7a760`, frozen packet `b220-checkpoint-v2-review-fe507a8fb585`).

### Overall Verdict
**CLEAN**

### Status of First-Round Findings and Suggestions
- **Finding 1 (Medium — missing causal link in accounting note):** **resolved.** Line 13 now states the pre-stated post-publication totals (`1,124 delivered, 104 remaining`), explains that the receipt recorder adds the batch size (`4`) to its starting totals, and shows why starting from B219's totals (`1,120 delivered, 108 remaining`) prevented double-counting.
- **Finding 2 (Low — accounting note buried in dense review paragraph):** **resolved.** `**Accounting note:**` is now its own paragraph (line 13) with its `[Publication ledger]` link attached directly, `**Review:**` ends with `[Review reconciliation]` (line 11), and `The N1 project remains open.` stands on its own final line (line 15).
- **Optional suggestion (a) (name JMdict at first mention of "the pinned dictionary"):** **resolved.** Line 5 now reads `the pinned dictionary (JMdict)`.
- **Optional suggestion (b) (accurately describe how the six optional suggestions were handled):** **resolved.** Line 11 now reads `six optional suggestions; the reconciliation records how each was handled.`
- **Optional suggestion (c) (plainer wording than "Android import receipt"):** **resolved.** Line 11 now reads `A limited number of quiz trials ran on the Android core code, not on a phone. No Android importer check of this batch's packages was recorded, and no handset or font coverage is claimed.` This is plain English and avoids overstating "not recorded" as "not run".

### Assessment of Changed Passages (for issue #60 readers without internal files)
- **Line 5 (`the pinned dictionary (JMdict)`):** Clear; establishes what "the pinned dictionary" refers to here and on line 7.
- **Line 7 (`In every deck tested (128 trials each)`):** Clear and concrete; communicates bounded trial scope without jargon.
- **Line 11 (`six optional suggestions; the reconciliation records how each was handled` & Android core/importer wording):** Clear, accurate in tone, and plainly separates what ran (limited quiz trials on Android core code) from what was not recorded or claimed (Android importer check, phone/handset, font coverage).
- **Line 13 (`**Accounting note:** ...`) and Line 15 (`The N1 project remains open.`):** Self-contained, scannable, and easy to follow without opening the progress ledger.

### Regressions or New Clarity Problems in Unchanged Text
None found.

### Sources Actually Read (in full via `view` during this re-review)
- `b220-checkpoint-v2-review-fe507a8fb585\inventory.json`
- `b220-checkpoint-v2-review-fe507a8fb585\01-draft.md` (lines 1–15)
- `b220-checkpoint-v2-review-fe507a8fb585\02-delivery.json` (lines 1–42)
- `b220-checkpoint-v2-review-fe507a8fb585\03-accounting.json` (lines 1–25)
- `b220-checkpoint-v2-review-fe507a8fb585\04-scope.json` (ranges 1–150, 151–300, 301–450)
- `b220-checkpoint-v2-draft.diff`

### Limits
- Read-only comprehensibility re-review of the frozen v2 packet and diff; did not independently inspect git commit objects in the worktree or live GitHub URLs, relying on `02-delivery.json`, `03-accounting.json`, and `04-scope.json` for underlying facts.
- Covers clarity, tone, self-containment, and limit presentation only; not a factual/cryptographic audit or permission to post.