Snapshot: cba1db225e096303244e221f6410727a71c06159
Model: GPT-6.1 Sol (gpt-6.1-sol).

Read-only consistency/quiz-safety and scoped-coverage recheck against reviewed R7 fb4a1be83919c3fa3c5e67fbea9638f9bbcc5a44, base 552bab5ec40907b5f043731c5e25b06347e92c80. **Overall: NEEDS FIX for words/栄耀.md only.** Withdrawal resolves R7 N1, but the restored cue reopens D1 for 栄耀. Recording `compliant: false` is candid and useful; it does not itself authorize an exception to the published authoring rule. I would keep 栄耀 NEEDS FIX until the owner decides or a compliant remedy is implemented. No additional independent actionable defect was found in the inspected delta.

## Reconciliation

- **N1 — RESOLVED by withdrawal, not by fixing ReadingOptions.** 栄華 has no runtime article/target in R8. Its links and reciprocal alternative references are removed; 華 returns to base and 栄 to its R5 text. 栄華 remains recognition prose. The supplied native-source excerpt independently supports the mechanism: for `えいが`, the only mutation is `えいか`; build inserts up to two generated mutations before peer readings, so the default four-choice question necessarily includes that mutation. The R7 raw witness includes it in all four arms, including the two-choice undersized arm. R8 has no 栄華 target. This is a supported avoidance remedy, consistent with the quoted B188 disposition and the pinned 細胞 alternate reading. I read the quoted B188 clause, not the complete historical B188 ledger.
- **D1, 錯綜/錯雑 — RESOLVED, carried forward.** Both articles and reciprocal alternatives are unchanged. Both Type cross-answers remain Alternative; removing target declarations changes them to Wrong. Symmetric multiple-choice exclusion remains declared on 錯雑. Source-supported clue overlap is not being presented as unrestricted interchangeability.
- **D1, 栄耀 — UNRESOLVED/reopened.** The R7 compliant repair no longer exists. R8 returns to the R5 cue pattern expressly barred by content-format.md:235–238. The new article explanation accurately describes runtime behavior and acknowledges legitimate semantic overlap, but is disclosure, not a policy repair or an owner-approved exception. See finding D1-R8 below.
- **栄華 hint and optional canonical-spelling clarification — WITHDRAWN/moot** with that card. No remaining promise that 栄華 is accepted as an alternative was found in the scoped articles.
- **B227 deferral — OPTIONAL for those unchanged cards; not sufficient to defer B239's own D1.** A combined owner follow-up is sensible, but the historical B227 pattern cannot authorize this new batch's exception. Resolution/approval for 栄耀 is a current publication decision, not merely post-publication cleanup.
- Prior 聡明/聰明 spelling finding remains resolved; 賢明 remains withdrawn. The unchanged hint and “wise and quick to understand” distinction still support those R5 dispositions. Prior optional 綸子 qualification remains resolved.

## Actionable finding carried/reopened

**D1-R8 — Medium/P2; words/栄耀.md:8,30–32; docs/n1-sources/batch-239-progress.json:384–405 (`typingRuleExceptions`), against base docs/content-format.md:235–238.**

**Claim and impact:** R8 removes `typing_alternatives: [栄華]`, restores `typing_hint: Second kanji has 光 on the left.`, and again grades 栄華 Wrong for a clue the article explicitly says fits it. The cue does give the learner a spelling discriminator before answering, so this is not an undisclosed ambiguous prompt identical to R4. Nevertheless, the written rule explicitly distinguishes this near-synonym situation from a same-word spelling problem and disallows resolving it with a cue. The ledger accurately records noncompliance but supplies only a future owner decision, not an approved policy exception. Publishing this as CLEAN would silently substitute reviewer discretion for that decision. Reintroduced relative to R7; the limitation is known from R5, not a newly discovered dictionary ambiguity.

**Evidence:** Full current 栄耀 article and R7→R8/R5→R8 diffs; full base typing contract; captured Digital Daijisen clauses for both senses and 字通's cross-gloss; installed Type TSV line 32 is Wrong for 栄華 with the hint present, and undeclared line 32 remains Wrong without it. The removed R7 card and alternative declarations are shown explicitly in the full diff. I observed supplied output, not a newly executed/native-screen grade.

