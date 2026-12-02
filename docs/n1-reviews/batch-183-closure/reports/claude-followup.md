**Snapshot:** B183 `83821d0894bc2c55948399dd78382e5916467769`, confirmed against `7494731a691542437e17377886a93fb8e5a0c984`. Read-only; no edits or commands. Reviewer: Claude Sonnet 5.5, original reviewer.

**Scope:** Correctness and scoped coverage only. I read all six common files and re-read format.txt. Quiz safety, consistency and comprehensibility were not reviewed. No native or device acceptance is claimed.

**Verdicts**
- **Correctness: CLEAN** for all 10 kanji cards, all 18 words, and the changed and reused articles (子, 焦, ガラス, 眼鏡, 硝煙, 皇子 and 眼 checked in this pass).
- **Scoped coverage: CLEAN.** The revision adds no gaps, and the one-example 眼 article meets format.txt, which sets no minimum.
- **Caveat:** The verdicts for 眼, 眉 and 瞭 rest on the supplied author clauses, not on fresh fetches by me.

**Findings:** None demonstrated or newly introduced. I checked every changed passage:
- **子, ガラス, 硝:**
  - Added passages: the 子 card paragraph, the ガラス line and the 硝 note about 硝子 as しょうし.
  - Source: JMdict 2855337 (硝子, しょうし, "glass", xref ガラス).
  - Check: 子 = シ in しょうし is consistent. ガラス (1040380) is still correctly a whole-word reading, and no on-reading split is claimed.
  - The metadata entries now include 2855337.
- **皇子:** "In historical writing" is gone. 1693760 has the 皇子 spelling with みこ in sense 2, "child of an emperor", unrestricted (sense 1 is restricted to 御子 and み子). The remaining wording is accurate.
- **眼:** The free-use まなこ sentence is removed. The remaining 寝ぼけ眼 (ねぼけまなこ) matches JMdict 1642800 ("sleepy eyes; drowsy look") and the Kanjipedia clause 「寝ぼけ―で歩くな」 under 眼 (まなこ). The prose now says "The example", singular.
- **硝煙:** "Keep the long しょう before えん; do not shorten it to しょえん" is correct for しょうえん.
- **焦:** 点 in 焦点 and 眉 in 焦眉 (1656690) are correctly named. 焦がす and 焦げる contain only 焦.
- **睦 and 瞭:** Only wording changed. The "below" mistake is fixed.

**Reconciliation of my earlier items**
- **F1, free-use まなこ example: resolved.** The residual is that standalone 眼 = まなこ rests only on 2662230 sense 1. The article does not claim free use.
- **F2, 眉間 びかん: resolved.** The supplied clause 「参考「ビカン」とも読む。」 matches the card's wording. The card text is unchanged. JMdict 1486290 still lists only みけん.
- **F3, 瞭らか あき-らか: resolved.** The supplied clause "△瞭らか／あき－らか" supports the あき-らか division. The card now links the lexical entry. The clause does not itself explain △. I take it as outside-table, which agrees with the ledger and the frozen KANJIDIC2 あきらか. Low risk.
- **"Source-only below": resolved** in 睦 and 瞭.
- **開眼 sense-2 wording: optional, unchanged.** JMdict sense 2 reads "reaching one's peak", while the article says "grasp the essence".
- **Omitted archaic 眼 senses: optional, unchanged.** The article's wording is not wrong.
- **子 card ジ note: optional, unchanged.** The 皇 card and 皇子 article state that 子 is じ.
- **眼 kanji mnemonic: withdrawn.** On re-reading, comparing the different left sides with the "similar right sides" note is coherent, and it parallels the 瞭 card.

**Optional:** The three unchanged optional items above only.

**Limits**
- **Supplied evidence:** The three Kanjipedia clauses come from the supplied author-fetch record, with its timestamp and SHA-256. I did not fetch them myself.
- **Recognition readings:** These are still the ledger's paraphrase, not fresh verification.
  - 皇 きみ/すめらぎ
  - 盲 ボウ/くらい
  - 眉 ふち/としより
  - 矯 いつわる
  - 睦 モク. The frozen KANJIDIC2 array supports this one.
  - 盟 ちかう, which JMdict 1381210 independently supports.
- **Daijisen claims:** 開眼, 焦眉の問題 and 親睦会 are still ledger paraphrase. They are non-consequential for readings.
- **Not checked:** Strokes were checked only against the frozen KANJIDIC2 metadata. Neither the KanjiVG files nor the quiz and gate files were re-checked. Neither the packet nor the diffs give line numbers, so I cite by file, section and diff hunk.
