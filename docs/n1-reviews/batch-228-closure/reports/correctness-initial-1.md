B228 R1 independent correctness and scoped-coverage review
Candidate 70bf8e161a9f0e37cb444b3ff32950fefe55e9bd, base 7db53a24dc9c4f243af9ab7f7a32b38c02bfcff4. Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

RESULT: No actionable findings. All 13 paths are CLEAN for correctness and CLEAN for scoped coverage. There are optional suggestions below, plus a few sub-claims that I could not check against live sources, listed under Limits.

VERDICTS (correctness / scoped coverage)
- kanji/肇.md: CLEAN / CLEAN
- kanji/胤.md: CLEAN / CLEAN. One sub-claim is unchecked (see Limits).
- kanji/脩.md: CLEAN / CLEAN
- kanji/脹.md: CLEAN / CLEAN. Two attributions are unchecked (see Limits).
- words/肇国.md: CLEAN / CLEAN
- words/落胤.md: CLEAN / CLEAN
- words/束脩.md: CLEAN / CLEAN
- words/膨張.md: CLEAN / CLEAN
- kanji/国.md (retained): CLEAN / CLEAN
- kanji/張.md (retained): CLEAN / CLEAN
- kanji/束.md (retained): CLEAN / CLEAN
- kanji/膨.md (retained): CLEAN / CLEAN
- kanji/落.md (retained): CLEAN / CLEAN

WHAT I CHECKED
- Front matter against the frozen KANJIDIC2 data in 04: strokes 14/9/11/12, radicals 聿129 and 肉130, on and kun lists, and phonetics 肁/攸/長. All match.
- Selected readings: each kanji has one selected on reading (チョウ/イン/シュウ/チョウ), the kun lists are empty, and the reading keys match the declarations.
  - 肇: ジョウ and トウ are correctly marked source-only. Kanjipedia gives only チョウ, and the Daijisen heading is ちょう only.
  - 肇: the claim that JMdict has no 肇める spelling holds. Entry 1307550 lists only 始める and 創める.
  - 脩: the ほじし claim holds. Entry 2847680 lists ほしし and ほじし under 脯, 干肉 and 乾肉, marked archaic.
  - 脩: the claim that 脩竹 uses the on reading holds (entry 1881900, しゅうちく, "tall bamboo").
  - 脹: entries 1328910, 1519990 and 1602550 all list 脹れる or 脹らむ as rarely used kanji forms, which matches the card. The point that 脹れる can be read はれる or ふくれる is correct and useful.
  - 胤: the たね row is correctly source-only. JMdict 1170130 lists 胤 (たね) as issue, offspring, paternal blood, and 種 sense 3 cross-references 胤 as "paternal blood; lineage". The rendaku in 落とし胤 (おとしだね) is correct.
- Word entries against JMdict:
  - 肇国 1476420 is a noun only. 建国 1257380 takes する and has news1/nf11 tags; 肇国 has no frequency tags. Both claims are correct.
  - 彫刻 is the homophone of 肇国. The typing hint for it is correct.
  - 落胤 1775640, 落とし胤 1775650 (four spellings), 後胤 1269460 and 烙印 1568990 match the card.
  - 嫡子 1422910 means "heir" and "legitimate child", which matches.
  - 束脩 1404530: sense 1 is entrance fee or present to a teacher. Sense 2 is archaic, "gift of dried meat from a new vassal or pupil". The card's line "JMdict keeps that original gift as a second, archaic sense" is accurate. JMdict marks the 束修 spelling as irregular kanji usage, which matches.
  - 膨張 1520010: n, vs, vi. ichi1/news1/nf12 are on 膨張 only, and 膨脹 has no tags. The claims "takes no object" and "JMdict marks only 膨張 as common" are both correct. 傍聴 and 防潮 are correctly given as homophones.
  - 入学金, 月謝, 収縮, 縮小 and 拡張 (拡張 is transitive, which supports the "done on purpose" contrast) all match.
