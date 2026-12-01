**Snapshot:** `fcc8760acefe51cf63654b5eda239c0ae0318fdb`, committed files only, against `d52bf3c6b3e154a42822a9138f15842417747f10`. **Two word-meaning quizzes need fixes, and one kanji card needs a source citation.** No new reading collision was established in the modeled pools.

**Scope:** Independent, blind, read-only review by GPT-6.2 Sol (`gpt-6.2-sol`). Read all 26 new articles and the actual changes to 14 reused articles. Reviewed consistency, meaning and reading quiz safety, and scoped coverage. Correctness and comprehensibility were not assigned or reviewed.

**Verdicts**

| Articles | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| New kanji: 添 | **NEEDS FIX** — source citation | **CLEAN** |
| New kanji: 涯、淑、渉、渓、渦、溝、滋、漂、漆 | **CLEAN** | **CLEAN** |
| New words: 生涯、交渉 | **NEEDS FIX** — meaning fallback | **CLEAN** |
| New words: 寄り添う、海溝、淑女、添える、添付、渓谷、渦、渦中、溝、滋養、漂う、漂流、漆、漆器 | **CLEAN** | **CLEAN** |
| Reused kanji, changed passages only: 中、交、付、器、女、寄、流、海、生、谷、養 | **CLEAN** | **CLEAN** |
| Reused words, changed passages only: 沿う、渡る、茂る | **CLEAN** | **CLEAN** |

The 27 reciprocal support pairs agree with the articles’ spellings and links. The 22 frozen reading rows reconcile to 16 selected and six source-only; the two selected 添 kun rows share the written stem `そ`, yielding 15 offered stems. All 16 principal support spellings have qualifying JMdict priority; none of the new word cards assigns a JLPT level. The reused changes do not alter quiz metadata; `words/茂る.md` now correctly attributes the “rarely used kanji form” label for 滋る to JMdict `1533740`, sense 1 and its spelling annotation.

The source records tie the cards to frozen KANJIDIC2 (2026-11-02), pinned JMdict (2026-12-01), and KanjiVG `70a0b7ae0c18ceb5cb358274b029cce0234a43bc`. `manifest-1.txt` and `manifest-delta-1.txt` bind the exact archive to version `c5248064099bed5a`, up from `0600801c4b17d039`: 10,465 runtime hashes, none missing or mismatched; 36 additions (26 articles and ten stroke files), 14 modifications, no removals. The delivered count remains **808/1,228** (802 N1 and six N2); the 420 undelivered include these ten local drafts.

**Findings**

1. **Moderate · Meaning quiz · `words/生涯.md`, `title` and `quiz_exclusions` · High confidence.** The answer is “life; lifetime,” but 人命 “human life” is unexcluded and ties at the score-7 cutoff (`gate-word_quiz-1.txt`). The reverse inventory also lists 生涯 for 人命 (`gate-word_quiz-9.txt`). JMdict `1378840`, sense 1, licenses “life,” while the article’s **Meaning** correctly specifies a person’s *whole span*. A bare 生涯 prompt can therefore mark a plausible English gloss wrong. Exclude 人命 and sharpen the title to “a person’s whole lifetime.” This protects the quiz without equating a lifetime with a life that can be saved or lost.

2. **Moderate · Meaning quiz · `words/交渉.md`, `quiz_exclusions` and “A separate noun sense … is relations or dealings” · High confidence for forward reachability.** The card excludes 関係 but can draw 関連 “connection; relevance” at the score-7 cutoff (`gate-word_quiz-3.txt`, `-5.txt`). “Connection” is an exact gloss in JMdict `1272110`, sense 2; `comparison-4.txt` identifies 関連 as `1216060`. The reverse cutoff inventory also lists 交渉 for 議論 “discussion; argument” (`gate-word_quiz-14.txt`), overlapping `1272110` sense 1, “discussions; talks.” Add 関連 to the exclusions and cover the 議論 reverse case in the same regression check. Keep both supported senses in the prose.

3. **Minor · Source traceability · `kanji/添.md`, Notes and `Metadata:` · High confidence.** The standalone 添う comparison cites the 沿う family (`1176700`) but omits 添う’s own entry. `families-4.txt` supplies `1440810`, senses 1–2, for meeting expectations and accompanying. Add that ID to the card’s source line. This does not change the selected reading or replace 寄り添う as the linked support word.

**Optional:** Make 添付’s quiz label “attaching a file or document.” That foregrounds the distinction already taught in **Meaning** (JMdict `1440880`, sense 1) from reachable 追加 “addition; supplement” (`gate-word_quiz-3.txt`). The present pair is related, but I did not establish a second equivalent answer.

**Limits:** I inspected the supplied Android `Words.kt` excerpts at `7b547e97af1ed611681a2ae58f92f34ddc352f8e`, not just the ports. Lines 169–206 confirm shared meaning selection, exact title deduplication, and symmetric exclusions against both the target and chosen distractors. The 43 direct pairs are blocked in both directions in the supplied checks (17,200 full-pool and 8,600 four-word draws); those checks do not certify every fallback pair. The 11 reverse kanji-meaning prompts and 22 reverse kanji-reading checks showed no newly drawable collision in their tested scope.

Lines 256–267 confirm exact-string reading deduplication independently of meaning exclusions. In the 16 full-pool word-reading inventories, neither 溝’s attested `こう`/`どぶ` (`1280050`/`2853262`, sense 1) nor 漆’s legal-numeral readings (`1319210`, sense 1) are drawable wrong answers. The older kanji audit flags 漆/`しち`, but the exact N1/All, Starter, and tested one-holder outputs show that 本・休・来 fill all three slots in the draft; the counterfactual hit is not a draft hit.

I used the pinned dictionary extracts and supplied public-entry observations; the live dictionary fetch was unavailable. Standalone 渓/`たにがわ` remains **unverified** as a modern word example, explicitly source-only and not quizzed. The archive and modeled results do not establish deployment, native or device behavior, or safety in arbitrary partial pools.
