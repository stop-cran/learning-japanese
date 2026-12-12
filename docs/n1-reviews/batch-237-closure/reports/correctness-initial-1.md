Snapshot: 2cd5ba6373e4eeb83ff27cb14a1cd77578eaa492
Tree 80994157b6f4e86025d57f5ec211c75c59481fd7 · base 86a3ef21951c9f328b0e12f0c709a650251b3510 · Reviewer model: Claude Opus 5.5 (claude-opus-5.5) · Read-only. Nothing was edited, committed or published.

VERDICTS (correctness / scoped coverage)
kanji/颯.md: CLEAN / CLEAN
kanji/馨.md: CLEAN / CLEAN
kanji/駿.md: CLEAN / CLEAN
kanji/魁.md: CLEAN / CLEAN
kanji/麿.md: CLEAN / CLEAN
words/颯爽.md: CLEAN / CLEAN
words/馨香.md: NEEDS FIX (Low, conditional; F1) / CLEAN
words/優駿.md: CLEAN / CLEAN
words/首魁.md: CLEAN / CLEAN
words/麿.md: CLEAN / CLEAN
kanji/優.md, 呂.md, 爽.md, 首.md, 香.md, 麻.md (changed passages and direct interactions): each CLEAN / CLEAN

ACTIONABLE FINDING
F1. Low severity. Medium confidence, because I could not see the exercise engine.
Passage: words/馨香.md has frontmatter `reading: けいこう`, while the text says 馨香 is also read けいきょう. This touches the selection of 馨香 as 馨's support word.
Impact: JMdict 1873170 gives two equal readings, けいこう and けいきょう. Digital Daijisen and the Seisenban both head けいきょう as a cross-reference to けいこう (I checked this on live Kotobank). If the word card's reading and typing exercises accept only けいこう, a learner who answers with the valid けいきょう is marked wrong. The batch rejected 駿馬 (06 rejectedSupportCandidates) for exactly this reason: "a spelling with two valid readings while its reading and typing exercises accept one". The 馨香 selection therefore conflicts with the batch's own stated criterion.
Remedy (choose one):
(a) Confirm that the exercises accept alternate JMdict readings, or make them accept けいきょう. If they already do, also correct the 駿馬 rejection reason.
(b) Keep 馨香 because there is no better 馨 word (素馨 is usually written in kana, and 馨しい is a secondary spelling), and record that exception in the rejection rationale. Also state in the article that the card asks for けいこう.

