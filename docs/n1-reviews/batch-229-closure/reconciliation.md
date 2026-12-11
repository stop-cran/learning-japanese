# B229 review and reconciliation: 芙・芹・苑・蓉

Reviewed snapshot `89718c03a79c2083b1b569361037fc9b25427e84`, content version `fbdf851adc9bc9dc`, a child of signed public `main` at `d0578da5b22b5387a2b0cbfe1aa1b02d4adc8fe2`, at which the batch was also selected. An intermediate revision `2e3ba36b9bd5ed1b2ecd7006627ad7fcb3949bb3` was frozen and checked but never reviewed; the reviewers compared the final snapshot with the first one they reviewed. Review closure is not delivery; private draft ancestry is not published.

Practice 芹's kun reading せり through the word 芹 (せり, Japanese water dropwort) and 苑's エン through 外苑 (がいえん, the outer grounds of a shrine or palace). 芙 and 蓉 have no reading question: Kanjipedia also gives フ for 舗 and ヨウ for 陶, readings those cards do not list, so a correct answer could appear as a wrong choice. Both stay in the meaning quiz, and their readings remain visible through 芙蓉 (ふよう, cotton rose; lotus blossom). The three support words are new, unlevelled identities, each linked in both directions to its constituents.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/芙.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/芹.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/苑.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/蓉.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/外苑.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/芙蓉.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/芹.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/外.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On revised snapshots they received their own findings, the actual diff and unchanged-file bindings. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r3](reports/correctness-delta-r3-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r3](reports/consistency-delta-r3-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r3](reports/comprehensibility-delta-r3-1.md).

## Procedure exceptions

**correctness delta-r3.** The writer's delta-r3 prompt to the correctness reviewer omitted the one-read-per-response rule that the r1 prompt stated. The reviewer issued up to 5 calls in one response, and 13 of its 20 calls overlapped another (10 views and 3 web fetches); it was not asked to report this and did not. The same prompt asked for the shared list in order but also to "pay particular attention to" 08-article-delta.diff and 09-revision-bindings.json; the reviewer read those two first and then the rest of the list in order. The execution record shows that every file on the shared read list was read in full before the report was sent. The recheck is accepted because the overlap and order affected only when files were read, not what was read; the deviation is the writer's and is recorded rather than hidden.

[Report 2](reports/correctness-delta-r3-2.md), task-completion summary: A shorter restatement of report 1, sent through the reviewer's task-completion tool. It adds no finding or verdict; verdicts are bound to report 1.


## Findings and decisions

**lotus-ren-overlap — withdrawn.** The reviewer could not see whether a 蓮 card, or a 荷 card glossed "lotus", would make "lotus" a wrong option against 芙 and 蓉. No kanji/蓮.md or words/蓮.md exists at the base, and 荷's title is "load; baggage; burden", so no current option overlaps. The reviewer accepted this without change and described the item as resolved for B229. The obligation moves to the future 蓮 card, which must exclude 芙 and 蓉 from its meaning options.

**collision-provenance — resolved.** The r2 progress ledger records collisionReadingProvenance for 舗 フ and 陶 ヨウ: both are reading-safety additions published in the B188 and B199 ledgers from their Kanjipedia entries, and the published 舗 and 陶 cards already mention them. At delta-r3 the reviewer checked the live Kanjipedia pages for 舗 (ホ, and フ outside the table) and 陶 (トウ, and ヨウ outside the table) and confirmed the cards' reason for having no reading question.

**kinsai-loan-note — resolved.** 芹's キン row now says that 芹菜 キンサイ is a loanword from Chinese (qíncài), which is why JMdict writes its reading in katakana, following JMdict 2854372's lsource. 献芹 remains the Sino-Japanese example. All three delta-r3 rechecks confirmed the wording.

**fuyou-kanji-examples — optional.** Kept. The examples write 芙蓉 in kanji on a kanji-teaching card, and the card already states JMdict's "usually kana" note for the shrub sense; the reviewer agreed at delta-r3.

