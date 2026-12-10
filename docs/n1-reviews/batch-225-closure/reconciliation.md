# B225 review reconciliation

**Reviewed snapshot:** `d07effe977ab75dd5d2a18733eefb2a966301b79` (R3); sole public parent `e105985fc291b5b7f8740833c74b04b5185becee`. These local reviews do not establish publication.

| Kanji | Reading practised | Supporting word |
|---|---|---|
| 笙 | ショウ | 笙の笛 (しょうのふえ), the shō mouth organ |
| 紗 | サ, シャ | 薄紗 (はくさ), delicate gauze; 寒冷紗 (かんれいしゃ), open-weave cloth |
| 紘 | コウ | 八紘 (はっこう), the far reaches of the land |
| 紬 | つむぎ | 紬 (つむぎ), traditional textured silk fabric |
| 絃 | ゲン | 絃楽, an alternate spelling covered by the existing 弦楽 (げんがく), string music |

## What changed after review

R2 (`7dbdbcc4e1866039f723198e2ab0ee53ef93707a`) corrected the written-answer cue for 笙の笛 and revised passages on 笙, 薄紗, 八紘 and 紬. On R2 the comprehensibility reviewer found that the retained 笛 card linked two words but still described a single linked word with no other kanji. R3 distinguishes the standalone 笛 (ふえ) from 笙の笛 (しょうのふえ): 笙 supplies しょう, の connects the two, and 笛 supplies ふえ. The alternate pronunciation そうのふえ remains documented on the word card. Neither grading nor quiz declarations changed on R3.

| Assigned facet | Actual model | R2 verdicts (facet and coverage) | R3 confirmation (facet and coverage) |
|---|---|---|---|
| Correctness | `claude-opus-5.5` | 16 CLEAN | 笛 CLEAN |
| Consistency | `gpt-6.1-sol` | 16 CLEAN | 笛 CLEAN |
| Comprehensibility | `gemini-4-neon` | 15 CLEAN; 笛 NEEDS FIX | 笛 CLEAN |

The initial qualifying reviews covered ten new articles in full and the changed passages and direct interactions of six retained articles. The same three reviewers then confirmed the revised 笛 card separately. The other fifteen article blobs are byte-identical to their R2 versions: their verdicts come from R2, not a purported new read. See `acceptance.json` for the individual sources. The original R2 finding and the two nonqualifying R1 reports are preserved. Distinct facet assignments are not a model benchmark.

## Decisions

