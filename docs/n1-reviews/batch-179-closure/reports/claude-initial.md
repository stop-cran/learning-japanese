# Review report: snapshot fcc8760acefe51cf63654b5eda239c0ae0318fdb

## Snapshot
- Snapshot id: `fcc8760acefe51cf63654b5eda239c0ae0318fdb` (base d52bf3c6…), as stated in `snapshot.txt`.
- I did not hash or compare `inventory.json` or any `manifest-*` file. Those belong to the consistency reviewer.
- Reviewer: Claude Sonnet 5.5. This is an independent blind review, read-only.

## Scope
- **Facets reviewed:** correctness (readings, allocation, restricted senses, constructions, examples, formation claims) and scoped coverage.
- **Not assigned or not reviewed:** comprehensibility, quiz and label safety, consistency, and native or device behaviour.
- **Shared sample read completely:** 10 kanji cards (涯 淑 添 渉 渓 渦 溝 滋 漂 漆) and 16 word articles (交渉 寄り添う 海溝 淑女 添える 添付 渓谷 渦 渦中 溝 滋養 漂う 漂流 漆 漆器 生涯).
- **Changed reused articles:** `changed.txt` and `reused-1/2/3.txt`. That is 14 articles: 中 交 付 器 女 寄 流 海 生 谷 養, plus 沿う, 渡る and 茂る.
- **Evidence read:**
  - JMdict: `primary-1`, `families-1..7`.
  - KANJIDIC2 and Kanjipedia tables: `sources-1`, `sources-2`.
  - Author's dictionary observations: `external-1`, `external-exception-1`.
  - `quiz-1` and `labels-1`, for the support and reading-disposition mappings only.

## Verdicts
All entries are checked against the pinned JMdict families.

| Article | Correctness | Scoped coverage |
|---|---|---|
| kanji 涯 | CLEAN | CLEAN (ガイ taught; はて source-only, matches JMdict 1192860 "rarely used") |
| kanji 淑 | CLEAN | CLEAN (シュク taught; しと.やか source-only) |
| kanji 添 | CLEAN, with Finding 1 (low) | CLEAN (テン, そ.える, そ.う all allocated) |
| kanji 渉 | CLEAN | CLEAN (わた.る source-only; the 渉る search-only note in 1444680 is accurate) |
| kanji 渓 | CLEAN | CLEAN (たに / たにがわ disclosed as source-only) |
| kanji 渦 | CLEAN | CLEAN |
| kanji 溝 | CLEAN | CLEAN (みぞ, コウ; どぶ is recognised) |
| kanji 滋 | CLEAN | CLEAN (ジ taught; シ source-only via 滋賀) |
| kanji 漂 | CLEAN | CLEAN |
| kanji 漆 | CLEAN | CLEAN (しち/なな kept out of the lacquer sense, per 七 1319210) |
| 交渉 | CLEAN | CLEAN (both JMdict senses 1272110 present; 没交渉 is separate) |
| 寄り添う | CLEAN for the JMdict content; the Daijisen-attributed emotional sense is UNVERIFIED by me | CLEAN |
| 海溝 | CLEAN | CLEAN |
| 淑女 | CLEAN, with Optional 2 | CLEAN |
| 添える | CLEAN | CLEAN |
| 添付 | CLEAN | CLEAN |
| 渓谷 | CLEAN | CLEAN |
| 渦 | CLEAN | CLEAN |
| 渦中 | CLEAN against JMdict; the "literal middle of swirling water" wording is UNVERIFIED by me (Finding 2) | CLEAN |
| 溝 | CLEAN | CLEAN (three senses match 1578720; どぶ and 溝 こう handled) |
| 滋養 | CLEAN | CLEAN |
| 漂う | CLEAN | CLEAN |
| 漂流 | CLEAN, with Optional 4 | CLEAN |
| 漆 | CLEAN | CLEAN |
| 漆器 | CLEAN | CLEAN |
| 生涯 | CLEAN, with Optional 3 | CLEAN |
| Reused changes (14) | CLEAN | CLEAN |