**Remedy:** Keep this scoped verdict NEEDS FIX pending either (a) an explicit owner-approved, documented exception/change to the contract that actually permits this case, or (b) a compliant mechanism preserving reading safety while allowing the supported alternative. A future app mechanism could make 栄華 safe to card and then restore the reciprocal declarations; it is not implemented here. If neither route is approved for this delivery, defer affected runtime content rather than treat the ledger's admission as approval. Do not invent a current word field, add an uncarded ID, put a reading in typing_alternatives, restore the unsafe 栄華 question, or manufacture a semantic title distinction unsupported by the sources. I am not requiring an app change as the only possible owner decision. **Confidence: high** in the contract conflict and observed behavior; publication exception authority remains with the owner.

## Per-path verdicts

CLEAN is bounded to this review's scope, not full product/device acceptance. All fourteen articles were reread fully; retained-card conclusions concern changed passages and direct interactions only.

| Path | Consistency/quiz safety | Scoped coverage | Basis |
|---|---|---|---|
| kanji/綜.md | CLEAN | CLEAN | Byte-identical R7; carry forward recognition-only allocation and source qualifications. |
| kanji/綸.md | CLEAN | CLEAN | Byte-identical R7; carry forward allocation and qualified 綸子 account. |
| kanji/耀.md | CLEAN | CLEAN | Byte-identical R7; 栄耀 support and recognition-only allocation retained. |
| kanji/聡.md | CLEAN | CLEAN | Byte-identical R7; recognition-only allocation retained. |
| words/錯綜.md | CLEAN | CLEAN | Byte-identical R7; compliant reciprocal 錯雑 repair retained. |
| words/聡明.md | CLEAN | CLEAN | Byte-identical R7; modern-spelling cue and distinction retained. |
| words/経綸.md | CLEAN | CLEAN | Byte-identical R7; statecraft distinction and 競輪 explanation retained. |
| words/栄耀.md | NEEDS FIX | CLEAN | Reopened D1-R8; transparent prose does not resolve contract exception. Coverage otherwise sufficient. |
| words/錯雑.md | CLEAN | CLEAN | Byte-identical R7; supported repair article, alternatives and exclusions retained. |
| kanji/明.md | CLEAN | CLEAN | Byte-identical R7; carry forward scoped verdict. |
| kanji/栄.md | CLEAN | CLEAN | Returns to R5; removes withdrawn-word links/ID while preserving 栄耀 and よう→耀 qualification. |
| kanji/経.md | CLEAN | CLEAN | Byte-identical R7; carry forward scoped verdict. |
| kanji/錯.md | CLEAN | CLEAN | Byte-identical R7; 錯綜/錯雑 links and IDs retained. |
| kanji/雑.md | CLEAN | CLEAN | Byte-identical R7; 錯雑 link/ID retained; selective-table gaps inherited. |

栄華 and 華 are no longer among the fourteen scopes. I inspected the deletion/revert hunks and supplied identity evidence for their removal, without extending this review to all historical 華 content.

## Changed passages and interactions

栄耀's new paragraph is factually consistent with the supplied dictionary clauses and Type behavior: both senses overlap, 栄華 is uncarded, and the hint asks for 栄耀. It does not claim that 栄華 is linguistically wrong. Its canonical 栄耀 label/reading/title, homophone 栄養 distinction and outdated えよう qualification are unchanged. The hint is syntactically valid: one top-level plain unquoted single-line declaration, 31 Unicode code points including the final period, no forbidden character. Semantic authorization, not hint parsing, is the blocker. 聡明's unchanged 27-code-point hint remains a genuine same-word form distinction. The earlier R7 report's description of this hint as 27 code points was correct.

All inspected scoped article links to words/栄華.md are removed. 栄耀's dictionary URL for 栄華 remains an intentional external citation, not a dangling local article link. 栄 and the reverted 華 no longer list entry 1173880 as their newly added word pair; 栄耀 still legitimately cites that entry for comparison. No lingering typing_alternatives/exclusion ID names the deleted article. All changed labels, constituent links, entry IDs and source attributions agree with the retained text and supplied bindings. The link receipt reports 190 local resolutions and 63 distinct external URLs with status 200; it gives an aggregate local count rather than every resolved target. My own article/diff reading found no remaining scoped link to the deleted article; I did not perform a whole-tree search.