**sho-written-cue — resolved.** Two pronunciations of 笙の笛 fit the old cue asking for the longer name with の. R2 asks for two kanji joined by の and explicitly distinguishes the two pronunciations from what the exercise recognizes. Exact spelling, the primary kana and the alternative kana grade Exact, KanaOnly and Wrong respectively. All 59 R1-to-R2 grades were unchanged, and the cue changed on the eight sampled 笙の笛 inputs. The reviewer found the sentence accurate and optionally suggested naming the Wrong result literally; the existing wording distinguishes exercise feedback from correct Japanese without needing an app-specific verdict label. No alias, pronunciation or grading change. (Writer's installed R1 Type trials; R2 correctness N1 (optional wording))

**rei-ordinary-example — optional.** Another familiar レイ example such as 冷蔵庫 is possible. The new row correctly allocates レイ in the support word 寒冷紗; a broader expansion of the retained N3 lesson is unnecessary for this batch. (Correctness R1 O1 and R2 O1; kanji/冷.md, レイ row)

**sho-component — resolved.** R2 removed the categorical statement about what 生 does not mean and kept the specifically attributed Shin Jigen sound analysis. It does not assert an alternative historical etymology. The reviewer did not independently fetch Shuowen; that suggestion is not evidence for a new origin claim. (Correctness R1 O2; kanji/笙.md, Meaning and origin)

**tsumugi-search-only — withdrawn.** The candidate already confined the advice to the cloth taught here and labelled 紡ぎ search-only in JMdict 1956710. The dictionary line and this spelling advice are byte-identical in R1 and R2, not new fixes. The R2 reviewer accepted the distinction. A search-only flag is not an attested second teaching spelling. (Correctness R1 O3 and R2 disposition; words/紬.md)

**hakusa-material-example — resolved.** An exhibit label mentioning the word was replaced by the actual gauze spread on a display stand. The R2 reviewer confirmed the deliberate-result construction 広げてあった and the translation. There are still two original examples. (Correctness R1 O4; words/薄紗.md, second Meaning example)

**tsumugi-definition — resolved.** The revised definition describes a traditional silk fabric with a textured surface rather than using Japanese as a geographic qualifier. JMdict 1956710 supports the tradition and texture. The qualifying tags belong to this particular spelling and reading, not to an independent frequency measurement. (Correctness R1 O5; words/紬.md, first Meaning sentence)

**hakko-historical-context — resolved.** The Seisenban entry quotes an 830 preface and the 1941 military text 戦陣訓 under the two-character word. The preface excerpt supports the first example's paraphrase of peace throughout the land. That example and its paraphrase attribution already appeared in R1. R2 adds the 1941 context without equating 八紘 with 八紘一宇. Both dates and works match the headed source; the full primary works were not independently read. (Correctness R1 and addendum, O6; words/八紘.md, Meaning and Distinctive meaning)

**kana-only-feedback-wording — optional.** The written answer is requested explicitly, and both readings are recognized as Japanese. In the installed Type trials, the written 笙の笛 earns Exact, its primary kana しょうのふえ earns KanaOnly, and the valid alternate reading そうのふえ earns Wrong. Correctness suggested naming Wrong; consistency suggested distinguishing KanaOnly from Exact more explicitly. Both are refinements to the same sentence, not two grading defects. It is accurate as written and already directs learners to enter 笙の笛. No additional wording or grading change. The trials establish the grade, not points, scheduling or the device's displayed feedback. (Correctness R2 N1 and consistency R2 INFO, words/笙の笛.md:31)

**fue-linked-word-scope — resolved.** Adding the second linked word 笙の笛 left two passages implying only the single-kanji word 笛 was linked. R3 names ふえ as the reading of the character in both words, and assigns しょう to 笙 and ふえ to 笛 in the primary しょうのふえ. All three original reviewers confirmed the two corrected passages and direct interactions, including the reviewer who found the contradiction. The correctness reviewer explicitly acknowledged missing it in R2. The table, quiz front matter and word card are unchanged; そうのふえ remains documented. (Comprehensibility R2 finding 1, kanji/笛.md:34,38,43,47; original reviewer's R3 confirmation and the two other independent facet confirmations)

**source-only-table-legend — optional.** Both cards already distinguish the single recognition-only reading from their selected readings in the relevant row. A repeated introductory legend would standardize formatting but does not repair a demonstrated learning defect. No change. (Comprehensibility R2 optional note on kanji/紗.md and kanji/絃.md)

## Limits

Ten new articles were reviewed in full; the other six scopes are the changed passages and their direct interactions on 八, 冷, 寒, 笛, 薄 and the word 弦楽. CLEAN means no actionable defect in the stated facet and scope, not exhaustive linguistic or native-speaker certification.

The initial R1 correctness report omitted the nine-line citation declaration. An addendum supplied the missing read and checked a historical source but overlapped two tool calls. Both original reports and the execution discrepancy are preserved. Neither report supplies a qualifying review stage or a final article verdict.

A full reread on R2 by the original correctness reviewer is distinct from its uncounted R1 attempt. Each qualifying review is bound to the signed revision and the lines actually returned by direct views. A screenshot request or file hash does not independently establish pixel exposure.

The canonical validator found zero errors, and all 528 tests passed. The older linter reported 18 errors (ten phonetic-field/tag assumptions; eight inherited nonliteral reading rows on 八 and 冷) and 19 warnings (four retained non-N1 cards, six unchanged word citations and the 絃楽 mapping to 弦楽). The historical quiz check returned zero errors and 40 warnings. All 20 whole-run metadata leads also occurred on the parent. The historical lint did not pass.

The installed Android-core selector and Type trials use revision fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. They checked 41 kanji and 21 word meaning guards, six selected kanji readings and five new word readings. Finite tests are not a guarantee about all custom decks, alternative answers, scheduling, UI feedback, native import, fonts or handsets.

The preliminary donor model initially capped normalized readings at three; additional trials covered the fourth-listed ショウ of 登 and both reading kinds on the five new characters and 登. Synthetic preselection N1 is N1-only plus target, unlike the installed N1-and-easier stack. The exact two-card 登/笙 prompt was unavailable; it was not answered correctly 128 times. The 18 reverse kanji reading cases concern attested-but-unlisted readings, not all raw readings.

The four observed two-card word collisions also occur on the parent: 句 donates く to 九 and 芯 donates しん to 心, 神 and 親, each in 128/128 trials on each version. They are inherited custom-pool observations, not B225 regressions or stock-deck results.

All 59 sampled installed Type grades were identical on R1 and R2; eight sampled 笙の笛 inputs received the revised cue. Separately, within each revision the declaration-removal control changed 20 hints but no grades. Recognized primary kana (KanaOnly) differs from an exact written answer. An attested spelling or reading is not automatically an accepted grading alias.

The six support mappings cover 13 direct kanji–word pairs. The cumulative check found both directions for all 2,344 required pairs, including all 810 activated frozen pairs. Pinned dictionary families, individual publisher headings and examples support the stated lexical uses, not corpus frequency.

No new article introduces a rare-range character. The retained 笛 card already had U+2EAE on its mnemonic line. The 32 local desktop/mobile page captures and ten mobile table far-edge captures concern browser layout, not Android device or glyph coverage.

The local archive matches 11,575 runtime hashes and has no legacy budget warnings. The local four-package set holds 11,576 files including the manifest and 39,428,814 compressed bytes. Public signatures, exact-SHA CI, served ZIP and unauthenticated package downloads require separate publication receipts.

Until publication the project count remains 1,139 of 1,228 frozen additions. If all five are delivered without a separate membership change, it becomes 1,144 (1,138 N1 and six preserved N2), leaving 84 name-use rows. The four pre-existing source members and 妖 exception remain separate. This batch does not complete issue 60.

The R2 reviewer directly read the entire common packet but did not inspect the comparison-family packets, stroke file, screenshots or primary historical works. Its eight-direction historical source check was carried from its R1 addendum.

For the two comparison families the reviewer explicitly did not check, the writer checked full pinned entries and the spelling/reading/sense restrictions: 1525730 permits 絹紬 and 繭紬 with けんちゅう in sense 1; 1578400 permits both 弦 and 絃 with つる in senses 1 and 2. 絃 げん is separately headed in 2014300. This is writer verification, not a fresh reviewer read.

The consistency review covered all 16 assigned article scopes and their separate coverage cells. Its receipt verifies complete direct reads of the 11 common files, the shared-read list, the 67-family lookup and all three family-text files. It also read selected quiz rows and diagnostic records, not all rows in all combinations. It reported two mobile images; the receipt confirms two requests and their hashes, not pixel exposure.

The consistency reviewer inspected recorded tests, link reciprocity and package results; it did not rerun them. Its review was not an Android handset/import, font, scheduling or exhaustive custom-deck test.

The R2 comprehension review reported inspecting twelve selected local screenshots and accepted external publisher evidence as recorded. It identified a real contradiction despite CLEAN R2 judgments from the other two facets. The R3 comprehension reviewer inspected the 笛 desktop/mobile captures and mobile table far edge; the other two R3 confirmations made no fresh visual or publisher-page claims.

Only 笛 was reassessed at R3, using both revised passages, the complete card, the neighboring word and the actual R2-to-R3 diff. For the other fifteen article scopes all three sets of verdicts derive from R2 after Git blob and manifest hash comparison.

R3's tested Type outputs (59 trials plus summary in each of two conditions) and its four native reading/meaning output files were byte-identical to their R2 counterparts. The additional 笙 link brought the local reference count to 135; all 22 distinct external references resolved. These are writer checks, not fresh experiments by the R3 reviewers.