On the reused changes:
- The changes are link and metadata additions.
- The 茂る note on 滋る, narrowed from "obsolete" to "rarely used", is correct against family 1533740.
- The 渡る, 谷 and 生 edits agree with their JMdict entries.

## Findings
No demonstrated defect. Two low-severity items are worth fixing; neither blocks.

1. **Low, correctness (wording, partly inherited).**
   - **Where:** `kanji-添.md`, Notes, third bullet: "添う (そう) also has following, accompanying and expectation-related senses." The 沿う and 添える changes repeat a similar "following" phrasing, which I recall but did not re-quote.
   - **Claim and impact:** JMdict 添う 1440810 glosses no "following" sense.
     - Its senses are: s1 meet expectations; s2 accompany / go with / stay by one's side; s3 associate with; s4 marry; s5 be added.
     - 沿う 1176700 s3 is "also written 添う" for plan or expectations.
     - A learner could read "following" as physical route-following, which is the 沿う territory the bullet warns against.
   - **Remedy:** reword to "accompanying, staying beside, and meeting-expectation senses".
   - **Confidence:** medium. A Daijisen sense like つき従う may justify it, but I could not check.
2. **Low, UNVERIFIED (source attribution).**
   - **Where:** `words-渦中.md`, Meaning: "Its literal sense is the middle of swirling water."
   - **Claim and impact:** JMdict 1172350 s1 is "vortex / maelstrom / whirlpool", not "middle of". The narrower wording rests on the cited Daijisen heading. I could not fetch it. `external-1.txt` records the author's paraphrase, which supports it.
   - **Impact:** negligible. The figurative sense (JMdict s2, の-genitive) and the examples are correct.
   - **Remedy:** none required. Optionally attribute the literal phrasing to Daijisen, as 寄り添う does.
   - **Confidence:** high that the article is accurate in substance.

## Optional
1. **寄り添う:** the emotional-support sense is not in JMdict, and the article discloses that. It is supported only by `external-1.txt` and not re-fetched by me. The examples and construction are correct: 母親に寄り添って and 気持ちに寄り添いたい, godan, intransitive.
2. **淑女:** "separate sense entry" would be clearer as "separate sense (sense 2 of the same entry 1337350)". The article cites only sense 1 correctly.
3. **生涯:**
   - The JMdict gloss "career" is not taught.
   - Example 2 is a resolution rather than a promise, so "how long the promise applies" is loose wording.
   - The homophone 渉外 (しょうがい) is unmentioned.
4. **漂流:** "especially on water" is not in JMdict 1489300 ("drifting; being adrift") and has no dictionary attribution. It is plausible. The homophone 漂泊 is unmentioned.
5. **Unmentioned readings and forms:**
   - Kanjipedia readings not in cards: 涯 みぎわ, 淑 よ.い, 渉 かか.わる, 滋 しげ.る/ま.す.
   - Rarely used or search-only forms: 添附 for 添付, 副える for 添える, and 滋味 (じみ) near 滋養.

## Limits
- **Web access:** my one web fetch (Weblio Daijisen, 寄り添う) was denied by the permission layer. I did no independent web verification. Every Daijisen and Kanjipedia point rests on the packet's `external-1`, `external-exception-1` and `sources-1/2` paraphrases.
- **Line numbers:** the file view returned unnumbered text, so I cite sections and exact quoted passages, not line numbers.
- **Not read:** `comparison-*`, `labels-2/3`, `quiz-2`, `local-proofs.json`, `inventory.json`, `manifest-*`, the gate and port files, and the native builders.
  - I read `quiz-1` and `labels-1` only for the support and reading mappings. Quiz safety, answer labels, excluded pairs and fallback choices were not assessed.
  - Each of these is outside my assigned facet.
- **No native or device verification, and no model ranking.**