The ten B239 reciprocal pairs are supported in the full article/declaration material: 錯–錯綜, 綜–錯綜, 聡–聡明, 明–聡明, 経–経綸, 綸–経綸, 栄–栄耀, 耀–栄耀, 錯–錯雑, 雑–錯雑. The removed 栄/華–栄華 pairs leave no claimed requirement behind. Four membership kanji, four support words, their frozen readings, and 錯雑's distinct repair role remain. The ledger changes accounting from six to five new words and six to five retained-kanji changes, and clearly marks withdrawal/noncompliance rather than declaring completion. This is proportionate scope; no new membership/support hole is introduced by withdrawing the extra repair card. Coverage CLEAN for 栄耀 does not endorse its Type policy disposition.

The native-source excerpt corroborates `mutations("えいが") = ["えいか"]` by direct reasoning; no exclusion/alternative metadata is read by this build function. The five retained words' listed generated mutations also agree with the inspected algorithm. The R8 reading witness's twenty arms contain none of their other attested readings from the pinned families/captured headings; specifically 栄耀's えよう is absent. This is bounded evidence, not proof against every dictionary, every future peer population or unobserved draw. It is no longer appropriate to rely on majority-source omission to dismiss えいか, and R8 does not do so.

## Comparison and integration evidence

The supplied comparison and allowed records consistently explain the withdrawal and its dependent repairs:

- Type: 71→61 cases, all ten 栄華-target cases removed, no added cases; parsed words 5955→5954. Eleven shared cases change: nine 栄耀 rows gain its hint; one of those changes 栄華 Alternative→Wrong and loses identity/availability; the 贅沢/栄華 and 繁栄/栄華 probes stay Wrong but lose identity/availability. Installed versus declarations-removed R8 has exactly two changed grades (錯綜↔錯雑) and eighteen hint differences (nine 聡明 plus nine 栄耀), matching `changedResults:20`. Both full raw TSVs agree with the boundary record.
- Reading: the two full-pool 栄耀 rows lose えいが, the four 栄華 rows disappear, and the other rows are unchanged by direct comparison of the two short raw witnesses. That えいが was a different word's reading for 栄耀, not another reading of 栄耀. R7's えいか collision is absent by target removal, not a repaired generic selector.
- Kanji-reading, kanji-meaning and literal installed reading stdout hashes remain identical in the supplied comparison. Full-body kanji input hashes change plausibly because 栄 and 華 bodies revert, without changed quiz headers. I did not recompute these hashes or reread those full raw selector files.
- Word meaning: the comparison reports removal of four 栄華 full rows, thirteen partial exclusion pairs/twenty-six rows and seventy-two changed full rows of eighteen remaining targets due to the smaller candidate pool. It reports 148 full rows over 37 targets, 40 exclusion pairs, no partner offered and no 栄華 option. These are supplied comparison/check claims; the large R8 raw meaning TSV was not read or sampled in this recheck. I therefore cannot independently certify each option row. The reason is consistent with the removed card and its thirteen exclusions, but calling those explained effects safe does not resolve D1.
- Pair receipt: 2455→2453 required/active union, all 810 frozen pairs active, no absent pair or failed direction; 3260→3259 article blobs, 2452→2450 literal-adjacent pairs. I checked the ten scoped pairs, not all 2453 repository pairs.
- Metadata and source witness changes correctly remove 華's inherited scanner lead and 栄華's examples/citations from current scope. Historical source captures remain labelled r6/r7 and describe historical cards; they are not current-card acceptance promises. Duplicate heading/hash matches are not independent corroboration.

Thus every enumerated difference has an explained withdrawal/revert/hint effect in the supplied records. This is not a claim that I independently recomputed an exhaustive diff, verified signatures, or proved all changed runtime outcomes acceptable. The restored hint is a deliberate dependent policy change, not a byte-only consequence of deletion.

Snapshot/tree/version bindings agree across inspected records: tree dc5d283e28997e042bacb8e625a893d274084b46; manifest SHA-256 728c79d923f9f46717661c1874d9aec637320fae6665526573f3920ffc85dace; contentVersion 3cc2226ea8e72707. Manifest contents and all whole-tree blobs were not directly read. The future public-main integration is excluded.

