# B178 confirmation: correctness and scoped coverage

**Snapshot:** revision 69dbda24e13fe4abb178def3b6c97e99044eb7cf against bede5541a12b65bc63977b382b0395fb8dbcce37. No edits or commands.

## Scope
- **Read:**
  - `confirm-articles-1.txt`, the only confirm-articles file. It holds the 7 changed articles: kanji/浜, kanji/浪, words/浄化, words/浜, words/浦, words/浸す, words/浸る.
  - `confirm-diff-1.txt` and `confirm-source-evidence.json`.
  - `confirm-comparison-1.txt`: 凝る, 沈める, kanji/洞, kanji/浦, kanji/洪, words/洪水.
  - `confirm-families-1.txt` and `confirm-ledger-1.txt`, for the row-specific IDs.
- **Not assigned:** comprehensibility, consistency and quiz safety. They are not reviewed.
- **Evidence classes:**
  - **(a) Fresh read of supplied JMdict XML.** This is packet evidence, not live dictionary access.
  - **(b) Author-supplied Daijisen rechecks.** I did not reproduce these.
  - **(c) My own fresh web access.** I attempted one Weblio 洞 fetch this round and it was denied again. I have none.

## Verdicts
| Article | Correctness | Scoped coverage |
|---|---|---|
| kanji/洞 | CLEAN (F1 withdrawn on class-(b) evidence) | CLEAN |
| kanji/浦 | CLEAN | CLEAN |
| kanji/浜 | CLEAN | CLEAN |
| kanji/浪 | CLEAN | CLEAN (gap closed) |
| words/浦 | CLEAN | CLEAN (sense 2 stated, not isolated by an example; optional) |
| words/浜 | CLEAN | CLEAN (senses 1–3 cited by sense) |
| words/浄化 | CLEAN | CLEAN (senses 1 and 2 both exemplified) |
| words/浸す | CLEAN | CLEAN |
| words/浸る | CLEAN | CLEAN |
| words/洪水, kanji/洪 | CLEAN | CLEAN |
| 凝る, 沈める (comparison claims only) | CLEAN | CLEAN |

- **kanji/浦:** I omitted it from my first table. Verdicts here come from the confirm-comparison copy.
  - Readings: ホ is source-only (曲浦 きょくほ, 1870480) and うら is taught.
  - Meaning: it names both inlet and shore. The caution against treating 浦 and 浜 as strict water-versus-land opposites matches JMdict 1172540 senses 1 and 2.
  - Other claims: the 裏 homophone and place-name caveats are accurate.
- **No regression found** in any revised passage.
- **Reused-article and unchanged articles:** I did not re-read them.

## Findings reconciliation
- **F1 (洞 ほら, 木の洞 きのほら): withdrawn as a defect.**
  - The supplied Daijisen heading ほら【洞】 shows 木の―.
  - My claim that きのうろ is the conventional reading was unsupported prior knowledge.
  - The separate うろ entry (2036320) does not invalidate it.
  - Row IDs are correctly narrowed to [1453850], which drops 2036320 and 1453890.
  - The card's Metadata line still lists 1245930, 1453850, 1453890, 1588340 and 2036320.
  - This rests on class (b) only.
- **F2 (浦 example 2): resolved.** The new sentence no longer claims sense 2. It says the sentence "could describe an inlet view or broader coastal scenery". The Daijisen recheck agrees.
- **F3 (浜 sand sentence): resolved.** "Neither restriction is correct: 浦 is not limited to water, and 浜 is not limited to sand" is accurate. It agrees with words/浦 and kanji/浦.
- **F4 (kanji/浜 "rocky"): resolved.** The text now reads "does not require sand, but … not every rocky coast or cliff a 浜". That fits the Daijisen "海や湖 / 平地" (level land) recheck. The lake-shore wording is supported only by Daijisen, which is cited.
- **F5 (温泉に浸る): withdrawn.**
  - Daijisen ひたる sense 1 supplies 温泉に―・る.
  - JMdict 1362570 sense 1 covers "soaked/submerged".
  - My preference for 浸かる was not evidenced.
- **F6 (citation scope):**
  - **浜: resolved.** JMdict 1490710 has sense 1 as beach, sense 2 as Go captured stones and sense 3 as Yokohama. The article cites them that way. The archaic sense 4 (riverbank) is neither cited nor taught.
  - **洪水: partially resolved.** The figurative paragraph is supported by the linked Daijisen sense 2 (情報の―), class (b). The line still says "JMdict … sense 1" and does not attribute the paragraph. JMdict 1279930 has only "flood; flooding". Optional polish.

**Other items checked**
- **Row-specific IDs (five rows narrowed):**
  - Narrowing: 泌ヒ keeps 1583810 and 1602070; 津シン keeps 1591690; 浄きよ.い keeps 1378140; 浸シン keeps 1362630.
  - Whole-card citations: unchanged in the articles I saw.
  - Not checked: I did not inspect entry 1391120.
- **浪 recognition:** 波浪 はろう (1471100) and 放浪 ほうろう (1516900) both use ロウ, correctly. The 浪人 senses (masterless samurai, exam-retaker) match 1560780. The new IDs are retained.
- **浄化:** 政治を浄化する matches JMdict sense 2 "cleanup (e.g. of politics)" and the Daijisen clause.
- **浸す/沈める (1431680):** the overlap is submerge. The remark that 浸す additionally covers moistening matches sense 2, "moisten; wet".
- **浸る/凝る (1239070 sense 2):** "absorbed in a hobby" is supported. The remark that 凝る is not a soaking verb is accurate.

## Optional
- **words/浦:** "its English translation" could say "the sentence". A sense-2 example could be added if a sourced one exists.
- **words/浜:** "Neither restriction" has an implicit antecedent. This is a readability observation, outside my facet.
- **kanji/浪:** 浪人 omits JMdict's "jobless person" sense. "Can mean" is not exhaustive, so this is not a defect.
- **沈める article:** it cites senses 1–2, and JMdict 1431680 has a third ("floor an opponent"). It is pre-existing and unchanged.
- **Carried over, unchanged and not re-read:** the 安泰 も/"Even" nit, the missing ずい note on kanji/水, and uneven disclosure of extra kun readings. 浪 なみ is now disclosed; ラン and みだりに still are not.

## Limits
- **Author evidence:** the author's own file says it is not final closure. It resolves my access-limited hypotheses only as author-reported short clauses. It is not independent verification and not native or device acceptance.
- **My access:** no fresh Daijisen access, and one more denied fetch this round.
- **Not verified:** the homophone entry 1594280 cited by 沈める.
- **Unreviewed:** unassigned facets. I did not assess quiz files; I saw the ledger's quiz exclusions only in passing.
