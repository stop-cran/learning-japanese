B218 R4 confirmation review. Candidate: 29b709eb3d963b8cdbfceff762a376fea68a0a6b. Parent: acf0e92b7597125d4f692cd39adf40eaf81367c5. Version: a896e020cb4eb1df. The review was read-only and I made no edits or posts. There were no access denials. I made one direct tool call per response.

The first column is the assigned facet (Japanese/source correctness); the second is scoped coverage.

| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/渚.md | CLEAN | CLEAN |
| kanji/渥.md | CLEAN | CLEAN |
| kanji/澪.md | CLEAN | CLEAN |
| kanji/熙.md | CLEAN | CLEAN |
| words/渚畔.md | CLEAN | CLEAN |
| words/優渥.md | CLEAN | CLEAN |
| words/澪つくし.md | CLEAN | CLEAN |
| words/康熙字典.md | CLEAN | CLEAN |
| kanji/優.md | CLEAN | CLEAN |
| kanji/典.md | CLEAN | CLEAN |
| kanji/字.md | CLEAN | CLEAN |
| kanji/康.md | CLEAN | CLEAN |
| kanji/畔.md | CLEAN | CLEAN |

## Findings

There are no actionable findings and no regressions.

## Dispositions of the original points

**D1, 優渥 deference and attribution: RESOLVED.**
- **Change:** the Meaning section now says the word is "a deferential way to acknowledge someone's favor or words, traditionally those of a ruler or other superior". It adds that the word is not limited to royalty, which is needed for the 1984 usage. Example 1 now reads 天皇皇后両陛下から優渥なるお言葉をいただいた, with matching kana and English.
- **Verification:**
  - The 1993 speech (112613895X00319930602_019) has 天皇皇后両陛下 … 県下遺族の代表に対し大変優渥なるお言葉.
  - Nihon Kokugo Daijiten's examples are 太上皇 and 帝家. Jitsū gives the sense 恩沢・天恩. Daijisen's example is 聖慮の―なるに.
  - The kana for example 1 are correct, including てんのうこうごうりょうへいか.
  - The English "The Emperor and Empress spoke graciously to the representatives" is a fair rendering of "received gracious words from".
- **Regression check:** example 2, the note on なる/な and the synonym section are unchanged and still accurate.

**D2, 澪つくし poetic sound-play: RESOLVED.**
- **Change:** the article adds that in waka, みおつくし can suggest 身を尽くし, "devoting oneself fully", and that this is wordplay, not how the marker got its name.
- **Verification on kotobank 澪標:**
  - Daijisen notes the play on 身を尽くし in waka and illustrates it from the Shikishi Naishinnō collection.
  - Nihon Kokugo Daijiten: the same wording. It also gives the 枕詞 use and the 万葉集 examples 3429 and 3162. Its usage note mentions the 元良親王 poem みをつくしても.
  - The Heibonsha encyclopedia (世界大百科) describes this play on words as a poetic usage since the Man’yō period.
- The "not the derivation" qualifier is correct: Daijisen and Nihon Kokugo Daijiten derive the word from 澪つ串, with つ equivalent to の.
- The romanized みをつくし is the correct historical spelling.
- **Optional, not required:** the JMdict "poetical term" flag (entry 2025520, now pinned in source file 23) is still not stated in the prose. The new waka sentence covers the substance.

**熙 historical gloss: RESOLVED.**
- **Change:** the かわ.く row now reads: "KANJIDIC2 lists かわく, 'to dry.' Jitsū rejects 'drying' as the character's original meaning."
- **Verification:** this matches Jitsū as I read it in R1. It cites 説文's 燥くなり and then says 「乾燥の意ではなく」. Source file 23 also matches the term 乾燥の意ではなく.
- It now separates the inventory listing from the dictionary's rejection and does not delete the listed reading.
- **Accepted as recorded:** KANJIDIC2 includes かわく. This is unchanged front matter.

**渚 practice clarification: RESOLVED.**
- **Change:** the article adds: "The reading quiz asks for ショ, as in 渚畔. … なぎさ is the useful reading to recognize; it isn't quizzed here."
- **Verification:** this matches the declarations in file 04: quizOnyomi is [ショ], quizKunyomi is empty, and the なぎさ reading is marked as not selected.
- **Common words list:** 渚 is now glossed "the shore where waves break", which matches Daijisen's 波打ち際. 渚畔 is now glossed "a compound found in older prose", which matches the JMdict archaic flag on entry 1883400.

**Shin Jigen attribution (R1 note, already withdrawn): still RESOLVED.**
The 渥, 澪 and 熙 articles are unchanged. Kanjipedia's なりたち sections quote 『角川新字源 改訂新版』:
- 渥: 音符 屋.
- 澪: 音符 零.
- 熙: 形声, with the sound キ.

## Sources read

**Directly:**
- shared-read-list.json.
- All nine named files in full: 00, 01, 02-01/02/03, 03, 04 (lines 1–260, 260–520 and 520–end), 05 and 17. Also 23-repair-sources.json.
- 17 contains exactly four hunks, in 渚, 熙, 優渥 and 澪つくし.
- 03-retained.diff is identical in substance to R1.
- 01 confirms that these are the only revised paths, and file 23 says front matter is unchanged in all four.
- Freshly fetched in this round: kotobank 澪標, which contains Daijisen, Nihon Kokugo Daijiten and the Heibonsha encyclopedia.

**Directly in R1, still applicable because those passages are unchanged:**
- Diet speeches 1993/019, 1984/330 and 2006/233.
- NDL scans for both 渚畔 examples.
- Kotobank entries for 渚, 渚畔, 渥, 優渥, 熙 and 澪.
- JMdict entries.
- Kanjipedia entries for 渥, 熙, 澪 and 渚.
- Both Osaka emblem pages.
- The Tokyo Metropolitan Library exhibit and the CODH catalogue.

**Accepted as recorded:**
- The KANJIDIC2 inventory, including 熙 かわく.
- The 1935 and 1895 dates.
- The Daijisen 康熙字典 page.
- The stroke diagrams.
- The hashes in source file 23.

## Limits

- I read Jitsū only through kotobank excerpts; I did not re-fetch the 熙 and 優渥 Jitsū text in this round.
- I did not open the render captures, the trial results in files 08–20, or the family packets. Device, font and quiz acceptance are outside this facet.