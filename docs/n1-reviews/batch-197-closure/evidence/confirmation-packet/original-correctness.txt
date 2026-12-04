B197 CORRECTNESS REVIEW — FINAL COMPLETE REPORT (continuation 2)

## Snapshot
- Commit 76d44067bd16201e0c3f82b95dd9c040790925aa, base 0b071ffdd2aba7170dcf147d99d1d7ecdf17d482, contentVersion ce849ba1b68e069f. The snapshot is unchanged. The candidate is local and unpublished.
- I made no edits, commits or report files and used no subagents.

## Scope
- **Reviewer:** this session. Actual model: claude-opus-5.5.
- **Assigned facets:** (1) linguistic correctness; (2) scoped coverage of the 26 new and 15 edited articles. All other facets are not certified.

**Evidence history, kept separate:**

1. **Original pass (disclosed process failure).**
   - 13 overlapping calls, up to 6 per response, and 10 undelivered snapshot lines.
   - These reads count only as historical evidence. They are not accepted serial review.

2. **Continuation 1 (25 serial responses, accepted in your audit).** Read fully and serially:
   - snapshot.txt, common-01..04 and reused-01..03 (all 41 articles), and changed-01..02;
   - format-01, plus content-contract-01 from line 91 to the end (the kanji/word sections);
   - frozen-01 (lines 1–412), stroke-evidence-01, external-01, and source-record-01..02;
   - Kotobank 錯誤 (full);
   - Weblio 錯誤 (the デジタル大辞泉 portion).

3. **Continuation 2 (this round).**
   - **Packet re-reads, one complete view each, delivery checked:**
     - families-01 (1–589), families-02 (1–493), families-03 (1–582), families-04 (1–599) and families-05 (1–567), each read alone.
     - **Disclosure:** at first I requested families-06 and primary-01 together, in ONE response with two calls. That was a serial violation, although both arrived complete.
     - I then re-read families-06 (1–149) alone and primary-01 (1–527) alone, each delivered completely and checked. The serial record for all seven files is therefore restored.
   - **Fresh web retrievals, one call each and serial:**
     - Kanjipedia kanji pages 0002385400 酷, 0003531400 醸, 0002496200 采, 0006691500 銘, 0004755500 鋳, 0002319500 鋼, 0003525600 錠, 0001638100 錦, 0007311900 錬 and 0002579100 錯.
     - Kotobank 喝采-45194: the 精選版 日本国語大辞典 and 普及版 字通 sections.
     - Kotobank 錠-78809 at offsets 0–5000 and 5000–13000. This covers the デジタル大辞泉, the 字通 section in full, and the encyclopedia sections.
     - Some Kanjipedia pages truncated only inside the same-radical link lists, after the 成り立ち text had fully arrived.
   - **External-01 URL lookup:** one grep that returned the URLs only.

**Not read:**
- the mechanical supplement, author scorecards, other reviews and adjudications;
- content-contract-02..09 and content-contract-01 lines 1–90;
- comparisons other than the 剣 block (not all 214 were checked);
- quiz-requiredReciprocalPairs, so the claim of 32 reciprocal pairs is UNCHECKED;
- the Kotobank 精錬, 製錬, 鋼, 残 and 錦 pages and the Kanjipedia kotoba pages listed in external-01, which I did not retrieve again.

## Verdicts
- **Linguistic correctness: NEEDS FIX (minor, F1 only).**
- **Scoped coverage of the 26 new and 15 edited articles: CLEAN.**
- Origin, phonetic, source-only-reading and 喝采-etymology claims were UNVERIFIED in the last report. The fresh retrievals below VERIFY them.
- **Still unchecked:** reciprocal pairs; comparison passages outside 剣.

## Findings

### F1 — minor — correctness/examples — words/錯誤.md:17 (context lines 21, 29)
- **Claim:**
  - Line 17 has the example 「その説明には事実の錯誤がある。」, glossed "That explanation contains a factual error."
  - Line 29's legal note describes the action/intention mismatch, which matches JMdict 1298420 sense 2 and the civil-law sense in デジタル大辞泉.
- **Evidence:**
  - Kotobank (世界大百科事典, 日本大百科全書) treats 事実の錯誤 as a criminal-law term of art: 構成要件的錯誤, contrasted with 法律の錯誤.
  - デジタル大辞泉 sense 1 attests 錯誤を犯す and 試行錯誤; sense 2 attests 時代錯誤.
  - No consulted source attests 事実の錯誤 as a general "factual error" collocation, and format-01 requires attested examples.
- **Calibration:** I WITHDRAW the categorical claim that a nonlegal reading is impossible. This is a marked, unattested model collocation that collides with a legal term of art. It is not established as a mistranslation.
- **Learning impact:** a learner may adopt 事実の錯誤 as an everyday phrase. Line 29 also points at a different legal sense than the one this phrase names.
- **Remedy:**
  - Replace the example with a frame attested in デジタル大辞泉: 錯誤を犯す, 試行錯誤 or 時代錯誤. The full sentence must be verified by the writer.
  - Optionally note that 事実の錯誤 is a criminal-law term.
