**Snapshot:** 7494731a691542437e17377886a93fb8e5a0c984. Read-only; no changes made. Reviewer: Claude Sonnet 5.5, with no ranking or native/device verification claimed.

**Scope:** Correctness and scoped coverage only. Reviewed 10 kanji cards, 18 words, 24 changed/reused articles, primary and families 1–8, sources-members/sources, external, and quiz-readingDispositions. Quiz safety, consistency and comprehensibility were not reviewed.

**Verdicts** (correctness / scoped coverage)
- Kanji 癒 皇 盟 盲 眼 睦 矯 硝: CLEAN / CLEAN.
  - Their reading arrays, strokes, radicals and grades match the frozen KANJIDIC2 metadata.
  - Kun and okurigana rows match JMdict: 癒える 1538740, 癒す/癒やす 1538750, 矯める 1237770, 睦ぶ/睦む 2039520/2039530, 睦まじい 1521880, 誓う/盟う 1381210, めくら 1584760 (sensitive in all senses).
- Kanji 眉: UNVERIFIED / CLEAN. See F2.
- Kanji 瞭: UNVERIFIED / CLEAN. See F3.
- Words 加盟 同盟 明瞭 治癒 焦眉 癒着 皇子 皇帝 盲導犬 盲点 眉 眼科 矯正 硝煙 硝酸 親睦 開眼: CLEAN / CLEAN.
  - They match the selected JMdict entries and senses, for example 1190580, 1599290, 1532620, 1316880, 1656690, 1538760 and 1280410.
  - 皇子 correctly selects おうじ 1280410. Its みこ remark matches 1693760 sense 2, which is unrestricted and covers the 皇子 spelling.
  - 開眼 かいげん (senses 1, 2, 4) matches 1202590: senses 1–2 are unrestricted ("esp. かいげん"), sense 3 is restricted to かいがん, and sense 4 to かいげん.
- Word 眼 (まなこ): UNVERIFIED / CLEAN. See F1.
- Changed/reused 24 articles: CLEAN. The 天皇 sound-change note, the 帝 みかど restriction, the 目/眼 spelling note, ガラス/硝子 (1040380, rare spelling) and 眼鏡 are consistent with JMdict.

**Findings** (no demonstrated defects)
- **F1 (low–medium, unresolved):**
  - Where: words-眼.md, Meaning, first example: 彼は眼を大きく見開いた。(かれは**まなこ**を…).
  - Claim and impact: it forces まなこ onto an ordinary "opened eyes wide" clause. JMdict 2662230 sense 1 only says "eye; eyeball", with no collocation support. The same string can be read め (1604890) or がん (2842931). It also sits against the article's own caution, "Recognize まなこ in its complete expressions rather than replacing every occurrence of 目".
  - Remedy: replace it with an attested まなこ collocation, or mark まなこ as literary here.
  - Confidence: medium.
- **F2 (low, unresolved):** kanji-眉.md Notes say "Kanjipedia also notes びかん" for 眉間. JMdict 1486290 lists only みけん, and the support is an author paraphrase in external.txt. I could not check it. Remedy: confirm it against the source page or drop the sentence.
- **F3 (low, unresolved):** kanji-瞭.md says Kanjipedia divides 瞭らか as あき-らか (瞭 writes あき). The frozen KANJIDIC2 あきらか row is confirmed, but the okurigana boundary rests only on a Kanjipedia citation in external.txt, with no JMdict match. The card discloses this itself.

**Optional**
- 開眼, example 2: "grasped the essence of acting" is closer to opening one's eyes to the truth (sense 1) than to "reaching one's peak" (sense 2). Consider "awakened to acting".
- 眼 (word), Distinctive meaning: it omits the archaic pupil and core/essence senses (2662230 senses 2 and 5).
- kanji-眼 mnemonic: it compares the left sides of 銀, 根 and 限 but never names the shared right-hand 艮, which the Notes call "similar right sides". This is not a factual error.
- kanji-子: the added 皇子 line has no note that 子 is じ. This mirrors the existing 王子 line, and the 皇 card and 皇子 article do state it.
- kanji-睦 and kanji-瞭: "Source-only below" appears in the Notes, but the rows are above.

**Limits**
- The viewer gave no line numbers, so I cite by file and section or quotation.
- Fetching public Kanjipedia pages was denied, so all Kanjipedia and Daijisen claims rest on external.txt and the sources ledger. This covers the outside-table readings: 皇 きみ/すめらぎ, 盲 ボウ/くらい, 眉 ふち/としより, 矯 いつわる and 睦 モク.
- Strokes were checked only against the frozen KANJIDIC2 metadata, not KanjiVG; sources-pin, strokeEvidence and the gate/labels files were not read.
