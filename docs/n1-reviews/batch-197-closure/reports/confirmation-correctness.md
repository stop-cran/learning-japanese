B197 CORRECTNESS — ORIGINAL-REVIEWER CONFIRMATION REPORT

## Snapshot
- Corrected local candidate: 0b179ddb4f7031845972d83c7326d1be561b1b88. Parent/blind snapshot: 76d44067bd16201e0c3f82b95dd9c040790925aa. Published base: 0b071ffdd2aba7170dcf147d99d1d7ecdf17d482. contentVersion: 457ee0351e52080b.
- Not published. I made no edits, commits, issues or files.

## Scope
- **Reviewer and model:** this session, claude-opus-5.5.
- **Facets:** (1) linguistic correctness; (2) scoped coverage of the 14 changed articles. This is a bounded confirmation, not a fresh blind review.
- **Reads:** strictly one tool request per response, each checked for complete delivery before the next. No parallel calls, batching or subagents. All from b197-confirm-0b179ddb4f70:
  1. overview.txt (full)
  2. original-correctness.txt (full)
  3. learner.diff (forceReadLargeFiles, complete through the final 錯誤.md hunk)
  4. articles-01.txt (full; 酷, 醸, 采, 鋳, 鋼)
  5. articles-02.txt (full; 錠, 錦, 錬, 錯, 感銘, 精錬)
  6. articles-03.txt (full; 醸し出す, 醸造, 錯誤)
  7. selector-binding.json (full)
  8. evidence-summary.txt (full)
  9. source-sakugo.json (full)
  10. families-01.txt (full; 1298420, 1378650, 1609650, 1282680)
  11. source-delta-01.txt (full, 86 lines)
- **Not read:** original-consistency.txt, original-comprehensibility.txt, author scorecards, inventory.json, render images, pair or caller artifacts, manifest/progress diffs. I did no new web retrieval this round. The supporting entries (Daijisen 錯誤 sense 1 「―を犯す」, Kotobank 事実の錯誤 vs 法律の錯誤, the 字通 錠 readings) are ones I retrieved myself in earlier rounds and recorded in my original report.

## Verdicts
- **Linguistic correctness: CLEAN.** No actionable defect established in the bounded scope.
- **Scoped coverage of the 14 changed articles (8 body changes and 7 header changes; 錯 has both): CLEAN.**
- **Not certified:** consistency, pair and selector safety, rendering, readability gates, native or device behaviour.
- **Raw red gates:** lint 1 (25 errors, 49 warnings) and reading_options 1 are disclosed in evidence-summary as red. I have not asserted them green and did not rerun them.

## Reconciliation of original findings

**F1 — RESOLVED.** words/錯誤.md, Meaning example and Distinctive meaning.
- **New example:** 「私は錯誤を犯した。(わたしはさくごをおかした。) — I made an error.」
  - Built on 錯誤を犯す, the collocation shown in Daijisen sense 1, which I verified earlier.
  - Grammatical. The reading is correct (さくご, no っ; おかした). The translation is accurate.
  - It is correctly framed as a constructed example, not a corpus quotation, in source-sakugo.json and the source delta.
  - The sentence is fairly formal and bare for a first-person confession, but it is natural enough for a model. This is not a defect.
- **Legal note:** now reads 「It also has specialized legal meanings; this card teaches the general error sense, not a legal definition.」
  - This removes the earlier narrow action/intention gloss.
  - It no longer conflates the civil-law sense with the criminal-law 事実の錯誤.
  - It does not claim that one legal sense covers all legal use.
  - Correct, and consistent with JMdict 1298420 (sense 2, field: law) and the Kotobank distinction.
- **Withdrawn element remains withdrawn:** I make no claim that 事実の錯誤 is impossible outside law. source-sakugo's "notEstablished" statement matches my calibration.
- **Citation:** the new Daijisen sense-1 citation is accurate.

**O3 — RESOLVED.** 錠.md now reads 「字通 (Jitsū)」; the source-evidence limits line is corrected the same way.

