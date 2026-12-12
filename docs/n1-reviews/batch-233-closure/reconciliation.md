# B233 review and reconciliation: 袈・裟・詢・誼

Reviewed snapshot `ae359f9bc8ed6960258ee97b8a45def858122e6e`, content version `123c8d33fb6ce542`, a child of public `main` at `fa9043600f38145b32d425f23fe720a052e24d87`, which did not move while the batch was selected, drafted and reviewed. The reviewers first reviewed `1ee4cb8f02d0a81a61c4ca0b786a6d96457d45e1` (r1) and then compared `ae359f9bc8ed6960258ee97b8a45def858122e6e` (r2) with it. Review closure is not delivery; private draft ancestry is not published.

Practise 袈's ケ and 裟's サ through 袈裟 (けさ, a Buddhist monk's stole), and 誼's ギ through 友誼 (ゆうぎ, friendship). 詢 has no reading question: Kanjipedia, Digital Daijisen and 字通 give とう as a kun reading of 詢, which in kana matches the on reading トウ of other cards, so a wrong choice could be a real reading of 詢. Its ジュン is taught through the word 諮詢 (しじゅん, consultation; a formal request for an opinion). 誼's kun よしみ is usually written in kana and is recognition-only. The three support words are new, unlevelled identities, and the six word-kanji pairs, including retained 友 (友誼) and 諮 (諮詢), link in both directions.

The word 大袈裟 (おおげさ, exaggerated) was drafted and reviewed at r1, then withdrawn at r2. Its reading question shows only the spelling, and the app offered おおけさ as a wrong reading; Digital Daijisen gives おおけさ as a reading of 大袈裟 in its noun senses (a large kesa; a diagonal sword cut), so a learner could be marked wrong for a real reading. kanji/大.md is restored to the base, and 袈 and 裟 name 大袈裟 in plain text, noting that it is also written 大げさ. The withdrawal is a quiz-safety decision, not a claim that the word or its readings are wrong.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/袈.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/裟.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/詢.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/誼.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/袈裟.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/友誼.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/諮詢.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/友.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/諮.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On the revised snapshot each received its own findings, the actual diff, the withdrawal diff and the unchanged-file bindings. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r2](reports/correctness-delta-r2-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r2](reports/consistency-delta-r2-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r2](reports/comprehensibility-delta-r2-1.md).

## Procedure exceptions

**correctness delta-r2.** The writer's delta-r2 prompt to the correctness reviewer asked for one direct view per file but omitted the one-call-per-response rule. After three single reads the reviewer issued the remaining eleven reads in one response, and 10 of its 14 view calls overlapped another; it was not asked to report this and did not. The calls were issued in the order of the shared read list, followed by the three delta-evidence files, and the execution record shows every file on the shared read list was read in full before the report was sent. The recheck is accepted because the overlap affected only when files were read, not what was read; the deviation is the writer's and is recorded rather than hidden. The consistency and comprehensibility delta reviewers each made one call per response.


## Findings and decisions

**oogesa-reading-prompt — resolved.** words/大袈裟.md is withdrawn and kanji/大.md is restored to the base byte for byte. The app's word-reading prompt shows the bare spelling 大袈裟, and the r1 Words.kt trial offered おおけさ as a wrong option in all four pools, while Digital Daijisen gives おおけさ as a reading of 大袈裟 in its noun senses (a large kesa; a diagonal sword cut). No sense cue reaches the prompt, so a learner could be marked wrong for a real reading, as with the earlier withdrawals of 比叡山 (B204) and 細胞 (B188). 袈 and 裟 keep 大袈裟 as plain, unlinked text and keep ケ and サ practice through 袈裟. The withdrawn draft is kept under research/rejected with its hash, and the ledger records it as a rejected support candidate. Both reviewers accepted the withdrawal at delta-r2; it is not a claim that the word or either reading is wrong.

