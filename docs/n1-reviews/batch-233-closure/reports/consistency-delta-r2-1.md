Snapshot: ae359f9bc8ed6960258ee97b8a45def858122e6e
Model: GPT-6.1 Sol (gpt-6.1-sol).

Read-only delta recheck, consistency/quiz-safety and scoped coverage, against base fa9043600f38145b32d425f23fe720a052e24d87 and prior review 1ee4cb8f02d0a81a61c4ca0b786a6d96457d45e1. No new actionable content findings. All nine remaining paths are CLEAN within this review's bounds. Supplied runtime/gate output is evidence I inspected, not execution by me.

## R1 reconciliation

| R1 item | Disposition | Evidence and remaining limit |
|---|---|---|
| Finding 1: 友誼/諮詢 alternative spellings rejected without hints | RESOLVED at content/parser boundary | Both front matters now carry precise structural hints, and their prose acknowledges the valid alternatives. Installed Type rows 9–24 return those hints; rows 12/20 still reject 友宜/咨詢 as expected for the now-constrained spelling exercise. Full paired output and revision comparison show no grade changes across 37 shared cases and exactly 16 hint changes. Neither hint reveals the complete answer. Native display of the parsed field was not observed; retain that explicit device/UI limit, not the former missing-content finding. |
| Finding 2: おおけさ offered as wrong for bare 大袈裟 | RESOLVED BY WITHDRAWAL | withdrawn.diff deletes the new word and reverses the two changes on 大; snapshot removes both scopes, declarations remove the three associated pairs/supports, and r2 word-reading output has only three new targets. All four links to 大袈裟 in 袈/裟 are now plain text. The supplied source clause confirms おおけさ belongs to noun senses, not equivalent adjective readings. Withdrawal prevents the bare-prompt ambiguity without falsely calling that reading invalid. |
| Lint integration blocker | WITHDRAWN AS A CONTENT DEFECT | Base schema explicitly permits phonetic-compound and optional phonetic. The current-validator excerpt reports 0 errors on r1. The frozen lean checker applies the same two failures to five published controls and the retained 諮 header. R2's ten ERROR lines are unchanged. Keep raw lint exit 1 / ten errors / four warnings as a historical-checker incompatibility limit, NOT a lint pass. No content relabeling or checker edit is warranted in this batch. The current-validator evidence supplied here is r1, not a fresh r2 run by me. |
| Optional 情誼 ID 1750420 | RESOLVED | 誼 Metadata now includes the ID; both added じょうぎ occurrences and “friendly feelings; fellowship” agree with the complete supplied entry. |
| Optional 袈裟 ID on 大 | MOOT | The new passage is removed with restoration to base. |
| 字通 scanner leads | WITHDRAWN as missing-vocabulary-ID claims / contextual disposition accepted | All four occurrences name the cited dictionary; the metadata-context evidence preserves the failed strict assertion rather than hiding it. They are not taught vocabulary requiring ID 5743792. |
| wago classification on 大袈裟 | MOOT | The word card is withdrawn. |

## Per-path verdicts

CLEAN means no actionable defect found in the authored scope and supplied bounded evidence. It does not certify every possible quiz draw or native UI behavior.

| Path | Consistency/quiz-safety | Scoped coverage |
|---|---|---|
| kanji/袈.md | CLEAN | CLEAN |
| kanji/裟.md | CLEAN | CLEAN |
| kanji/詢.md | CLEAN | CLEAN |
| kanji/誼.md | CLEAN | CLEAN |
| words/袈裟.md | CLEAN | CLEAN |
| words/友誼.md | CLEAN | CLEAN |
| words/諮詢.md | CLEAN | CLEAN |
| kanji/友.md | CLEAN | CLEAN |
| kanji/諮.md | CLEAN | CLEAN |

## Changed-passage and regression checks

