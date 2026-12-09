B220 correctness + scoped-coverage review, RERUN (serial). Candidate 917b2683e8e3d40f7eab352d2355cd5214b8abcf; parent e198cf6f. Packet b220-917b2683e8e3-blind.

RESULT: no actionable findings. All 12 paths CLEAN for correctness and CLEAN for scoped coverage. Three optional low items follow.

READS THIS TURN (strictly one tool call per response, each awaited; no parallel calls, wrappers, agents or background work; no denials)
1. shared-read-list.json.
2. 00-readme.txt, 01-snapshot.json, 02-articles-01.txt, 02-articles-02.txt, 02-articles-03.txt and 03-retained.diff, each in full.
3. 04-declarations.json in three bounded calls (1-200, 201-400, 401-604); all three returned their full extents and the file ends at 604.
4. 05-selected-families.xml in full.
5. One grep across family-packets-*.txt: 琉璃 and 琢く (both rarely used kanji forms), 光琳派 こうりんは, 琉金 りゅうきん, 玲瓏 and 玲玲.
6. family-packets-02 lines 400-465: 1757820 玲瓏 glosses, 1845870 琢磨 and 1916510 玲玲 (misc archaic).

FRESH SOURCE CHECKS THIS TURN
- JSA, Hakurei first match (shogi.or.jp/match/hakurei/1/index.html): 2021, 西山朋佳 won four games straight against 渡部愛 (4–0). This confirms the 白玲 claim that the first match ended 4–0.
- Daijisen 白玲戦 (kotobank …-3258841):
  - founded 2020;
  - holder vs. the 女流順位戦 winner in a best-of-seven;
  - five or more terms in total gives クイーン白玲 and the right to join the Free Class.
  All confirmed.
- KNM 2015 Rinpa page:
  - the name is modern (it did not exist in the Edo period);
  - the lineage is influence and admiration, not teacher to pupil;
  - Kōrin's later Wind God and Thunder God screens are named.
  All confirmed. The page also says Rinpa spans many genres, with the calligrapher Kōetsu as a founder (see O2).
- Kotobank 琢磨: Daijisen covers polishing gems, then learning and arts, plus 切磋琢磨. Nikkoku explains 琢 as striking with a chisel and 磨 as rubbing with sand or stone. Both confirmed for 琢.md and 琢磨.md. Nikkoku's literal gem/stone sense supports the literal example in 琢磨.

CARRIED FORWARD FROM MY EARLIER NONQUALIFYING TURN (not re-read or re-fetched now)
- JSA Hakurei top page: challenger structure (A級 winner, playoff on ties).
- Kotobank 琉球, World Encyclopedia section only: the three 14th-century states, 中山, Ming tribute, 1609 Satsuma and 1879. The Daijisen and Nikkoku sections of that page were never reached; I accept them as recorded in 04.
- TNM Ryukyu page: the kingdom included the Amami Islands.
- e-Museum 100321: Kōrin's copy of Sōtatsu's screens, with Hōitsu's silver-ground reverse.
- Issue 60 comment 7058679348 point 4: the format contract.
- Read-only git checks:
  - All 31 link targets exist at the parent, including 瑠璃, 磨く, 料理, 地球, 列島, 諸島, 将棋, 名人, 女王, 優勝, 鍛錬, 練習, 上達, words/派 and kanji 瑠 伶 鈴 硫 豚 逐 塚 彫 研 琴 令 冷 玉 林 森 流 理.
  - Unlinked mentions (沖縄, 切磋琢磨, 研磨, 玲瓏, 彫琢, 光琳派, 琉球料理, リンパ) have no candidate articles.
  - The 12 article blobs match the 01 bindings. 派 and 白 are stored with CRLF and match after LF normalization.
- Accepted as recorded, never fetched: Kanjipedia 玲, 琉, 琢 and 琳; Daijisen 琢 (kanji item), 玲玲, 彫琢, 琳派 and 光琳派; the J-STAGE Takasu PDF; KANJIDIC2 stroke counts and readings.

PER-PATH VERDICTS (correctness / scoped coverage)
1. kanji/玲.md — CLEAN / CLEAN.
   - レイ only, tied to 白玲 (2859219 s1).
   - The 玲瓏 gloss matches 1757820.
   - 玲玲 is correctly called archaic and kept out of practice.
   - Lookalike notes are accurate: 伶 is also レイ; 鈴 has 金; 冷 has 冫.