- **Confidence:** medium-high that the collocation is unattested and collides with the term of art; low on any claim that it is outright wrong.

No other actionable defects were established.

## Verified this round (fresh, serial)

### Kanjipedia 成り立ち
All ten are TEXT (角川新字源 改訂新版), not images, and each supports the packet claim.

| Kanji | Source text | Supports |
|---|---|---|
| 酷 | 形声。酉と、音符吿(コク)。味のこい酒→「きびしい」 | 酉 + 告 |
| 醸 | 旧字は形声。酉と、音符襄。常用漢字は省略形の俗字 | 釀 = 酉 + 襄 |
| 采 | 会意。爪と、木。手で木から果実などを取り集める→「とる」 | 爪 + 木 |
| 銘 | 形声。金と、音符名。功績を記録する意 | 金 + 名 |
| 鋳 | 旧字は形声。金と、音符壽 | 鑄 = 金 + 壽 |
| 鋼 | 形声。金と、音符岡。きたえて強くした鉄 | 金 + 岡 |
| 錠 | 形声。金と、音符定。祭器の意 | ritual-vessel sense |
| 錦 | 会意形声。帛と、金(ひかる)。五色にかがやく絹 | 帛 + 金 as meaning and sound |
| 錬 | 旧字は形声。金と、音符柬。常用漢字は省略形 | 鍊 = 金 + 柬 |
| 錯 | 形声。金と、音符昔。めっきする、ひいて「まじる」。転じて「たがう」「おく」 | plating → mixing |

### Kanjipedia readings (外 = outside the official reading list)
| Kanji | On | Kun |
|---|---|---|
| 酷 | — | 外 きびしい, むごい, はなはだしい |
| 采 | — | 外 とる, いろどり, すがた, うね |
| 銘 | 外 ミョウ | 外 しるす |
| 鋳 | チュウ, 外 シュ | いる |
| 錠 | ジョウ, 外 テイ | (no kun) |
| 錯 | サク, 外 ソ | 外 まじる, あやまる, おく |
| 錬 | — | 外 ねる |
| 鋼 | — | はがね (中) |
| 錦 | キン | にしき |
| 醸 | — | かもす (高) |

- These support the source-only-reading claims.
- Strokes and radicals on these pages again match the earlier verification: 酷 14, 醸 20, 采 8 (釆 radical), 銘 14, 鋳 15, and the other five 16.

### 喝采 origin — supported
- 精選版 日本国語大辞典: 「もと中国で、かけ声をかけて、さいころを投げることをいったところから」. It also cites 通俗孝粛伝 (1770) and 水滸伝.
- 普及版 字通: 「もと博の采をふるとき、かけ声をかけてふること。のち拍手して賛美すること」.
- JMdict 2215020 (采 as a rare form of 賽, dice) agrees.

### 字通 錠 — supported
- 字音: ジョウ（ヂャウ）・テイ. 字訓: たかつき・なべ.
- 説文 「鐙なり」, described as a footed 豆 vessel (たかつき), and also a cooking vessel with a stove.
- 「わが国では錠前の意に用い、またタブレット形式の薬剤をいう」.
- デジタル大辞泉 adds that the lock sense 「本来『鎖』であるが、後世『錠』の字を当てる」 and that it is a Japanese usage. This is consistent with JMdict 1633480 listing 鎖 and 鏁 as rare forms.

### JMdict family/primary re-reads — no new defects
- They confirm the article claims for:
  - 錯誤 1298420 (sense 2 is legal; ichi1), 錯覚, 残酷, 施錠 せじょう, 醸し出す and its variants, 醸造, 錠剤, 精錬 (the training sense is restricted to 精錬/精煉) and 製錬;
  - 鋳造, 鋳る (Ichidan; 鑄る outdated), 鉄鋼, 鋼 (こう restricted to 鋼; 刃金 rare), 錦, 銘々 (usually kana), 錬金術 (two senses), 錬る 2841479, 采 2857774, 喝采 (喝さい search-only), 感銘 (肝銘 rare);
  - 酷い 1602060 (usually kana; 非道い rare).

## Optional (not defects)
- **O1 (confirmed):** in 錯誤.md:31, related IDs 2452390 (MIS), 2849826 (Miss/Ms.) and 2849827 (myth) are noise. 1130650 ミス (mistake) is the relevant one.
- **O2:** consider rewording 錯誤.md:21.
- **O3:** romanization "Jitsu" should be "Jitsū" (字通).
- **O4:** the 屯 grouping in the 采 article is a pedagogical choice and could be reconsidered.

## Limits
- I give no native-speaker or exhaustive certification and had no finding quota.
- I did not check the 32 reciprocal pairs or the comparison passages beyond 剣.
- I read only the kanji/word portion of the content contract.
- Kotobank 精錬, 製錬, 鋼, 残 and 錦 and the Kanjipedia kotoba pages were not freshly retrieved. I relied on the packet excerpts, which matched JMdict.
- I did not independently re-derive the frozen-row counts beyond the earlier frozen-01 read: 22 rows, 8 recognition-only.
- **Process:** the original pass was nonserial (disclosed above). This round contained one two-call response, which I remediated by re-reading both files alone. Everything else was strictly one call per response.