**oogesa-word-type — resolved.** Moot: the card that carried type: wago is withdrawn. The repository convention, which the reviewer accepted, is that a word with a mixed native-plus-on reading keeps the type of its first element and carries the mixed-reading tag (docs/content-format.md line 176; published 値段, 場所 and 手帳).

**oogesa-usual-spelling — resolved.** The 大袈裟 card is withdrawn. The bullets that remain on 袈 and 裟 now read "大袈裟 (おおげさ) — exaggerated; overblown; also written 大げさ, with げさ in kana", so a learner meets the kana spelling next to the kanji one. JMdict 1588890 tags 大げさ ichi1, news1 and nf20 and 大袈裟 spec1. The reviewer found the bullet correct and left a further "usually written" wording as optional O2, which is not applied: the bullet is a recognition note on kanji cards, not a spelling ranking.

**same-word-spelling-hints — resolved.** JMdict lists 友宜 as a spelling of 友誼 (1605650) and 咨詢 as a spelling of 諮詢 (1312680), and the Type task grades both Wrong, but neither card had a typing hint. words/友誼.md now has typing_hint: second kanji has 言 on the left, and words/諮詢.md typing_hint: both kanji have 言 on the left. Neither hint gives the whole answer. 友誼's Distinctive meaning adds that JMdict also lists 友宜, with 宜, the sound element of 誼, in its place; both cards' spelling sentences name the structural cue. The r1-to-r2 comparison shows 0 grade changes over 37 shared Type cases and exactly 16 hint changes, all on 友誼 and 諮詢. The hints' native display was not observed.

**l1-phonetic-lint — withdrawn.** The frozen 2026-11-25 hand-off linter rejects the optional phonetic field and the phonetic-compound tag on the four new cards and on retained 諮. docs/content-format.md documents both, tools/validate.py accepts phonetic, and the repository validator reports 0 errors. The lean linter gives the same errors on published controls, and the 諮 fields predate this batch. The reviewer withdrew the blocker as a content defect at delta-r2. The linter still exits 1 with 10 errors and 4 warnings, recorded as a limit, not described as a pass.

**shishun-register — withdrawn.** Not added. words/諮詢.md already says that JMdict marks 諮問 as common and not 諮詢, gives the Meiji-constitution example, and contrasts 諮問, 相談 and 諮る. The reviewer accepted the decline at delta-r2.

**jun-tou-row — withdrawn.** Not added. The readings table of 詢 mirrors the frozen KANJIDIC2 rows; とう, which KANJIDIC2 does not give, is explained in Meaning and in Notes as the reason 詢 has no reading question. The reviewer accepted the decline at delta-r2.

**kesa-jmdict-sense2 — resolved.** words/袈裟.md now adds "JMdict's second sense is also short for 袈裟懸け, but it names the way of wearing a garment like a kesa, draped over one shoulder." after Digital Daijisen's sword-cut sense, so a learner checking JMdict sees why its second sense differs. The reviewer confirmed it against JMdict 1249270.

**meaning-exclusions — resolved.** 装, "attire; outfit; pretend", joins the quiz_exclusions and Notes of 袈 and 裟 by the same garment reasoning as 衣 and 服. 仲, "relations between people", and 縁, "edge; connection; fate", join 誼's, and its Notes now say the titles overlap "friendship, closeness or ties between people", matching Digital Daijisen's よしみ sense of a tie between people. 絆 has no card, so there is nothing to exclude. The kanji-meaning check covers 25 declared pairs, including the four new ones in both directions, with 0 violations.

**entries-label — withdrawn.** Not changed. "entries <one id>" is the fixed Metadata form on 156 published lines; changing kanji/友.md alone would make it inconsistent. 友 is byte-identical to r1. The reviewers accepted the decline.

**gi-standalone — withdrawn.** Not added. ギ is taught through 友誼; the rare standalone noun ぎ (JMdict 1608940) is not needed to practise it. The reviewer accepted the decline at delta-r2.

