R1 serial supplement: candidate 05b54b300b61b80bfe1e8259706261d1b288e16d, model Claude Opus 5.5 (claude-opus-5.5). This is a narrow recheck of the 15 targets in b214-r1-correctness-nonserial-targets.json. I made one tool call per response throughout, with no parallel calls or batch wrappers. I did not read the writer's tea-visibility file or any peer report, and made no edits.

## Main result: F1 is withdrawn
My finding F1 was wrong. The Digital Daijisen entry is on the cited tea page.
- **Raw HTML check:** I downloaded https://kotobank.jp/word/%E6%9D%9C%E4%BB%B2%E8%8C%B6-686935 (213,199 bytes) and parsed it directly. Its first dictionary section is an article with class "dictype cf daijisen".
- **h2:** デジタル大辞泉 「杜仲茶」の意味・読み・例文・類語 (linked to /dictionary/daijisen/3806/).
- **h3:** とちゅう‐ちゃ【×杜仲茶】.
- **Body:** a one-sentence sense — a tea made from 杜仲 leaves — followed by a cross-reference to 杜仲, credited "出典 小学館 デジタル大辞泉".
- **Page metadata:** the author meta tag lists デジタル大辞泉,食の医学館,百科事典マイペディア,飲み物がわかる辞典.
- **Why I got it wrong:** my original R1 fetch was a markdown conversion that dropped the Daijisen section.
- **Consequence:** the article's Dictionary line, "Digital Daijisen, とちゅうちゃ" pointing to 686935, is accurate and meets point 4. The remedy I proposed for F1 is void. words/杜仲茶 correctness changes from NEEDS FIX to CLEAN; coverage stays adequate.

## Other targets (all confirm R1, no change)
**Packet files**
- **07-strokes.json:** stroke counts 杜 7, 柊 9, 柾 9, 梧 11, 椰 13.
- **08-type-installed.tsv:**
  - 杜 typed for the 森 card, 正木 for 柾, 牴牾 for 抵梧, and ひらぎ for 柊 are all Wrong.
  - 食い違い typed for 抵梧 is Wrong and has no article ("absent").
  - The typing hints match what R1 reported.
- **09-reverse-word-screen.json:** potentialRetainedTargets is empty; there are 5 new words, matching R1.

**kotobank**
- **574142:** Daijisen heads only てい‐ご【×牴×牾】 and lists 食い違い among its synonyms. Nihon Kokugo Daijiten heads 【牴牾・抵梧】 with a 触れる/さからう gloss. Matches 抵梧.md line 103.
- **633988:** Daijisen has separate headings まさ【×柾】 (short for 柾目, same origin as 正) and まさ‐き【×柾／正木】 (evergreen hedge shrub). Jitsū marks 柾 as 国字 with original reading キュウ (= 柩).
- **608337:** Daijisen has ひいらぎ【×柊／×疼木】, sense 1 the Oleaceae tree with the Setsubun sardine-head custom, sense 2 a fish. A separate ひらぎ heading is a sound change of ひいらぎ. Jitsū: 形声, phonetic 冬, シュウ.
- **648204:** Daijisen や‐し【×椰子】: Arecaceae in general, usually the coconut palm, and includes date palms.
- **647460:** Daijisen kanji entry: on ヤ, kun やし. Jitsū: 形声, phonetic 耶.
- **569966:** Nihon Kokugo Daijiten heading ちんじゅ の=森［=杜］. Supports 森.md.

**Kanjipedia**
- **0005103900 (杜):** 7 strokes, radical 木. On ト・ズ; kun やまなし・ふさぐ・とじる・もり. Shrine-grove sense. Shin Jigen origin: 形声, phonetic 土.
- **0006548500 (柾):** 国字, 9 strokes. No on reading; kun まさ・まさき. Shin Jigen origin: 会意, 木 + 正.
- **0002106800 (梧):** 11 strokes. On ゴ; kun あおぎり. 梧桐 is listed as both あおぎり and ゴトウ. Shin Jigen origin: 形声, phonetic 吾.
- **0003108600 (柊):** 9 strokes. On シュウ; kun ひいらぎ. Shin Jigen origin: 形声, phonetic 冬.
- **0006791100 (椰):** 13 strokes. On ヤ; kun やし. Shin Jigen origin: 形声, phonetic 耶.

## What survives from R1
- **Verdicts:** all 15 articles are CLEAN for correctness and adequate for scoped coverage. F1 is withdrawn, so the original report has no actionable defect left.
- **Optional items 1–7 are unchanged.** Item 3 (杜仲茶 translation wording) remains optional only.

## Limits
- **Tea section:** confirmed from raw HTML parsed via curl, not from a rendered browser DOM. That raw HTML holds the Daijisen section as static markup, so client-side rendering would not change the conclusion.
- **Carried over from R1, not repeated here:**
  - Shin Jigen was checked only through Kanjipedia's sourced なりたち, not in print.
  - The NDL scans for 抵梧 and the Kanjipedia kotoba pages were not opened, so the print attestation of 抵梧 is still UNVERIFIED by me.
  - JMdict checks rely on the packet's 05 file only.
- **Off-list check:** in R1 I also confirmed a Daijisen とちゅうちゃ heading via Weblio. That fetch was not one of the 15 targets and was not repeated; it is no longer needed because 686935 itself carries the section.