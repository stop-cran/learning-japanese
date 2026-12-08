B219 second confirmation — consistency/quiz safety + scoped coverage

Candidate f744f8514800e43615198a60ba6d4e2976a204ba; single parent independently verified as 4705540a243de734e8d9d0314383179717321a09. contentVersion 7b711a15b095b92c; independently computed manifest SHA-256 f75d96ccc6abc086221b47c3ec454a582b52bb9d86767bb8a4b95fdda2f74e85.

F2 is RESOLVED. Both requested directed answers now grade Alternative; reverse answers remain Wrong as intended. No new regression found in the fifteen-path scope from correction 25. F1 remains the same partially resolved, documented, NONBLOCKING stocked-pool residual—not a repaired arbitrary-source defect. No remaining publication blocker identified in this assigned facet, subject to the same explicit limits; this is not publication or handset acceptance.

| path | consistency/quiz safety | scoped coverage |
|---|---|---|
| <worktree>\kanji\燎.md | CLEAN | CLEAN |
| <worktree>\kanji\燦.md | CLEAN | CLEAN |
| <worktree>\kanji\爾.md | NEEDS FIX | CLEAN |
| <worktree>\kanji\玖.md | CLEAN | CLEAN |
| <worktree>\kanji\九.md | CLEAN | CLEAN |
| <worktree>\kanji\原.md | CLEAN | CLEAN |
| <worktree>\kanji\来.md | CLEAN | CLEAN |
| <worktree>\kanji\火.md | CLEAN | CLEAN |
| <worktree>\kanji\然.md | CLEAN | CLEAN |
| <worktree>\words\燎原の火.md | CLEAN | CLEAN |
| <worktree>\words\燦然.md | CLEAN | CLEAN |
| <worktree>\words\爾来.md | CLEAN | CLEAN |
| <worktree>\words\九.md | CLEAN | CLEAN |
| <worktree>\words\以後.md | CLEAN | CLEAN |
| <worktree>\words\以降.md | CLEAN | CLEAN |

Table qualifications: 爾 keeps NEEDS FIX to avoid erasing the real custom/two-card reading defect, not because it blocks this bounded batch. 九 verdicts cover B219 changes and retain the inherited limitation below. Coverage CLEAN means the scoped review is complete, not universal quiz/linguistic/source-context certification.

Prior-item reconciliation

F2 — RESOLVED; HIGH confidence within the compatible-client/native-core boundary. Locations: words/以後.md:10 and its added Synonyms paragraph; words/以降.md:10 and its added Synonyms paragraph; words/爾来.md added Synonyms paragraph after the existing comparison paragraph.

The full current bodies and diff 25 show exactly one typing_alternatives: [爾来] declaration on each retained card. 爾来 itself still has no typing_alternatives and retains the explicit 爻-first/来-last spelling cue. The rebuilt 23-reverse-type-context.json binds these article hashes and prompts to f744f851; 08-type-installed.tsv records:

| Asked Type card | Typed answer | Recorded verdict | Adjudication |
|---|---|---|---|
| 以後 | 爾来 | Alternative | Required correction confirmed |
| 以降 | 爾来 | Alternative | Required correction confirmed |
| 以来 | 爾来 | Wrong | Intended suffix-cued prompt unchanged |
| 爾来 | 以来 | Wrong | Intended explicit spelling cue unchanged |
| 爾来 | 以後 | Wrong | Intended explicit spelling cue unchanged |
| 爾来 | 以降 | Wrong | Intended explicit spelling cue unchanged |

Other recorded controls preserve 爾来→爾来 Exact, 爾来→じらい KanaOnly, and 爾来→而来/地雷/爾後 Wrong; the 燎原の火, 燦然 and 九 cue-sensitive answers and the existing ちょっと→少し Alternative control retain their outcomes. These are native-core receipt results read this round, not executions I reran.

I also freshly read actual pinned fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20 TypedAnswer.kt. It resolves alternatives from the asked card, accepts the alternative's exact normalized written form as Alternative, and does not infer a reciprocal or transitive declaration. Exact primary answers still precede alternatives. An alternative's reading can yield KanaOnly, not exact written-form credit; this is the existing contract, not an unintended broad synonym or spelling alias. Thus these two declarations do not accept 以後 for 以降, accept 而来 merely because it shares a reading, or change 爾来's own cross-answer behavior. Those additional inputs were reasoned from the directly read source; I am not claiming additional executed trials beyond the supplied 42.