**gaien-common-words — optional.** Kept. 外苑 sits in 外's Common words because the required reciprocal pair needs a visible link from 外; the reviewer agreed at delta-r3.

**fuyoohai — optional.** Not applied. 芙蓉蟹 フーヨーハイ is a reading trap the card does not need; the reviewer accepted this at delta-r3.

**gai-metadata-wording — optional.** Not changed. 外's line "Additional word pair: JMdict, continuation snapshot 2026-12-01, entry 1613950" follows the wording that 42 retained kanji cards at the base already use for an added word pair; the new cards' own Metadata lines use the shorter new-card form.

**rokuonji-example — optional.** Not applied. 鹿苑寺 would be a familiar hook for ろくおん, but the row already gives a sourced example and gloss, and the reviewer did not consider it necessary.

**f1-phonetic-lint — withdrawn.** The frozen hand-off linter rejects the optional phonetic field and the phonetic-compound tag on the four new cards. The repository's content format documents both, the repository validator accepts them and reports 0 errors, and published cards at the base already use them (see the lint disposition and schema evidence). The reviewer withdrew F1 as a content defect at delta-r3. The linter still exits 1 with the same 11 errors, three of them inherited 外 reading rows outside the changed passages; this is recorded as a limit, not described as a pass.

**mirrored-exclusion — optional.** Kept. The mirrored 芙⇄蓉 exclusion is harmless and keeps each card's declaration self-contained; the reviewer kept it optional at delta-r3.

**shared-exclusion-note — optional.** Not applied in this batch. A shared explanation of broad meaning exclusions would be an editorial change across many cards, outside B229's scope; the reviewer kept it optional.

**source-only-intro — resolved.** The "Rows marked source-only" sentence was removed from 芙, 芹 and 蓉, which have no source-only row, and kept on 苑 for its う.つ row. The reviewers confirmed this at delta-r3.

**rokuon-gloss — resolved.** 苑's オン row glosses 鹿苑 ろくおん as another name for 鹿野苑 (ろくやおん), the Deer Park at present-day Sarnath near Varanasi where the Buddha first preached, following Digital Daijisen. The r2 gloss introduced 鹿野苑 without a citation, which the metadata scan reported; r3 added the Daijisen 鹿苑 and 鹿野苑 links and JMdict entry 1917050 to 苑's Metadata line. All three reviewers checked the gloss and citation at delta-r3.

**youjou-reading — withdrawn.** No reading for 蓉城 was found in a Kotobank search or the pinned JMdict, so the card does not give an unsourced one. The reviewer withdrew the suggestion at delta-r3.

**teien-reading — resolved.** 外苑's Distinctive meaning section now gives 庭園 (ていえん), following JMdict 1436140.

**fuyou-katakana-probe — resolved.** The Type harness now also submits katakana フヨウ for 芙蓉; it grades KanaOnly, like ふよう. The other 41 cases are unchanged in grade and hint.

**gai-metadata-line — resolved.** 外 gained a Metadata line for its new 外苑 pair (JMdict 1613950), clearing the linter's missing-Metadata warning on 外 (warnings 8 to 7). The other inherited 外 citations are unchanged and outside B229's scope.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r3-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 10 of 128 draws on the parent, 9 on the candidate); no B229 member supplies リン. Its 12,928 unavailable draws are not passes, and the null draws for 芙 and 蓉 are the intended absence of a reading question.

The [restricted pools](evidence/adjudication/r3-pool-boundary.json) and [Type comparison](evidence/adjudication/revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. The homophones 外延, 外縁, 不要, 扶養 and 競り grade Wrong against the requested words; their hints name the distinction but do not change grading. These are JVM results, not native UI, font, scheduler, or handset acceptance.

The [historical classification](evidence/adjudication/r3-historical-classification.json) and [citation delta](evidence/adjudication/r3-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (11 errors, 7 warnings): eight errors reject the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits, and three are inherited 外 reading rows outside the changed passages. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local 532-test result nor the 2,367 required reciprocal pairs constitutes overall N1 completion or public delivery.
