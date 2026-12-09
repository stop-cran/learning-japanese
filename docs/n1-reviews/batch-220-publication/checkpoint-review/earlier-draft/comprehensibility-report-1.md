B220 issue-#60 checkpoint review — comprehensibility facet (`01-draft.md`, frozen packet `fe507a8fb585bc8afdd06f5a5e6f429cf8e08de3`, content commit `aebbea18401491e8cf41f12e2db1eb440c18f9d5`).

### Overall Verdict
**NEEDS FIX**

### Paragraph Verdicts

| Paragraph | Line(s) | Verdict | Notes |
| --- | --- | --- | --- |
| Heading (`### B220: 玲・琉・琢・琳`) | 1 | CLEAN | Clear and scannable. |
| Paragraph 1 (Progress & accounting summary) | 3 | CLEAN | Plainly states delivered vs. remaining counts and separate tallies. |
| Paragraph 2 (Batch contents, recognition-only readings, 瑚 hold) | 5 | CLEAN | Clearly explains what was added, defines recognition-only readings inline ("shown for recognition only, not practiced"), and makes the 瑚 hold self-contained without opening other files. |
| Paragraph 3 (`Why is りんは a wrong answer for 琳派?`) | 7 | CLEAN | Self-contained and easy to follow: clearly contrasts `光琳派` (`こうりんは`) with `琳派` (`りんぱ`) and explains why `りんは` is a valid wrong option. |
| Paragraph 4 (`Delivery`) | 9 | CLEAN | Clear links, plain-English verification ("downloaded without credentials"), no unexplained shorthand. |
| Paragraph 5 (`Review` + `Accounting note`) | 11 | NEEDS FIX | Missing causal link in the accounting note; accounting note and limits are also buried inside a dense 10-sentence paragraph. |

### Findings

1. **Missing causal link in the accounting note**
   - **Severity:** Medium
   - **Line:** 11
   - **Passage:** `**Accounting note:** the content commit's progress ledger already gave the post-publication counts while publication was still pending. The receipt was therefore recorded from the B219 receipt's counts, and the result matches the count of published cards.`
   - **Problem for the reader:** Without knowing the batch's internal tooling, "therefore" does not follow. A reader who does not know that the publication recorder *adds the batch size (4) to its input counts* cannot tell why already having post-publication counts required starting from B219's counts—or whether "recorded from the B219 receipt's counts" means B219's old totals were kept or incremented.
   - **Remedy:** State the reason briefly in plain English, e.g.: `**Accounting note:** the content commit's progress ledger already showed the post-publication totals (1,124 delivered, 104 remaining) while publication was still pending. Because the receipt recorder adds the batch size (4) to its starting counts, it was run from the B219 receipt's totals (1,120 / 108) to avoid double-counting; the recorded result matches the count of published cards.`

2. **Accounting note buried inside a dense review paragraph**
   - **Severity:** Low
   - **Line:** 11
   - **Passage:** `**Review:** ... A two-card 九+句 quiz, older than this batch, still shows く, also a real reading of 九, as a wrong option. **Accounting note:** ... [Review reconciliation](...) · [Publication ledger](...). The N1 project remains open.`
   - **Problem for the reader:** Ten sentences covering review scope, optional suggestions, validator/test counts, older lint output, Android/handset limits, a pre-existing quiz bug, the accounting note, links, and project status are packed into one block, burying the accounting note and separating the `[Review reconciliation]` link from the sentence that mentions it.
   - **Remedy:** Put `**Accounting note:**` in its own paragraph so both the review limits and the accounting note are easy to scan.

### Optional Suggestions (Non-blocking)
1. **Line 5 (`the pinned dictionary`):** Name it on first mention—`the pinned dictionary (JMdict)`—so readers who do not recall the repository's dictionary source know which dictionary is meant (Lines 5 and 7).
2. **Line 11 (`six optional suggestions; the reconciliation explains why the cards were left unchanged`):** Per `04-scope.json`, five were optional card-text suggestions left unchanged and one (`evidence-labels`) was a reporting/labelling note applied in the closure and checkpoint. Phrasing this as `six optional suggestions; the reconciliation records how each was handled` (or `five optional card suggestions, left unchanged, and one evidence-labelling note`) is more accurate for a reader who clicks through.
3. **Line 11 (`no Android import receipt was produced for this batch`):** "Android import receipt" is slightly internal shorthand; phrasing it as `no Android app import check was run for this batch` (or `no Android import receipt (app-side import check) was produced`) is plainer for outside followers.

### Sources Actually Read
- `<writer-files>\b220-checkpoint-review-fe507a8fb585\inventory.json`
- `01-draft.md` (full, lines 1–11)
- `02-delivery.json` (full, lines 1–42)
- `03-accounting.json` (full, lines 1–25)
- `04-scope.json` (full, read serially in ranges 1–150, 151–300, 301–450)

### Limits of This Review
- Read-only comprehensibility review of the frozen checkpoint packet (`fe507a8fb585`); did not independently inspect git commit objects in the worktree (`docs/n1-reviews/batch-220-closure/reconciliation.md`, `docs/n1-sources/batch-220-progress.json`) or live GitHub URLs, relying on `02-delivery.json`, `03-accounting.json`, and `04-scope.json` for underlying facts.
- Covers clarity, tone, jargon/shorthand, and limit presentation only; not a factual/cryptographic audit or a learner-article review, and does not grant permission to post.