**jitsu-ka — resolved.** No text change. 字通's 字音 field for 袈 is ケ・カ; the r1 packet had carried only its 字訓 and 古辞書の訓 fields. The ledger's 字通 reading fields now include 字音 for all four kanji (ケ・カ, サ, ジュン, ギ), and the reviewer resolved L1.

**publisher-clauses — resolved.** No text change. The delta evidence supplied short clauses from the bound captures for the four remaining claims: Digital Daijisen's 諮詢機関 entry says such a body could not make proposals itself; Kanjipedia's 諮詢 gives consulting and asking as its first sense; Kanjipedia's 誼 gives 宐 as a form equal to 宜, read ギ; and Digital Daijisen's second sense of 袈裟 is short for 袈裟懸け. The reviewer resolved them. The 大袈裟 items are moot with the card's withdrawal.

**shun-frozen-row — resolved.** The frozen source-index row for 諄 (row 1021) gives on シュン and kun ひちくど.い, くど.い, くどくど and ねんご.ろ, without ジュン; the delta evidence supplied it. 諄 stays held, as the hold record explains, and the reviewers found the hold reasonable without declaring ジュン or 諄い invalid.

**jougi-reading — resolved.** kanji/誼.md now gives 情誼 its reading in Meaning, 情誼 (じょうぎ), and adds the Common words bullet "情誼 (じょうぎ) — friendly feelings; fellowship" with JMdict 1750420 in Metadata. JMdict gives 情誼 no priority tags, and the card does not call it common.

**kesa-id-on-dai — resolved.** Moot: kanji/大.md is restored to the base, so the 大袈裟 line that mentioned 袈裟 is gone.

**daijisen-gi-words — resolved.** No text change. The reviewer could not see in the packet that Digital Daijisen lists 旧誼, 交誼, 厚誼 and 情誼. Its kanji entry for 誼, in the bound Kotobank capture (sha256 4ca8e75e…) and the Weblio capture (0b74699a…), lists 旧誼, 交誼, 厚誼, 情誼 and 友誼 as examples of its first sense, a close relationship. The card's attribution stands.

**shishun-spelling-tone — optional.** Not changed. The sentence is scoped to the exercise ("In the spelling exercise, write 諮詢, in which both kanji have 言 on the left, rather than 咨詢"), and How the kanji combine already presents 咨詢 as an alternative spelling. The reviewer called it a matter of tone only.

**gi-notes-order — optional.** Not changed. The Notes list the excluded kanji in prose order, and the front-matter list is unordered data; the reviewer called the difference cosmetic.

**whole-run-leads — resolved.** The r1 scan reported 情誼 on 誼 and 袈裟 on 大 as words named without their JMdict entries. r2 adds 1750420 to 誼, and the 大 line is withdrawn. The four remaining leads on the new cards name the cited dictionary 字通, not taught vocabulary, and eight are inherited unchanged on 友 and 諮.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r2-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 8 of 128 draws on the parent, 15 on the candidate); no B233 member supplies リン. Its 30,464 unavailable draws, including the absent reading questions for 詢, are not passes.

The [restricted pools](evidence/adjudication/r2-pool-boundary.json) and [Type comparison](evidence/adjudication/revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. The alternative spellings 友宜 (for 友誼) and 咨詢 (for 諮詢), the homophones 今朝 and 遊戯, and the related words 友情, 友好, 諮問, 相談 and 諮る grade Wrong against the requested words; hints name the requested form but do not change grading. From r1 to r2 the kanji-reading selector and the literal trial are byte-identical; the kanji-meaning and word selectors differ because of the added exclusions and the withdrawn card, and the Type output differs only by the hints on 16 cases for 友誼 and 諮詢 and the 10 removed cases involving 大袈裟. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r2-historical-classification.json) and [citation delta](evidence/adjudication/r2-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (10 errors, 4 warnings): every error rejects the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits, including two inherited on retained 諮. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,399 required reciprocal pairs constitutes overall N1 completion or public delivery.
