B220 blind correctness + scoped-coverage review — candidate 917b2683e8e3d40f7eab352d2355cd5214b8abcf, parent e198cf6f.

RESULT: No actionable (NEEDS FIX) findings. All 12 paths are CLEAN for correctness and CLEAN for scoped coverage. Three optional low items are listed below.

WHAT I READ (serially, one direct call at a time)
- I read every file on shared-read-list in full: 00-readme, 01-snapshot, 02-articles-01/02/03 (all 12 article texts), 03-retained.diff and 05-selected-families.xml. I read 04-declarations.json in the ranges 1-200, 201-400 and 401-604, and all three returned the full ranges.
- From the family packets I read only the targeted entries: lines 295-470 of family-packets-02 (1555900 瑠璃/琉璃, 1757820 玲瓏, 1845870 琢磨, 1916510 玲玲) and grep hits for 琢く (rarely used kanji form under 1523940), 琉金, 光琳派 (こうりんは), 切磋琢磨, 彫琢, 琉球王国, 琉球料理, 琉球列島, 琉球諸島 and 白玲. I did not read the other packet files (06-21, gates, slices) or the renders.
- I checked the git trees read-only in <home>\repos\learning-japanese (the working checkout is stale; I made no checkout).
  - All 31 link targets exist at the parent: 瑠璃, 磨く, 料理, 地球, 列島, 諸島, 将棋, 名人, 女王, 優勝, 派, 鍛錬, 練習, 上達 and the 17 kanji cards (瑠 伶 鈴 硫 豚 逐 塚 彫 研 琴 令 冷 玉 林 森 流 理).
  - 沖縄, 切磋琢磨, 研磨, 玲瓏, 彫琢, 光琳派, 琉球料理 and リンパ have no articles in the candidate, which matches their unlinked mentions. 玖, 珠, 璃 and 白檀 exist.
- Binding check: all 8 new articles plus 球 and 磨 match 01-snapshot byte for byte. The 派 and 白 blobs are stored with CRLF (blob IDs 168a32dfc and a4ef9ced6 equal the 03 diff index lines). Their bindings match the LF-normalized bytes. 派 matches exactly. 白 matches only with the trailing final newline kept, so its packet text is equivalent.
- I fetched these sources myself:
  - JSA Hakurei top page and match 1 page. Founding structure confirmed; the challenger comes from 女流順位戦 A級, with a playoff on ties. The 2021 first match was Nishiyama over Watanabe Mana, 4-0, which confirms "ended 4–0".
  - Daijisen 白玲戦: founded in 2020 (Reiwa 2); the holder plays the league winner over seven games; five or more terms in total give the クイーン白玲 title and the right to join the Free Class. All match.
  - Kotobank 琉球: I saw only the World Encyclopedia section, which corroborates the 14th-century three states, 中山, the Chinese-given name and the 1609 Satsuma conquest. I did not reach the Daijisen and Nikkoku sections, so I accept the declared headings and terms as recorded.
  - TNM Ryukyu exhibition: it defines the kingdom as spanning present-day Okinawa Prefecture and the Amami Islands. Confirmed.
  - KNM 2015 Rinpa: the term is modern, and the lineage is admiration rather than teacher to pupil. Kōrin's later Wind God and Thunder God screens are named there. Confirmed.
  - e-Museum 100321: Kōrin's copy of Sōtatsu's Wind God and Thunder God, with Hōitsu's silver-ground reverse. Confirmed, and it supports the gold-and-silver example.
  - Kotobank 琢磨 (Daijisen and Nikkoku): Nikkoku says 琢 is striking with a chisel and 磨 is rubbing with sand or stone; Daijisen gives polishing gems, extended to learning and arts. Confirmed for 琢 and 琢磨.
  - Issue 60 comment 7058679348 point 4: the format contract. Applied.
- Accepted as recorded, not checked freshly: the Kanjipedia pages for 玲, 琉, 琢 and 琳 (Shin Jigen analyses, 琳琅); Daijisen 琢 (kanji item), 彫琢, 琳派, 光琳派 and 玲玲 (Taiheiki); the J-STAGE Takasu PDF; KANJIDIC2 readings and stroke counts; and the 琢 older 12-stroke form (consistent with U+FA4A).

PER-PATH VERDICTS (correctness / scoped coverage)
1. kanji/玲.md — CLEAN / CLEAN.
   - Allocation: レイ only, attached to 白玲 at sense 1.
   - JMdict glosses of 玲瓏 are reproduced accurately.
   - 玲玲 is correctly marked archaic in JMdict and cited from Daijisen as non-practice.
   - The distractor notes are accurate (伶 shares レイ; 鈴 has 金).