## Diagnostics, optional suggestions and limits

No additional optional content rewrite is needed to disguise D1. The owner follow-up should explicitly distinguish approving a narrow policy exception from implementing the app-level reading protection; neither is already accomplished. Leave the candid `compliant: false` status until that decision exists.

The supplied gates remain **failed**, not universally green: lint exit 1, 26 errors/18 warnings. The actual diagnostic lines match the stated R7 classes: allowed phonetic fields/structure tags rejected by the old checker, inherited selective-row gaps, and inherited retained headers/citations. The control disposition's 36 errors/15 warnings is a different control-inclusive invocation, not the primary gate result. Its quoted canonical schema supports the stale-checker explanation; the current validator's zero errors is a supplied receipt, not my execution.

meta_scan exit 0 does not mean no findings: raw output has 28 whole-run and 20 part-of-run gaps, and the strict assertion remains exit 1. Its five B239 leads are the four dictionary-name 字通 occurrences and 経綸's already present Word evidence citation; twenty-three other whole-run leads are inherited in current scope. 華 leaving scope explains 29→28, not a repaired inherited citation. No diagnostic was silently recast as a pass.

The supplied log reports 546 tests OK, 14 renders/28 captures with no reported layout failures, and version-bound packages. None was run or visually inspected by me. No native screen, IME, handwriting, scheduler, font or handset acceptance. All four new kanji still have no reading prompts and do not donate reading keys. Carry-forward inherited 竜 7/128 in both N1 arms and eight two-card リン pairs are not fixed; 陶's earlier 13/128 was not replayed by final installed reading. The 12544 unavailable draws remain unavailable, not successes. Held 耶/rejected candidates remain a bounded selection rationale, not exhaustive future support or complete N1 acceptance.

## Exact reading inventory

F = <writer-files>. All listed full reads mean line 1 through EOF. Required order was followed, one direct view per call, with no batched calls or commands.

1. `F\b239-cba1db225e09-blind\shared-read-list.json`, `01-snapshot.json`, `02-articles-01.txt` through `02-articles-07.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`: all full. `06-publisher-evidence.json`: full contiguous ranges 1–400, 401–800, 801–1200, 1201–EOF. `08-article-delta.diff`, `09-revision-bindings.json`: full.
2. `F\b239-cba1db225e09-delta-evidence\revision-sources.json`, `native-reading-options.kt` (native Words.kt:219–271), `jmdict-entries.xml`, `typing-contract.md` (base content-format:229–291 and both full precedent articles): full. `r7-r8.diff`: full contiguous ranges 1–180, 181–360, 361–EOF. `r5-r8-eiyo.diff`: full.
3. `F\b239-r8-from-r7-revision-comparison.json`, `b239-r8-from-r7-revision-allowed.json`: full.
4. `F\b239-cba1db225e09-type-r8\installed-stdout.tsv`, `without-target-declarations-stdout.tsv`: full, 61 cases plus summary each. `F\b239-r8-type-boundary.json`: full.
5. `F\b239-cba1db225e09-words\reading-r8\stdout.tsv`: full, 20 arms plus summary. `F\b239-fb4a1be83919-words\reading-r7\stdout.tsv`: full, 24 arms plus summary, including 栄華 lines 21–24.
6. `F\b239-r8-checks.log`; `F\b239-cba1db225e09-gates-r8\results.json`, `lint.txt`, `meta_scan.txt`, `quiz_safety.txt`; `F\b239-r8-pairs-summary.txt`, `b239-r8-source-check.json`, `b239-r8-metadata-context.json`, `b239-r8-historical-classification.json`, `b239-l1-lint-disposition-r8.json`, `b239-cba1db225e09-links.json`: all full.

No optional raw selector output beyond the required reading witnesses was sampled. No live pages or images were read. Full original Android screen source was not reread; its previously reviewed pre-answer boundary is carried forward, and the R8 Type-boundary record agrees that reading is not shown. Full manifest/membership/selection/ledger bodies, stroke arrays, research capture HTML and hashing/compilation harness implementations were not directly inspected here. Supplied output/capture claims have been distinguished from my textual inspection and direct reasoning throughout.

Stop point: this single original report. No files or external state were changed.