All three explanations accurately scope acceptance to these English Type prompts and the overlapping adverbial sense, state that the reverse does not apply, and retain the real attachment/future-reference distinctions. 爾来 explicitly says the words are not interchangeable. The paragraphs do not turn noun/adverb tag lists into a demand to realize every part of speech simultaneously, and do not claim that 爾来 replaces direct attachment such as 来週以降. The 以後 forward-from-now example and the 以降 future time-point example remain intact. No additional spelling cue is used to hide these semantic collisions.

Meaning protection remains separate: 爾来's existing exclusions still name 以後 and 以降; the 以後/以降 direct exclusion also remains. The new alternatives neither replace nor remove any meaning exclusion, alter readings, tags, titles, IDs, kanji membership, JLPT values or distractors, nor change constituent allocation. The added links resolve to the existing accepted words. No new consistency/quiz issue found from these declarations.

F1 — conclusion UNCHANGED: PARTIALLY RESOLVED; P2/medium residual; HIGH confidence in defect, bounded operational conclusion. Location kanji/爾.md:9–12 and :40. Historical on-reading デイ is still acknowledged in prose but absent from the pinned full [ジ, ニ] list. The current receipt records the same synthetic 爾+泥 failure in 128/128 trials, offering じ|ない|でい|で with only じ correct. It remains a valid ON reading rather than a wrong-kind kun/nanori hit.

The f744f851-bound pool receipt has the same source/input/output hashes and same ranking evidence as before: full/N1-inclusive pools guarantee eleven safe preceding keys; Starter containing both cards guarantees 7/8/8/9 across all subsets of the optional 両/爽 donors. Those stocked arms record 0/128 bad offers and have an ordering bound independent of donor shuffles. Nothing in diff 25 changes a kanji reading, donor or caller. I carry forward the previous direct source verification that all installed stack cards, not only scheduled/unlocked targets, feed the selector. The R2 contentCandidate label on 23-caller-source-trace.json remains disclosed historical provenance, not a purported current content run; the current pool receipt and unchanged readings supply the bridge.

Accordingly F1 remains NONBLOCKING for the demonstrated stocked-pool B219 boundary, not fixed for arbitrary custom/artificial sources. General remedy remains compatible separately protected readings or an owner-approved frozen-source-policy change, keeping practice at ジ. Blindly inserting デイ into the frozen full list still violates the audited source contract. No change to that policy is requested in this correction.

Inherited 九 きゅう/く limitation — unchanged and inherited, not a B219 regression. The earlier base/current sparse reading witness remains relevant; the Type cue selects 九/きゅう but does not disambiguate a reading-only question. Diff 25 does not touch 九 or its reading pool. Do not recast this as introduced by 玖 or newly fixed.

Regression and coverage adjudication

No new actionable findings; no optional style changes requested. Fresh immutable Git inspection confirms the single parent and exactly five changed paths: the three word articles, progress ledger and manifest. Diff 25's runtime content changes are limited to the two directed declarations and three matching explanations. The ledger accurately raises changedRetainedWordArticles from one to three and records the directed acceptance; I did not treat its rationale as independent proof.

All fifteen supplied bodies were read fully. The seven new articles retain the previously cleared sections, selected reading allocations, source-only/recognition distinctions and nine reciprocal support pairs. The eight retained articles are assessed for changed passages/direct interactions, not as an unrestricted audit of their entire historical vocabulary families. 燎 リョウ/原 ゲン/火 ひ, 燦 サン/然 ゼン, 爾 ジ/来 ライ, and 玖 キュウ supported by 九 remain consistent. The three primary entries still identify sense 1. New 伊/之 guards on 爾 and upstream demonstrative-body integration are unchanged from the prior confirmation; the current meaning/sense receipt reports no bad arms or missing primary senses.