**O1 — UNRESOLVED (optional).** 錯誤.md, the Dictionary line still lists related IDs 2452390 (MIS), 2849826 (Miss/Ms.) and 2849827 (myth). This is noise only, with no learner-facing error.

**O2 — UNCHANGED (optional).** The 錯誤 Synonyms paragraph is still unchanged. It remains acceptable.

**O4 — UNCHANGED (optional).** 屯 is still in 采's gathering list. This is a pedagogical choice, not a defect.

## Regression check of changed passages (all correct)

**Recognition explanations — each matches the source facts and the quiz fields:**
- **采:** と.る and いろどり are "for recognition, not quiz practice". This matches quizKunyomi [].
  - 彩り (いろどり) is correctly attributed to 彩; the cited JMdict entry does not list 采.
  - すがた and うね are Kanjipedia 外 readings, verified earlier.
- **鋳:**
  - イ is a KANJIDIC2 on-reading. The new statement 「In 鋳る (いる), however, い.る is a kun reading」 is correct.
  - The 鋳物/鋳型 note correctly drops the word "frozen" without changing the claim.
  - シュウ is recognition-only, consistent with quizOnyomi [チュウ].
- **錦:** キン is illustrated by 錦秋 (きんしゅう), JMdict 2596390, recognition only. This matches quizOnyomi []. The rewording removes the priority-tag explanation without introducing an error.
- **錬:** the ね.る row is accurate.
  - JMdict 2841479: 錬る ねる "to temper (steel)".
  - JMdict 1559140 練る lists 錬る as a rare form.
  - This matches quizKunyomi [].
- **錯:** シャク is a KANJIDIC2 on-reading, for recognition only. The 錯覚 sound-change note is unchanged and correct.
- **錠:** テイ is a Kanjipedia 外 reading, and "This card practices ジョウ" matches the quiz fields. The 字通 たかつき and なべ wording is accurate, per my earlier 字通 retrieval.

**Spelling and reading boundaries — 精錬:**
- The added readings 製錬 (せいれん) and 精煉 (せいれん) are correct; JMdict 1380250 has one reading, せいれん.
- The 精錬/精煉 restriction on the training sense is still correctly stated.
- The rephrased caution ("does not make the spellings interchangeable") does not change the facts.

**Header-only quiz_exclusions — each is linguistically justified (these are guards, not teaching claims):**
- 酷 + 残: shared cruelty sense, as in 残酷.
- 醸 + 致: bring about or cause.
- 鋼 + 刀, 剣: JMdict 1282680 sense 2 is "sword steel; sword".
- 錯 + 非: wrongness.
- 感銘 + 感ずる: JMdict 1609650 sense 2 is "to be moved/impressed".
- 醸し出す + 生じる: JMdict 1378650 sense 1 is transitive "to produce/cause", parallel to the existing 生ずる guard.
- 醸造 + 製造, 生産: overlapping production senses.
- The two newly added families (1378650, 1609650) were read in full and support these guards.

**Unchanged:** titles, readings, levels, IDs, kanji/kunyomi/onyomi fields and body text outside the hunks. This is per selector-binding and my reading of the full articles; I did not run my own byte comparison.

## Optional (not required)
- 醸し出す prose mentions 生ずる but not the newly guarded 生じる. You could add it, but that is consistency or presentation work, not correctness.
- The five quiz_safety notes-heuristic warnings (酷–残, 醸–致, 鋼–刀/剣, 錯–非) concern presentation and consistency. They do not affect correctness, and I take no position on them.

## Limits
- No native-speaker, corpus or legal certification.
- The replacement sentence is accepted as a constructed example built on an attested collocation, not as an attested sentence.
- I did no fresh web retrieval this round. External support relies on my own earlier retrievals as recorded.
- Not reviewed: pair or selector proofs, reading-exposure and caller reachability, renders, readability, manifest and package evidence.
- A narrow clean confirmation does not retroactively close any unreviewed facet.
- **Process history (preserved):** my original pass was nonserial, as disclosed earlier. A later round included one two-call response, which I remediated. This confirmation round was strictly serial: 11 single-request responses, plus this message.