- Origin claims:
  - 肇: I checked the live Kanjipedia page against the card. Its Shinjigen account classifies 肇 as a compound of meaning and sound: a halberd (戈), a tool for clearing land that was later replaced by 攴, with 肁 (テウ, "beginning") supplying sound and sense; the sense of beginning to write extends to "begin" and "beginning". [Publisher text paraphrased for redistribution; the reviewer's original report quoted the account in full.] This matches the card's account (halberd for clearing land, replaced by 攴, beginning to write, extended to "begin"). The card's own breakdown "戸 above 聿" is correct structurally. 字通 calls the character 会意 (marker in 06), which also matches the card.
  - 胤: I checked 字通 on live Kotobank. It quotes 説文 (肉, 八, 幺) and then argues that the character should not be split that way and is probably a single whole-picture character. [Publisher text paraphrased for redistribution.] That confirms the card's statement that 字通 rejects the split and reads the character as a single picture.
  - 脩 and 脹: the 06 markers are 音符攸 and 音符長, and 字通 says 形声, 声符は攸 and 声符は長. Both are consistent with the cards' sound-and-meaning accounts. Historical kana シウ is confirmed by the Daijisen heading 〔‐シウ〕.
  - 脹 removal from Joyo in 2010: Daijisen's text includes 「常用漢字表から削除」, and the 字通 heading reads 人名用漢字. Both parts of the card's claim are true.
- Kanjipedia 束脩 (live): sense ① is a bundle of dried meat; sense ② is the thank-you gift or present brought when entering a teacher's school. [Publisher text paraphrased for redistribution.] The card's "sense ②" citation is correct. Daijisen's 束脩 entry includes 干し肉 and 入門, consistent with the card's history.
- Daijisen 肇国: there are two headings, ちょう‐こく and はつ‐くに【初国／×肇国】 (出雲国風土記). That supports the card's line "in classical texts … はつくに; read ちょうこく in modern prose".
- Example sentences and translations: all eight Japanese sentences are natural and grammatical. The kana glosses are correct, including 都 みやこ, 師匠 ししょう and 郊外 こうがい. The English translations are faithful.
- Register: 肇国 and 束脩 are labelled formal and old-fashioned, and 落胤 is labelled as belonging to history and storytelling. These labels are appropriate.
- Retained diff (03): only additive lines touching 肇国, 膨張, 束脩 and 落胤, plus the reading-allocation sentences and the metadata entry IDs (1476420, 1520010, 1404530, 1775640). These are correct. All nine required reciprocal pairs in 04 are present in both directions.
- Distractors and their labels (04) are visually plausible and not synonyms. The structural notes are correct: 幽 has two 幺, 建 contains 聿, and 修 has 彡 where 脩 has 月.

SCOPED COVERAGE
Each kanji card gives a learner what is needed to use it: the meaning, the selected reading with one supported word, source-only readings with an everyday replacement word, look-alike and confusable warnings (肇/建国, 脩/修, 脹/膨張 spelling, 胤/種), and a typing hint on each word card. The word cards give meaning, register, two examples, the kanji-to-reading split, near synonyms and homophone traps. I found no gap that would block correct use.

OPTIONAL SUGGESTIONS (not defects)
1. 落胤.md Meaning, and 胤.md Meaning and origin: the card says "a woman who is not his wife", while the source says 正妻以外の女性. Consider "a woman other than his lawful (principal) wife", which is more precise for premodern households with concubines. Confidence that this would be an improvement: medium.
2. 落胤.md Synonyms: 嫡子 is glossed "a child born in marriage". The historical sense is "the child of the principal wife; legitimate heir", so "legitimate child" (JMdict's wording) is safer.
3. 肇国.md Meaning: consider one clause noting that modern readers mostly meet 肇国 and 肇国の精神 in prewar and wartime state-ideology writing about Japan's founding. This is my own knowledge; the packet has no source for it.
4. 張.md Notes, first bullet ("the other kanji in 主張 … 拡張"): it does not name 膨 for 膨張, unlike the updated bullet in 膨.md. Adding it would keep the two cards symmetrical. The reading paragraph does already name 膨.
5. 国.md, 束.md and 落.md list the rare N1 words 肇国, 束脩 and 落胤 under "Common words". If the template allows, a "Related words" label would avoid implying that these words are common. This seems to be existing practice, since 帝国 and 落胤 follow the same pattern.

LIMITS
- Read in full, in order: shared-read-list.json and all 11 files listed in it (01; 02-01 to 02-05; 03; 04; 05-01, 05-02; 06).
- Live pages checked: Kanjipedia 肇 (0004824500), Kotobank 胤 (Daijisen, 日国精選, 字通), and Kanjipedia 束脩 (0004334600).
- Kanjipedia 胤 (0000283300) returned HTTP 500 twice, so I did not verify these 胤 sub-claims live:
  - the card's wording of the Shinjigen account (肉 + 八 + 幺 "continue"). Only the marker 幺 in 06 supports it.
  - "Kanjipedia also gives the sense 'carry on the line'".
- Taken from publisher notes and matched terms in 06 only, not from live entries:
  - Daijisen: 肇 name reading はじめ; 肇国の精神; 脹 removal.
  - 字通: 脹 "長 carries a sense of stretching large"; 脩 and 修 used interchangeably.
  - Kanjipedia: the 脩 書きかえ note; 脹 ふくよか and 脹よかな顔.
  - The "added to name kanji" part of the 脹 claim is attributed to Daijisen. 06 shows only 「常用漢字表から削除」 from Daijisen; the jinmeiyō status comes from the 字通 heading.
- Not reviewed: stroke JSON, manifest, batch-228 source and selection JSON, and the full index or donor evidence, since they were outside the 13-path scope. I did not judge frequency or allocation from whether an entry is present.
- Nothing was edited, published or delegated. No Git or other commands were run.