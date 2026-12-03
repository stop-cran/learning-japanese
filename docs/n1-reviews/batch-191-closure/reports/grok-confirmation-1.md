Snapshot: current signed snapshot 6addb7535f4eed4299e389316620d6cf31bc8fec, contentVersion 03c1b0775e1f8160, as identified by the confirmation packet and the capture header. Initial reviewed snapshot remains fca8ad2e48d4a892fa5272d3510eb670d62a1e45. This round did not re-resolve the worktree HEAD. Original report left unchanged.

Scope: narrow same-facet confirmation, not a new whole-batch review. Re-read only kanji/朗.md and words/託す.md, plus the actual four-file diff (kanji/朗.md, words/託す.md, manifest.json, docs/n1-sources/batch-191-progress.json). Hash bindings: only those two runtime article hashes change; 朗 reading/practice metadata unchanged; 託す body unchanged. Correctness and consistency/quiz safety remain UNVERIFIED, not approved. No edits, publication, or other reviewers' reports.

Reconciliation: the original kanji/朗.md comprehensibility finding is resolved.

Current evidence: kanji/朗.md:43 now reads "Practice selects ほが.らか in 朗らか. ロウ has the linked example 朗詠, but it is not selected for practice." That matches the unchanged table row "on, not selected here" for ロウ (line 37) and the Common words link to 朗詠 (line 48). quizOnyomi remains [] and quizKunyomi remains [ほが.らか]. Desktop-06.png shows the full corrected sentence, content version 03c1b0775e1f8160, with the readings table fully visible. Mobile-06.png shows the same sentence wrapped and complete in prose; the third table column is still clipped at the initial 390px viewport. mobile-06-right.png shows the complete ロウ cell, including 朗詠 and "朗 supplies ロウ."

Changed-passage regression check, assigned facets only:
- kanji/朗.md: the one-sentence replacement introduces no new contradiction or missing distinction. Comprehensibility CLEAN. Scoped coverage remains CLEAN.
- words/託す.md: teaching body is identical. The only article change is quiz_exclusions adding 送る. That is unassigned quiz metadata, not a new learning claim. No comprehensibility or scoped-coverage regression. Verdict remains CLEAN / CLEAN. The 送る exclusion itself is not approved or rejected here.

Inherited verdicts, not newly read: the other 43 articles stay CLEAN / CLEAN for comprehensibility and scoped coverage from the initial review. Full common-sample coverage is inherited, not repeated. kanji/朗.md comprehensibility moves from NEEDS FIX to CLEAN because the finding is resolved.

Findings: none open. No new finding.

Optional, preserved, not re-litigated:
- Unexplained editorial terms remain in other cards' reading rows (kanji/覇.md, 訂.md, 託.md, 詐.md, 詠.md, words/歌う.md). Not re-read this round.
- words/託す.md still names the pretext sense without an example. The body was not changed, so this stays optional.

Limits:
- Correctness and quiz safety were not reviewed. The progress-ledger claim about 送る and JMdict 1610210 sense 2 was not independently checked against words/送る.md.
- Render evidence this round: images actually inspected are desktop-06.png, mobile-06.png, mobile-06-right.png, and mobile-19-right.png. mobile-19-right.png shows the complete 託 typical-words cells, including the source-only rows clipped at rest. scroll-checks.json is supplied mechanical evidence that a synthetic horizontal wheel moved all 25 kanji tables from 0 to 251, reported allLastCellsFit, and returned to start. I did not drive that scroll and did not open the other 23 right-edge images. This is not Android, phone, or touch-discovery acceptance. The initial mobile viewport still does not show every column at once.
