Snapshot: 1ee4cb8f02d0a81a61c4ca0b786a6d96457d45e1

B233 R1: independent read-only review of correctness and scoped coverage (base fa9043600f38145b32d425f23fe720a052e24d87)
Reviewer model: Claude Opus 5.5 (claude-opus-5.5)

VERDICTS (correctness / scoped coverage)
1. kanji/袈.md: CLEAN / CLEAN
2. kanji/裟.md: CLEAN / CLEAN
3. kanji/詢.md: CLEAN / CLEAN
4. kanji/誼.md: CLEAN / CLEAN
5. words/袈裟.md: CLEAN / CLEAN
6. words/大袈裟.md: NEEDS FIX (low) / NEEDS FIX (low)
7. words/友誼.md: CLEAN / CLEAN
8. words/諮詢.md: CLEAN / CLEAN
9. kanji/友.md (retained diff): CLEAN / CLEAN
10. kanji/大.md (retained diff): CLEAN / CLEAN
11. kanji/諮.md (retained diff): CLEAN / CLEAN
Held row 諄 (deferredWindowRows): the deferral is sound. One supporting premise is UNVERIFIED (see L4).

ACTIONABLE FINDINGS
F1. Low. words/大袈裟.md frontmatter `type: wago`.
- Impact: This contradicts the article's own statement "This is a mixed native-plus-on reading" and its `mixed-reading` tag. おお is native, but げさ is the on transcription 袈裟, so 大袈裟 is a hybrid (yutō) word, not pure wago. A learner or filter that uses `type` would misclassify it.
- Evidence: Kanjipedia reading おおゲサ marks ゲサ as on in katakana. The article's How-the-kanji-combine section says the same.
- Remedy: Use the project's hybrid or mixed type value if the schema has one. If `type` is binary by convention and mixed words are carried by the tag, record that convention and keep the value.
- Confidence: medium. I could not see the schema enum.

F2. Low, coverage. words/大袈裟.md, Meaning and Distinctive meaning: "JMdict lists two spellings ... and marks both as common" and "write げさ in kanji too: 大袈裟, not 大げさ."
- Impact: Both statements are true, but the card never tells the learner that 大げさ is the normal print and newspaper spelling. 袈 and 裟 are grade-9 (jinmeiyō, not jōyō) kanji. In JMdict, 大げさ carries ichi1, news1 and nf20, but 大袈裟 carries only spec1. Outside the exercise, "not 大げさ" can be read as saying 大げさ is wrong.
- Evidence: 05-relevant-families-01.xml, ent_seq 1588890 ke_pri, and 04-declarations frozenRaw grade "9".
- Remedy: Add one clause, for example: "大げさ is the usual spelling in newspapers and everyday print, because 袈 and 裟 are outside the jōyō list. The exercise asks for 大袈裟 so that you practise the kanji." Change "not 大げさ" to "rather than 大げさ".
- Confidence: high on the data. The wording is my suggestion.

No other actionable findings.