Fresh independent manifest verification: all fifteen immutable candidate article blobs match their manifest entries under the documented CRLF→LF normalization. The manifest byte hash and contentVersion match the assigned values. The previous twelve unchanged article hashes remain unchanged; only 爾来/以後/以降 move. Actual parent/path inspection corroborates the packet's limited correction scope.

The four full desktop/mobile captures of 以後 and 以降 show the new paragraphs legibly within the expected sections, with working-looking link presentation, no observed clipping/overflow or lost examples. This is observation of local browser renders, not actual interaction or Android UI acceptance.

Evidence actually read this round

Packet: <writer-files>\b219-f744f8514800-blind.

Fresh FULL reads: shared-read-list.json; 00-readme.txt; 01-snapshot.json; all three 02-articles files (all fifteen bodies); 03-retained.diff; 05-selected-families.xml; 17-since-initial-review.diff; 24-upstream-integration.diff; 25-since-r3i.diff. 04-declarations.json read in exactly nonoverlapping ranges 1–250, 251–500, 501–EOF, reaching its 725-line end. Named full common files returned without truncation.

Fresh FULL additional reads: my own previous delta-r3i/report-1.md; 23-reverse-type-context.json; 08-type-installed.tsv; 23-native-reading-pool-bound.json; 23-meaning-and-sense-regression.json; 23-caller-source-trace.json; 10-lint-delta-since-r3i.json; 15-links.json; 19-reciprocity.json; 22-coordinator-android.json; inventory.json; 16-canonical-validator.txt. No other review reports or session histories were read.

Fresh direct source/commands: immutable f744f851 manifest and fifteen article blobs for canonical hashing, actual parent and changed-path listing; complete pinned native TypedAnswer.kt. The earlier direct content-format/selector/caller/frozen-source checks are carried forward as previously performed, not represented as new reads this round. No fresh publisher fetches this round; the previously read publisher support for F1/temporal overlap is carried forward because the relevant meanings/readings are unchanged.

Images actually viewed this round: b219-f744f8514800-render\desktop-10.png, desktop-11.png, mobile-10.png, mobile-11.png. Other prior-candidate image observations are carried forward only for unchanged content, not called fresh images.

Accepted-as-recorded results and limits

The 42 Type trials, rebuilt pool/sense receipts, local import/package receipt, link statuses, historical reciprocity cohort and lint comparison are read evidence, not tests/builds/imports rerun by me. 22 records four packages, 11,505 files, 2,110 kanji, 5,873 words and zero problems; its incremental reciprocal cohort is 2,348 distinct pairs with no missing directions. 19's separate authoring cohort is 2,294 required pairs with 810 frozen/active and no failures/absences. These cohorts are not interchangeable. The added retained word paths are not listed in 22's thirteen-document incremental reciprocal reparse cohort; that receipt alone is not claimed as independent native parsing proof for their new alternatives. Their declarations, hash bindings and candidate-bound core grades were checked separately as above.

15 records 103 local links and the shown external 200 statuses. Reachability is not publisher support for a claim. I inspected the new relative link targets through the supplied full articles and manifest hashes, not by clicking the rendered pages.

The legacy lint receipt still reports eleven errors and twenty-nine warnings, not a clean lint. Its comparison records identical errors; warning-count changes are explained as prior 朝 scope dirt removal plus two inherited multiline Dictionary warnings newly entering scope through 以後/以降. The actual article bodies retain explicit JMdict IDs on their continuation lines, so these two new scope warnings are not evidence of missing citations. I did not independently reproduce the tool's historic dirty-worktree scope. The current canonical-validator receipt separately says zero errors; I read that output, did not rerun it. Other gate byte-identity and budget values are recorded claims, not fresh execution.

Prior comprehensive coverage measurements and limitations are carried forward for unchanged content, not expanded: no exhaustive random/arbitrary-source guarantee, native importer/Room/scheduler/device/font certification, all-76-family reread, global naturalness/originality or six-example-source-context certification. The earlier unavailable 70159e53 local Android tree was not retried or fetched. No tool denial occurred this round. No files were edited and no repository builds/tests, shared posts or publication were performed.

Final facet decision: F2's publication blocker is removed; F1's explicitly bounded nonblocking residual and the inherited 九 limitation remain. No regression found from diff 25 in the fifteen-path scope.