- The seven new articles' identities, headings, kanji arrays, selected readings, and six reciprocal pairs agree with the declarations. Retained 友/諮 changes remain limited to the new word bullet and Metadata entry ID; their front matter is unchanged. Revision bindings identify 詢/友/諮 as unchanged from r1.
- No dangling link to words/大袈裟.md remains in the nine complete supplied article scopes. The withdrawal diff removes 大's added link. The remaining unlinked 大袈裟 references correctly retain おおげさ and acknowledge 大げさ. This is safe recognition prose, not an active bare-reading quiz. I did not perform a repository-wide dangling-link scan; supplied audit/pairs results provide integration evidence beyond the shown scopes.
- Withdrawal leaves 袈 and 裟 supported through 袈裟, and preserves ケ/サ practice. Four members remain, with three new word cards and two retained partners. This is a conservative safety correction, not unjustified scope expansion or an unsupported completion claim.
- Added 装 exclusions on 袈/裟 and 仲/縁 on 誼 match the Notes and retained-title evidence. They protect semantic overlap in both meaning directions, without claiming that every excluded item is an equivalent dictionary meaning. Full kanji-meaning stdout includes all four new pairs in both arm orders and the full-pool targets, with zero reported violations across the declared 25 pairs. No reading selector change is implied by these meaning-only additions.
- 誼's 情誼 reading, gloss, and ID agree with entry 1750420. 袈裟 now accurately distinguishes JMdict's shoulder-draped clothing sense from Digital Daijisen's sword-cut abbreviation rather than conflating the two second senses. Neither addition changes the quiz title or selected reading.
- Selected ケ, サ, ギ and empty 詢 quiz projections remain consistent with the complete cards. Recognition-only and source-only readings remain distinct. The supplied comparison reports byte-identical kanji-reading/literal-installed outputs; I did not reread r2's kanji-reading or literal-installed TSV. Intentional absence of 詢 prompts and null sparse-pool draws must remain described as unavailability, not successful questions.
- Full r2 word-reading output shows only 袈裟, 友誼, 諮詢 over 12 arms/768 supplied trials. 大袈裟 is no longer a target or the おおげさ donor previously shown in 袈裟's option union. The displayed remaining option unions introduce no attested equivalent reading identified in the supplied sources. This is bounded evidence, not an exhaustive guarantee.
- Full r2 word-meaning stdout covers both JpToEn and EnToJp, forward/reverse ordering, 15 exclusion pairs, and full-pool arms. I inspected the previously unread types of full-pool rows, including 袈裟, 親睦, 諮る, 諮問 and 諮詢. No new target/synonym exclusion failure is evident. Co-occurrence of overlapping words as distractors for unrelated camera/hotel questions is not itself a target-answer ambiguity.
- Type cues distinguish SAME-WORD alternative spellings (友宜/咨詢) from desired forms. Homophones 今朝/遊戯 and semantically overlapping 友情/友好/相談/諮問 are not automatically equivalent spellings; their Wrong grades do not independently establish a defect. Kana inputs retain KanaOnly grades. No changes to the underlying grader are claimed.
- Held 諄: revision-sources now supplies the frozen row with シュン, corroborating the frozen-reading mismatch in the hold reason. Four full held-family entries were not part of this recheck, so exhaustive verification of that support window remains UNVERIFIED. The conservative hold is still reasonable and does not declare ジュン or 諄い invalid.

## New actionable findings

None. No introduced content defect or scoped-coverage regression found in the inspected r2 delta and complete remaining article scopes.

## Optional suggestions

None required for this batch. Preserve the recorded limits when presenting acceptance: raw lean lint is failing, the metadata strict assertion is contextually dispositioned rather than passing, and handset/UI behavior is untested. Keep the withdrawn word's probe/decision as evidence; do not describe the withdrawal as a linguistic rejection.

## Exact material read

All paths below are under F = <writer-files>. One direct view per call, no batched calls.

Read fully, in the requested order:
1. b233-ae359f9bc8ed-blind\shared-read-list.json, then every listed file: 01-snapshot.json; 02-articles-01.txt; 02-articles-02.txt; 02-articles-03.txt; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml; 06-publisher-evidence.json; 08-article-delta.diff; 09-revision-bindings.json.
2. b233-ae359f9bc8ed-delta-evidence\revision-sources.json; jmdict-entries.xml; withdrawn.diff.
3. b233-r2-revision-comparison.json; b233-ae359f9bc8ed-gates-r2\results.json, lint.txt, meta_scan.txt, quiz_safety.txt; b233-r2-historical-classification.json; b233-r2-metadata-delta.json; b233-r2-metadata-context.json; b233-r2-source-check.json; b233-r2-type-boundary.json; b233-r2-pool-boundary.json; b233-r2-pairs-summary.txt; b233-ae359f9bc8ed-literal-installed\receipt.json.
4. b233-l1-lint-disposition.json; b233-l1-lint-schema-evidence\schema-lines.txt, base-phonetic-cards.txt, lean-lint-published-and-candidate.txt, current-validator.txt.

Additional TSV reads, all complete with no truncation:
- b233-ae359f9bc8ed-kanji\meaning-r2\stdout.tsv: lines 1–199, full-file read (150 partial-arm rows, 48 full-arm rows, result).
- b233-ae359f9bc8ed-words\reading-r2\stdout.tsv: lines 1–13, full-file read.
- b233-ae359f9bc8ed-words\meaning-r2\stdout.tsv: lines 1–253 in requested ranges 1–90, 91–180, 181–205, 206–230, 231–270 (last range reaches EOF at 253). This is the entire r2 word-meaning file, not just its summary; r1-only 大袈裟 arms are withdrawn and were not reread.
- b233-ae359f9bc8ed-type-r2\installed-stdout.tsv and without-target-declarations-stdout.tsv: lines 1–38 each, full-file reads (37 cases plus summary).

Limits: No commands, tests, Git, edits, other agents, other reviewers' reports, live dictionary fetches, raw manifest/hash recomputation, primary checkout, native screens, device/IME/handwriting/scheduler trial, or exhaustive seed/pool check. No access denial occurred. Hash equality, signed-manifest parsing, base restoration byte equality, and global integration counts are supplied receipt evidence, not independently recomputed by me. The inherited 竜 reading collision persists in both parent and candidate, with 8 versus 15 supplied N1 observations; it is not a newly introduced collision identity and it prevents any global claim of collision-free reading quizzes. The supplied pairs summary reports 2,399 active required pairs, all 810 frozen pairs present and no failed directions; I manually checked only the six batch reciprocal pairs in the supplied articles. Current scope is review of nine B233 paths, not final N1 project acceptance.