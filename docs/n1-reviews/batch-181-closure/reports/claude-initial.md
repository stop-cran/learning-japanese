**Snapshot:** bfc689002e636a601ed0483628f7c7509c2de1d5 (committed packet; no uncommitted changes known).

**Scope:** Correctness and scoped coverage only. Comprehensibility and consistency/quiz safety were not reviewed. Reviewer: Claude Sonnet 5.5 (claude-sonnet-5.5), single blind pass.
- Read in full: the 25 shared samples, changed-1/2, reused-1..4, families-1..8, primary-1/2, external, format, rubric, b181-word-reading-proof, quiz-readingDispositions/supportMappings/supplementaryMappings, labels-1/2 and gate-grammar.
- The quiz files were used only as allocation evidence, not for safety.
- Not read: comparison-*, gate-word_quiz-*, meaning-*, sources-*, inventory.json, the b17x/b181 port files.
- The viewer gave no line numbers, so citations are by section and quoted passage.

**Verdicts** (correctness / scoped coverage; comprehensibility not reviewed)
- Kanji 爽, 牲, 犠, 猛, 猟, 猶, 獄: CLEAN / CLEAN.
- 狩: CLEAN / CLEAN. か.る, か.り and -が.り readings and allocation are correct (see Optional 1).
- 獲: NEEDS FIX / CLEAN (Finding 2).
- 珠: NEEDS FIX / CLEAN (Finding 1; also Finding 3).
- Words 地獄, 潮干狩り, 爽快, 犠牲, 狩場, 狩猟, 猛暑, 猛烈, 猟師, 猶予, 獲得, 獲物, 珠算: CLEAN / CLEAN.
  - 珠算 たまざん is confirmed in JMdict 1328790.
  - 猶予's claim that 予 has a hesitation sense rests on the author's Kanjipedia observation, not on my own check.
- 真珠: UNVERIFIED (only the "voiced じゅ" characterization; reading, sense and examples are fine) / CLEAN.
- 監獄: CLEAN / UNVERIFIED (register, Finding 4).
- Changed/reused: 予 (A3 claim author-sourced only), 地, 場, 尚, 師, 干, 得, 快, 暑, 潮, 烈, 物, 監, 盤, 真, 算, さわやか, 得る, 漁師, 玉, 算盤 are CLEAN for the changed passages.
  - Unchanged historical claims in reused articles are not certified.

**Findings**
1. **Minor, correctness (restricted sense).** kanji/珠.md, `## Common words`, third bullet: "[珠](../words/玉.md) たま — ball; jewel; coin suffix".
   - This copies the 玉 article title.
   - It contradicts the card's own Notes ("does not permit replacing … a sports ball or a coin with 珠") and words/玉.md ("珠 is another spelling associated with gems and beads").
   - JMdict 1240530 marks 珠 only through "esp. 玉, 珠" on sense 8 (abacus bead) and sense 10 (gem/pearl).
   - The Readings row's "abacus beads" is also not taught by 玉.md, which cites senses 1, 10 and 16.
   - Remedy: "珠 たま — gem; bead (rare spelling of 玉)".
   - Confidence: high.
2. **Minor, correctness (restricted sense).** kanji/獲.md, the え.る Readings row and the Common-words bullet "獲る える — obtain; gain".
   - The gloss is unqualified.
   - JMdict 1588760 sense 1 says "獲る esp. refers to catching wild game, etc."
   - words/得る.md says "particularly for catching game", and its own examples keep 得る.
   - Remedy: "(spelling of 得る, esp. catching game/prizes)".
   - Confidence: high.
3. **Low, unresolved formation claim.** words/真珠.md ("珠's シュ appears voiced as じゅ here") and kanji/珠.md Notes bullet 1.
   - No source in the packet establishes voicing as the mechanism.
   - external.txt itself says to "qualify voicing instead of guessing".
   - quiz-readingDispositions anchors the selected on-reading シュ only to 真珠.md, where the sound is じゅ.
   - 珠算 gives the exact unvoiced match.
   - Remedy: state "じゅ in 真珠, しゅ in 珠算" without a mechanism, or cite a source.
   - Confidence: low to moderate.
4. **Low, unresolved coverage.** words/監獄.md, Synonyms: "刑務所 is another important word for a prison".
   - It gives no currency or register note.
   - 監獄 is, as I recall, the older official term, but I could not verify this; JMdict 1213620 has no register tag.
   - Both examples use 昔, which is consistent with it.
   - Remedy: state which term is current, if Daijisen or Kanjipedia confirms.

**Optional**
1. 狩 か.る:
   - The Typical-words cell shows only 狩り場.
   - The verb appears as the phrase 獣を狩る and its conjugations, with no full example sentence.
   - JMdict 狩る (1328740) carries no priority tags.
   - Reading, allocation and transitive godan grammar are correct. One example sentence would help.
2. 猛烈 sense 2 (colloquial "very"), 猶予 senses 2–3 and 犠牲 sense 2 (victim) have no examples. 地獄 sense 4 (geothermal places) and 狩's "viewing" use are also unexemplified.
3. kanji/猛.md could mention JMdict 2081490, where 猛 (もう) is a prefix meaning "extreme/severe".
4. kanji/暑.md labels ショ "source-only" although it is Joyo-standard and now has a linked word.
5. words/爽快.md: "does not merely mean that something was newly made" is unexplained (a comprehensibility matter).

**Limits**
- No native-speaker or device verification.
- Two web fetches (Kanjipedia 珠 and ja.wiktionary 珠) were denied.
  - All Kanjipedia/Daijisen claims therefore rest on the author's observations in external.txt.
  - JMdict checks use only the supplied pinned files.
- Example naturalness is my own judgment, not corpus-checked.
- A few of my reads were issued in pairs despite the one-call-per-response instruction. This did not change any content.
