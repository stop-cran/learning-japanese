B216 R4 recheck: linguistic correctness and scoped coverage. Candidate 662575376b650df1c9635dc4b012f9eaf12918ab, parent 795ec64….

Read-only. I edited and published nothing, and no access was denied. I read all 13 files in the read list in full, one direct view at a time; 04-declarations.json in five ranges of 200 lines or fewer (1–959). I did not read any other review reports.

| path | correctness | scoped coverage |
|---|---|---|
| `kanji/欣.md` | CLEAN | CLEAN |
| `kanji/欽.md` | CLEAN | CLEAN |
| `kanji/毅.md` | CLEAN | CLEAN |
| `kanji/毬.md` | CLEAN | CLEAN |
| `kanji/汐.md` | CLEAN | CLEAN |
| `words/欣然.md` | CLEAN | CLEAN |
| `words/欣求.md` | CLEAN | CLEAN |
| `words/欽定.md` | CLEAN | CLEAN |
| `words/毅然.md` | CLEAN | CLEAN |
| `words/毬果.md` | CLEAN | CLEAN |
| `words/潮汐表.md` | CLEAN | CLEAN |
| `kanji/定.md` | CLEAN | CLEAN |
| `kanji/果.md` | CLEAN | CLEAN |
| `kanji/求.md` | CLEAN | CLEAN |
| `kanji/潮.md` | CLEAN | CLEAN |
| `kanji/然.md` | CLEAN | CLEAN |
| `kanji/表.md` | CLEAN | CLEAN |
| `words/潮.md` | CLEAN | CLEAN |

I reviewed the 11 new files in full. For the 7 retained files, I reviewed only the edited passages and their direct interactions, using 03 and the cumulative 17-since-initial-review.diff. The cumulative diff touches 欣, 求, 汐, 欣求, 欣然 and 欽定. 17-since-prior.diff covers only 欣然 and 欽定.

RECONCILIATION
- F1 (欣求, Low): CLOSED.
  - The title is now "earnest Buddhist aspiration". The meaning paragraph covers both enlightenment and Pure Land goals and keeps the aspiration distinct from the attainment.
  - The examples now show two genuinely different objects: 悟りを欣求し、山で修行を続けた is a new, natural literary example, and 極楽往生を欣求する is retained. This satisfies agreement point 4.
  - The kotobank ごんぐ heading is now labelled "Digital Daijisen and Seisenban Nihon Kokugo Daijiten", which is accurate because both appear on that page.
  - The neighbouring text is corrected as well: the 欣.md prose now says "pursues a spiritual goal", and the 求.md グ row reads "earnestly seeking a spiritual goal in Buddhism".
  - The 欣.md ゴン row ("especially for rebirth in the Pure Land") and the 欣求浄土 common-word line are consistent with the broader meaning.
  - The added direct exclusions (祈る, 願う, 願い, 希望, 望む, 望み, 憧れる) are reasonable meaning overlaps. In 22, 開眼 is still offered as a wrong answer, which is appropriate: it names an awakening, not an aspiration.
- O1 (欽定): MOSTLY CLOSED.
  - 編纂した (へんさんした) replaces 編集した, and its reading and English are correct.
  - The English explanation now names Iwakura Tomomi's proposal.
  - Remaining optional point: the Japanese sentence still reads 「一八八一年の案」. 岩倉具視の意見書 would make it self-contained. This is acceptable as is.
- O2 (欣然): CLOSED. The unclear "read the と together" line is gone, and the new sentence is clear. Both examples still use 欣然と + verb, but the attributive form 欣然たる is explained elsewhere in the article, so this is acceptable.
- O3 (汐): CLOSED. The うしお row now notes the culinary abbreviations and says correctly that only the sea meaning is poetic. This matches the wording in the retained 潮.md article.
- Earlier limit L1 (Kanjipedia 欽 returned HTTP 500): RESOLVED with fresh evidence. The page loaded today.
  - Its なりたち section cites Shin Jigen and classifies 欽 as 形声, with 欠 plus the phonetic 金.
  - Its readings are キン and つつしむ・うやまう.
  - It lists 欽む as a separate word heading.
  - This supports the 欽.md analysis and its 欽む row. 22 also records hashes for both Kanjipedia pages.

NEW CONTENT
- 欽定 / 勅定 contrast: correct. Today's fetch shows that both Digital Daijisen and Seisenban 日国 head ちょく‐じょう【勅定／勅諚】. Their first sense is something the sovereign personally decided, and both also list "imperial order" senses. The article says the meaning "overlaps" and the first kanji and the reading differ. That is accurate and not overstated.
- The new 欽定 typing hint, "First kanji has 金 left of 欠", is correct. The Type controls in 22 (recorded, not rerun) grade 勅定, 勅諚 and ちょくじょう as Wrong in every arm. With the cue naming the components, I accept that as the intended behaviour.
- I found no regressions. Examples, readings and kana elsewhere are unchanged from R2.

R2 OBSERVATION: 欽 WITH 銀 (correction of wording)
The row in 18 is: selected projection, target 欽, On mode, asked key きん, pool pair-銀 (size 2), 128 seeds, unavailable 128/128, no alternative offered as wrong, no first hit. That means no question was generated for that pairing; it is an unavailable case, not a safe generated question. In R2 I said this happened "because" 欽 also has the reading ぎん. That cause was my inference from the extra reading in 04 and the 字通 ギン reading; it is not recorded in 18.

For contrast, these 毬 rows in 18:
- Generated and safe: 毬 On, key きゅう, full pool (2097): unavailable 0, alternative offered as wrong 0.
- Not generated under the selected projection: 毬 Kun, no key, in the full, pair-傘 and pair-球 pools: unavailable 128 each.
- Rejected projections: in mari-kun and iga-kun, the pair-傘 and pair-球 rows offer the alternative reading as a wrong answer (128 of 128). The mari-kun projection also makes the reverse 球/たま question in pair-毬 offer まり as wrong.

EVIDENCE: FRESH VS RECORDED
- Fresh this round: kotobank 勅定 (Daijisen and 日国 headings) and Kanjipedia 欽 (Shin Jigen なりたち, readings and the 欽む word heading).
- Fresh in R2 and not re-fetched for unchanged text: kotobank 汐, 欣求, 毬, 欽 and 潮汐表; Kanjipedia 欣, 毅, 毬 and 汐 (the 汐 Shin Jigen entry gives 形声 with the phonetic 夕); the NDL description04 page; and the JMdict family records.
- Recorded and accepted, not independently checked: the hashes in 22 and the Dōgen 出家功徳 and Jōdo Shū dictionary contexts (I did not fetch those pages), the 22 meaning and Type controls, and the 18 trials.
- Not inspected: 22-supplemental-families.xml (optional; the comparison senses in 22 were enough for my facet), the render folder, and the gate, test and render evidence (08–16, 19–21, 23), none of which were in my read list. I accepted those as recorded.

OPTIONAL
- 欽定 example 1: consider 「岩倉具視の意見書は、欽定憲法を求めていた。」 so the Japanese sentence does not depend on the English note.

No findings remain.