2. kanji/琉.md — CLEAN / CLEAN.
   - リュウ is practiced; ル is recognition-only.
   - "JMdict lists 琉璃 only as a rarely used spelling of 瑠璃" is exact (packet 02:309-310).
   - 琉金 りゅうきん is verified.
   - 流 and 硫 are correctly noted as also リュウ.
3. kanji/琢.md — CLEAN / CLEAN.
   - タク is practiced; みが.く is recognition-only.
   - 琢く is correctly given as a rarely used form of 磨く (02:164-165).
   - The chisel explanation matches Daijisen (as recorded) and Nikkoku (fresh).
   - The 切磋琢磨 example and translation are natural and correct.
   - The right-side comparisons with 豚, 逐 and 塚 are accurate.
4. kanji/琳.md — CLEAN / CLEAN.
   - リン only.
   - The derivation from 光琳 matches KNM (fresh).
   - 光琳派 こうりんは is confirmed by JMdict (03:183-186) and the recorded heading.
   - The 琴 description is accurate.
5. words/白玲.md — CLEAN / CLEAN.
   - Matches JMdict 2859219 (shogi, female title).
   - Founding year, best-of-seven, the 4–0 first match and the Queen/Free Class rule are all freshly confirmed.
   - Both examples are natural, with correct kana (よんしょう, さんき) and correct translations.
   - The point-4 shape is complete.
6. words/琉球.md — CLEAN / CLEAN.
   - The split リュウ+キュウ, spec1 and the 沖縄 xref match 2731460.
   - The scope variation and the history (1609, 1872, 1879, 2000) are consistent with the recorded headings and with the evidence I carried forward.
   - The examples are natural and correctly translated.
7. words/琢磨.md — CLEAN / CLEAN.
   - Noun, suru-verb and transitive match 1845870.
   - Literal-then-figurative order matches Daijisen and Nikkoku (fresh).
   - 技を琢磨した is natural.
8. words/琳派.md — CLEAN / CLEAN.
   - Matches 2736060 (abbreviation; xref 光琳派).
   - The ぱ/は contrast and the リンパ warning are correct.
   - The KNM paraphrase is accurate and brief (fresh).
   - The examples are correct.
9. kanji/派.md — CLEAN / CLEAN for the changed reading row and the metadata entry 2736060 (diff lines 30 and 48). See O1.
10. kanji/球.md — CLEAN / CLEAN. The 琉球 row and entry 2731460 are correct.
11. kanji/白.md — CLEAN / CLEAN. 白玲 is placed correctly under ハク, and the 2859219 metadata line is correct.
12. kanji/磨.md — CLEAN / CLEAN. 琢磨 たくま is placed correctly under マ, with entry 1845870.

OPTIONAL (low, non-blocking)
- O1 — kanji/派.md, Notes (立派 bullet, about line 41).
  - Issue: the new 琳派 row shows ハ read as ぱ after ん, but the card only explains ぱ after っ.
  - Remedy: add "also ぱ after ん, as in 琳派 りんぱ".
  - Confidence: medium. The 琳派 article already covers this.
- O2 — words/琳派.md, Meaning line.
  - Issue: "school of Japanese painting from the Edo period" is narrower than the sources. JMdict says 17th to early 20th century; KNM (fresh) describes the aesthetic across genres, including Kōetsu's calligraphy, lacquer and ceramics.
  - Remedy: "a decorative school, chiefly painting, that arose in the Edo period".
  - Confidence: medium. This is not an error; the line is consistent with JMdict's "of painting".
- O3 — words/白玲.md, Distinctive meaning.
  - Issue: the challenger is specifically the A級 winner of the 女流順位戦 (playoff on ties). This is a simplification only, based on carried-forward JSA evidence.

LIMITS
- Not inspected: renders, quiz and typing trials (08, 09, 18, 20), diagnostics and gates (10-16, 19, 21), and option ambiguity in both directions. Those are other facets.
- The Kanjipedia pages and the Daijisen and Nikkoku sections of 琉球 were not fetched.
- The untagged-word justification for 白玲 and 琳派 is outside the sample.
- I made no edits and read no writer rationale or other reviews.