CHECKED AND CONFIRMED (summary)
- Reading allocation. 袈裟 is ケ+サ. 大袈裟 is おお (kun) plus ゲ+サ, with け voiced to げ. This is stated on 袈, in 大袈裟 and in the 大 line, and Kanjipedia おおゲサ confirms it. 友誼 is ユウ+ギ. 諮詢 is シ+ジュン. The 大 line "大 is おお here, with the on readings of 袈裟" is correct. Mentioning the voicing there is optional.
- JMdict common claims: 大げさ and 大袈裟 are both common, so that claim is correct. 友誼 has only news2 and nf42, so it is not common, and 友情 and 友好 are ichi1, so those claims are correct. 諮問 is news1 and 諮詢 is untagged, so that claim is correct. 袈裟 has news2 and nf33, and no article claims it is common.
- Alternate spellings: 咨詢 is in JMdict 1312680, Daijisen's heading 諮×詢／×咨×詢 and Kanjipedia's matched "咨詢", so it is correct. よしみ is spelled 誼, 誼み, 好 and 好み in JMdict 1608940, and Daijisen's heading is 【▽好み／×誼み】. The claim that よしみ is also spelled 好み is correct. JMdict marks よしみ "usually written in kana", which is correct, and the decision not to select よしみ follows from that.
- Meiji constitution: Daijisen 諮詢機関 matched 明治憲法下 and 枢密院, which supports the second example. Its phrase 天皇の諮詢に応えて also follows the wording of Article 56 of the Meiji constitution: 天皇ノ諮詢ニ応ヘ. The detail "could not propose measures themselves" is not in the matched terms; see L2.
- Sound elements: Kanjipedia (Shinjigen) and 字通 agree on 加, 沙, 旬 and 宜 (音符加, 音符沙, 音符旬 and ＝宜, and 声符は加/沙/旬/宜). Sanskrit kaṣāya, "reddish brown", is supported by Daijisen's matched 音写 and 赤褐色の意 and by 字通's 赤褐色 and 法衣.
- Look-alikes are structurally correct: 架 and 賀 (木 or 貝 under 加), 袋 and 裂 (代 or 列 over 衣), 殉 (歹 beside 旬), 詞 (言 beside 司), and 宣 (亘 under 宀, against 宜's 且).
- Source-only rows agree with frozenRaw and publisher evidence: 袈 カ, 裟 シャ, 詢 シュン, はか.る and まこと (Daijisen gives まこと as a 名のり), and 誼 よい (Kanjipedia gives よ.い).
- Why 詢 has no reading question: collisionReadingProvenance shows that とう is a kun reading of 詢 in Kanjipedia, Daijisen and 字通 but not in KANJIDIC2. A ジュン prompt drew とう as a wrong option in 128 of 128 draws across 36 cards that declare トウ. The card's note states this accurately, and it uses "can include", which understates it. 詢's reading ジュン is still taught through the 諮詢 card. The withholding is justified.
- Examples and translations: all eight Japanese examples are grammatical and natural, their kana lines match, and the translations are faithful. 友誼に厚い is supported by Daijisen's matched "に厚い". 袈裟をかける is natural.
- Homophones: 袈裟/今朝 (1579100) and 友誼/遊戯 (1542190) are correctly identified.
- 坊主憎けりゃ袈裟まで憎い (1519090) is glossed correctly.
- Retained diffs: 友, 大 and 諮 each add one correct line and an entry ID (1605650, 1588890 or 1312680) to their metadata. They change nothing else.

OPTIONAL SUGGESTIONS (not required)
S1. 諮詢.md: add a register sentence, for example "Today 諮問 is the usual word; 諮詢 is formal and appears mostly in historical, Meiji-constitution contexts." The Synonyms section already notes that only 諮問 is common. The modern first example, with a minister consulting a committee, is grammatical, but it may suggest current everyday administrative use.
S2. 詢.md readings table: add a source-only row for と.う (Kanjipedia 詢う, Daijisen [訓]とう, 字通). It currently appears only in prose and the Notes, while はか.る and まこと get rows.
S3. 袈裟.md: JMdict's second sense (1249270) is the way of wearing something, "draped over one shoulder", not the sword cut. The article's sword-cut sense is attributed to Daijisen, which is fine, but a learner checking JMdict will see a different second sense. Optional clarification.
S4. Quiz exclusions. I could not check them against deck titles, so this is a check to run, not a finding. Check whether 装 ("attire") should join 袈 and 裟's exclusions, by the same garment logic that excluded 服. The evidence shows 装 was replaced as a drafted distractor for 袈. For 誼, check 絆, 縁 and 仲, whose titles may overlap "close ties". Daijisen's sense 2 for よしみ is 縁故.
S5. 友.md metadata reads "entries 1605650". It is a single entry, so "entry" would be correct. Cosmetic.
S6. 誼.md: JMdict 1608940 also allows the standalone reading ぎ for 誼. This is optional and not needed for the card.

UNVERIFIED POINTS AND LIMITS
L1. "字通 lists カ" for 袈 (袈.md and declarations): the packet's 字通 fields show only 字訓 and 古辞書の訓. The 和名抄 citation "加沙二音" is prose and is not a カ reading field. KANJIDIC2 カ is confirmed.
L2. These claims appear in the articles but not in the matched terms of the publisher evidence:
- Daijisen 諮詢機関: the body "could not propose measures itself".
- Daijisen 大袈裟: the second noun sense, a large sword cut, and whether its note that the word is also read おおけさ applies only to the noun senses. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Daijisen giving 大仰 as a synonym. Kanjipedia's 大仰 is confirmed.
- Kanjipedia 諮詢: "general sense of consulting or asking someone". Only 他の機関の意見を求め was matched.
- 誼's 宐 variant wording. Only the marker ＝宜 was captured.
- 袈裟's second sense in Daijisen, 袈裟懸け as a sword cut.
These are plausible and consistent with what I know of the sources, but I could not confirm them from the packet.
L3. I used the publisher notes and captures in 06-publisher-evidence.json and the pinned JMdict extract. I did not inspect live Daijisen, Kanjipedia, 字通 or KANJIDIC2 pages.
L4. 諄 deferral: the entry-tag reasoning matches the stated JMdict facts: 諄い is a rarely used kanji form and usually written in kana, and 諄々 is untagged. The premise "frozen on: シュン" (KANJIDIC2 lacks ジュン) is not shown in the packet, because frozenRaw covers only the four members. I could not verify it. The deferral would stand anyway on the rare-form and kana grounds.
L5. I did not see the schema or enum for `type`, the deck-wide kanji titles used for exclusions, or the quiz engine. F1 and S4 are qualified accordingly.

MATERIAL READ (in the packet, in place, one call at a time): shared-read-list.json, then 01-snapshot.json, 02-articles-01.txt, 02-articles-02.txt, 02-articles-03.txt, 02-articles-04.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01.xml and 06-publisher-evidence.json, all in full. 06 needed a full-file read because of its size. I had no access denials. I did not open the optional family-index, families-*.xml, preselection, 07-strokes or word-donor-screen files. I used no Git, checkout, caches, other agents, other reports, edits, commands or publication.