2. kanji/琉.md — CLEAN / CLEAN.
   - The quiz practices リュウ, with ル for recognition only.
   - "JMdict lists 琉璃 only as a rarely used spelling of 瑠璃" is exact: 1555900 marks 琉璃 as a rarely used kanji form.
   - 琉金 (2872268) and 琉球料理 are verified.
   - 流 and 硫 sharing リュウ is stated correctly.
3. kanji/琢.md — CLEAN / CLEAN.
   - The quiz practices タク only. みが.く is recognition only, and 琢く is correctly given as a rarely used form under 1523940.
   - The 切磋琢磨 example is natural and the translation is right.
   - 彫琢 senses (gem / writing) agree with the declared Daijisen terms.
   - The right-side comparisons with 豚, 逐 and 塚 are accurate.
4. kanji/琳.md — CLEAN / CLEAN.
   - リン only.
   - The derivation from 光琳 is correct and confirmed by KNM.
   - 光琳派 こうりんは is confirmed by the JMdict reading and the Daijisen heading こうりん‐は.
   - The 琴 description (two 王 above 今) is correct.
5. words/白玲.md — CLEAN / CLEAN.
   - Identity, field and sense match JMdict 2859219.
   - All historical and rule claims are freshly confirmed, including the 4–0 first match and the Queen/Free Class rule.
   - Both examples are natural Japanese; the readings (よんしょう, さんき) and translations are correct.
   - It follows the point-4 shape (two examples, combine, synonyms, distinctive, Dictionary line with JMdict and Daijisen).
   - The untagged-word justification is outside my sample (limit).
6. words/琉球.md — CLEAN / CLEAN.
   - The reading allocation is リュウ+キュウ.
   - The scope variation (Nikkoku's two areas, TNM including Amami) is described faithfully.
   - The dates are correct: 1609, 1872 琉球藩, 1879, and 2000 World Heritage.
   - Both examples and translations are correct.
7. words/琢磨.md — CLEAN / CLEAN.
   - Noun, suru-verb and transitive match JMdict 1845870.
   - Sense order (literal, then figurative) matches Daijisen and Nikkoku.
   - The literal-use example is a defensible register choice, backed by Nikkoku's literal sense and the technical citation.
   - 技を琢磨した is natural.
8. words/琳派.md — CLEAN / CLEAN.
   - It matches JMdict 2736060 (abbreviation; xref 光琳派).
   - The ぱ/は contrast is correct.
   - The リンパ (lymph) warning is correct.
   - The lineage and KNM paraphrases are accurate and concise. The examples are correct.
9. kanji/派.md — CLEAN / CLEAN for the changed row and metadata. 琳派 りんぱ is correctly placed under ハ, and the metadata entry ID 2736060 is correct. See optional item O1.
10. kanji/球.md — CLEAN / CLEAN. The 琉球 row and entry 2731460 are correct.
11. kanji/白.md — CLEAN / CLEAN. 白玲 is correct under ハク, and 2859219 is correct. The new Metadata line is harmless.
12. kanji/磨.md — CLEAN / CLEAN. 琢磨 たくま under マ is correct, and 1845870 is correct.

OPTIONAL (low, non-blocking)
- O1 — kanji/派.md, Notes (around the 立派 bullet). The new 琳派 row shows ハ→ぱ after ん, but the card explains ぱ only after small っ (立派). The 琳派 article does cover it. Remedy: add one clause such as "also ぱ after ん, as in 琳派 りんぱ". Confidence: medium that a learner could notice the gap.
- O2 — words/琳派.md, Meaning line. "School of Japanese painting from the Edo period" is narrower than the sources: JMdict gives 17th to early 20th century, and KNM describes it across lacquer, ceramics and calligraphy (Kōetsu). Remedy: "a school of decorative art, mainly painting, that arose in the Edo period". Confidence: medium. Not an error, because the article title says "school of painting" and matches JMdict.
- O3 — words/白玲.md, Distinctive meaning. "Winner of the 女流順位戦" could say A級, with a playoff on ties, per the JSA page. This is a simplification only.

LIMITS
- I did not inspect the renders, the quiz and typing trials (08, 09, 18, 20), the gates, or option ambiguity in both directions. Those belong to other facets.
- I did not fetch the Kanjipedia pages.
- I did not reach the Daijisen and Nikkoku sections of the 琉球 page.
- I did not read the writer's rationale or any other review.
- I made no edits and had no tool denials.