CHECKS THAT PASSED (key items)
Quotations and attributions:
- 颯爽: Digital Daijisen's two examples (walking briskly, and a dashing figure) and Kanjipedia's example of a famous detective making a dashing entrance, with the headword restored correctly. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 菊池寛's 忠直卿行状記 (1918) quotation, and 秀れて as a search-only spelling (JMdict 1539080).
- 馨香 (opened live): Daijisen's example from Roka's 思出の記, saying that something lacked the strong fragrance a young man needs, matches. The Seisenban prints the whole sentence, about the air of the 育英学舎 school lacking that fragrance (思出の記, 1900‐01), and gives 菅家文草 (about 900) as its first citation. The article's claims hold: the Seisenban quotes the whole sentence, both dictionaries print 欠いで, the Seisenban cites 菅家文草 first, and it speaks of the air of 育英学舎. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 優駿 (opened live): the Seisenban's sentence from Kikuchi Kan's 話の屑籠 (June 1931), saying that a horse's foal turned out to be a fine racehorse, so its quality as a stud was recognised, is contiguous and verbatim, and the translation is faithful. The Daijisen book entry checks out: 宮本輝, book published 1986, 吉川英治文学賞, made into a film. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 首魁: Daijisen's example (the ringleader of a riot) and the Seisenban's 西洋事情 (1866‐70) line naming Admiral Coligny as the most famous leader of the Protestants, with a faithful translation. The Seisenban lists さきがけること first (越絶書). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 麿: Daijisen's example from the Tosa Diary, in which the speaker says he will compose a reply to this poem, with a correct translation and a correct gloss of 返し as 返し歌. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
JMdict tags (checked against 05 families): 颯と rarely used kanji form + usually kana; 英姿颯爽 archaic and yoji; 馨る and 馨り rarely used; 馨しい a secondary spelling in 1578885 and 2073750; 素馨 usually kana; 駿才 rarely used; 駿足 with stagk "swift horse"; 駿豆 and 駿河 historical; 東京優駿 glossed "Japan/Japanese Derby"; 魁 listed under 先駆け; 魁ける rarely used; 花魁 gikun and historical; 麿 sense 1 archaic, sense 3 a suffix for young men or pets. All match.
Readings: ソウ (颯), キョウ (馨), すぐ.れる (駿) and かしら (魁) are correctly marked source-only with accurate evidence limits. Selected readings are シュン (via 優駿) and まろ.
Why 颯, 馨 and 魁 have no reading question: the reasons the cards give match collisionReadingProvenance (ふく from 字鏡集 for 颯, か from 字鏡集 and name readings for 馨, and the 賄 カイ overlap, 17/128 vs 7/128, for 魁).
Etymology and sound elements: 立, 殸, 夋 and 鬼 agree with the publisher's Shinjigen markers. 字通 is accurately summarised, including the remark on the twelve 立 phonetics, 風聲なり, 香の遠く聞ゆるなり, 高大, 羹斗, and 人においては俊.
Kokuji: the account of 麿 as a kokuji (Kanjipedia, Daijisen, 字通), 丸 and まる and 森蘭丸, and the Seisenban's Genji, Konjaku, 日葡辞書 (1603–04) and Rodrigues notes are all faithful.
Stroke counts, radicals and look-alikes: 14, 20, 17, 14 and 18 strokes and the radical numbers match KANJIDIC2. All four look-alike sets are structurally sound.
Retained-kanji diffs: link-only additions, consistent with the new words. 香 now correctly states that キョウ applies only in けいきょう, and 香's metadata typo ("entries 1517760.") is fixed.

OPTIONAL SUGGESTIONS (not required)
S1. In 颯, 馨 and 魁, the Notes paragraphs describe internal trial runs ("In trial runs with a practice set holding only…"). A learner-facing card might only need: "This card has no reading question; see 颯爽/馨香/首魁 for the reading in use."
S2. words/馨香: the second example (馨香は「けいきょう」とも読む。) talks about the word rather than using it. An original sentence that uses it, such as 庭に梅の馨香が漂う, would serve the learner better.
S3. kanji/駿, スン row: give the reading of 駿州 (すんしゅう) as well as 駿府 (すんぷ).
S4. kanji/魁 and kanji/駿, source-only rows: mention that KANJIDIC2 also lists かしら and すぐ.れる, as the 04 evidenceLimit text already does.
S5. Meaning exclusions: if quiz_exclusions apply in only one direction, check 香 against 馨 and 爽 against 颯. This is low risk, because 香 is N2 and the remaining overlap is small.

MATERIAL READ AND LIMITS
- Read in full: shared-read-list.json and all fourteen listed entries, in order (01-snapshot; 02-articles-01 to 07; 03-retained.diff; 04-declarations; 05-relevant-families-01 to 03; 06-publisher-evidence, the whole file).
- Opened live: Kotobank 優駿 (650756) and 馨香 (488325), both the Daijisen and Seisenban sections.
- Relied on publisher notes (06), not live entries: all Kanjipedia pages; Weblio Daijisen entries for 颯, 颯と, はやて, 馨, 馨る, 馨しい, 駿, 駿馬, 駿足, 魁, 魁偉, 首魁, 巨魁, 首, 麿, 返し, 柿本人麻呂; Kotobank 字通 entries; and the Seisenban quotations for 颯爽, 首魁, 魁 and 麻呂.
- UNVERIFIED from the packet: the Shinjigen sound-shift details (リフ→サフ for 颯, クヰ→クワイ for 魁), because 06 records only the 音符 marker; the glyph-image identifications (writer's visual reading); the claim that "the Japanese dictionaries checked here do not give" the eyebrow sense of まろ; and app behaviour (exercise answer acceptance, whether cards without reading questions are withheld from other cards' choices, and whether exclusions apply in both directions).
- Not opened: render PNGs, families-*.xml, preselection-*, 07-strokes.json, word-donor-screen.json. I made no print-shape claims.