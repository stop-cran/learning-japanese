Snapshot: 7319917ece33fd879383b69fce9aab3d56174344

B239 R4: independent read-only review of correctness and scoped coverage
Tree 857527090fa18a3b3899d7715bfa1e902648da40, base 552bab5ec40907b5f043731c5e25b06347e92c80. Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

**Overall:** no blocking or high-severity defects. Two low-severity fidelity findings, one in 綜.md and one in 栄耀.md. Everything else in scope is CLEAN.

**Verdicts (correctness / scoped coverage)**
- kanji/綜.md: NEEDS FIX (low, F1) / CLEAN
- kanji/綸.md: CLEAN / CLEAN
- kanji/耀.md: CLEAN / CLEAN
- kanji/聡.md: CLEAN / CLEAN
- words/錯綜.md: CLEAN / CLEAN
- words/聡明.md: CLEAN / CLEAN
- words/経綸.md: CLEAN / CLEAN
- words/栄耀.md: NEEDS FIX (low, F2) / CLEAN
- kanji/明.md (diff): CLEAN / CLEAN
- kanji/栄.md (diff): CLEAN / CLEAN
- kanji/経.md (diff): CLEAN / CLEAN
- kanji/錯.md (diff): CLEAN / CLEAN

**Actionable findings**

F1. kanji/綜.md, Notes, 2nd paragraph: "JMdict has ... 綜麻 read へそ, a coil of spun thread for the loom."
- Severity: low (attribution or gloss fidelity).
- Impact: the card attributes to JMdict a gloss that JMdict does not give.
- Evidence: JMdict 2848510 (05-relevant-families-01.xml, opened) glosses 巻子/綜麻 へそ as "bobbin; reel; spool". "A coil of spun thread" paraphrases Kanjipedia's 綜麻 page (紡いだ糸を環状に巻きとった束; from 06, not opened live). "For the loom" appears in neither source.
- Remedy: write e.g. "JMdict has ... 綜麻 read へそ, 'bobbin; reel', which Kanjipedia defines as a coil of spun thread." Alternatively, attribute the current gloss to Kanjipedia and drop "for the loom".
- Confidence: high for the JMdict part. The Kanjipedia wording relies on 06.

F2. words/栄耀.md, Synonyms: "as in Digital Daijisen's and Kanjipedia's 栄耀栄華を極める."
- Severity: low (quotation form).
- Impact: the shared quotation is printed in Digital Daijisen's form, but Kanjipedia prints the verb in kana.
- Evidence (06 publisher notes, not opened live):
  - Kanjipedia 栄耀栄華: its example adds the verb きわめる, written in kana, after the headword. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Digital Daijisen 栄耀栄華: its example adds the verb 極める, written in kanji, after the headword. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Remedy: attribute 栄耀栄華を極める to Digital Daijisen and note Kanjipedia's 栄耀栄華をきわめる, or attribute it to Digital Daijisen only.
- Confidence: medium-high.

**What was checked and found faithful**

Quotations, attributions and translations:
- 錯綜:
  - Digital Daijisen's 事件に関するさまざまな情報が―している (headword as ―).
  - Kanjipedia's 情報が―する and ―した人間関係.
  - Digital Daijisen's 交錯 example 夢と現実が―する.
  - Daijisen's 錯雑 definition and its synonym 錯綜.
  - The Seisenban's 交錯。錯雑。 and its earliest example 両足院本山谷抄（1500頃）. "A commentary written around 1500" is accurate.
  - 字通's 入りまじる。綜合する。 with 〔易〕.
  - news2 confirmed in JMdict 1298440.
- 聡明:
  - Verified live on Weblio:
    - Digital Daijisen sense 1 with an example describing a boy with the word, and its sense/hearing note. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
    - Sense 2, 神に供える餅・きびなど, with the 春曙抄本枕・一一七 example.
    - The derived noun そうめいさ.
  - From 06:
    - 賢明: Digital Daijisen defines it as being clever and judging matters appropriately, with examples of a wise measure and of its being wiser to report early. The translations and the contrast drawn are faithful. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
    - Kanjipedia's 聡慧・賢明 and its 耳/目 note.
  - JMdict 1596470 has news2 and 聰明 marked as a form with out-dated kanji.
- 経綸 (all from 06):
  - Digital Daijisen's example of being rich in a gift for statecraft, and its definition; Kanjipedia's example of a gift for statecraft, and its definition. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The Seisenban quotes the Charter Oath's line that high and low should be of one mind and vigorously carry out 経綸, from 五箇条の御誓文 of 明治元年（1868）三月一四日. Digital Daijisen's Charter Oath entry gives the ruby 上下(しゃうか) and 経綸(けいりん), dated 慶応4年（1868）3月14日. The card's 1868 is correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - JMdict 1607350 sense 2 is restricted to しょうか and means "ruler and ruled", which supports "rulers and the ruled".
  - Daijisen glosses 心を一にする as 多くの人が心を合わせる, with the reading いつ.
  - The explanations of 行ふ, 盛に and べし are correct.
  - 太平記 is dated 14C後 in the Seisenban. 字通's 天下を営み治める cites 〔中庸〕.
  - JMdict 1831560's "formal or literary term" mark is confirmed, and 競輪 1234240 is confirmed as a homophone.
- 栄耀:
  - Digital Daijisen's two senses, with examples of priding oneself on 栄耀 and of seeking it (sense 1), and of exhausting every extravagance (sense 2). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Daijisen's え‐よう entry, which calls it a sound change of えいよう, cites 漱石・坊っちゃん (1906 is correct). Kanjipedia notes that it is also read エヨウ. JMdict 1173980 marks えよう as an out-dated kana usage. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - 字通 glosses 栄耀 as 栄華.
  - Kanjipedia's Shinjigen account of 栄, that the character was borrowed for shining brightly and so came to mean to prosper, matches the card. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 聡: Digital Daijisen's example of being sharp where profit is concerned. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

Kanji content:
- 綜:
  - Senses agree with Kanjipedia (three senses) and Digital Daijisen (おさ/へ, with 錯綜 as the loom-sense example, and its note that 綜 is used interchangeably with 総). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - 字通: the sound element 宗, the loom account, and おさめる among its meanings. Shinjigen: 音符宗, 多くの糸を一本にまとめる.
  - Classical verb ふ: Daijisen and the Seisenban both give it as the classical form of the verb へる written with 綜. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - JMdict: 綜 read あぜ, 綜絖 2733870, 綜合 as a rarely used form of 総合 (1596380). Kanjipedia: 綜べる.
- 綸:
  - Daijisen gives four senses and Kanjipedia includes おびひも ("sash cord").
  - Daijisen's 綸言 explanation matches.
  - 綸子: verified live on Weblio that Daijisen calls the readings りん (of 綾) and ず (of 子) 唐音. The card's "唐音 of 綾 and 子" is accurate. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - カン is listed by KANJIDIC2, Kanjipedia and 字通.
  - Kanjipedia has おさ.める, which KANJIDIC2 lacks.
- 耀:
  - Shinjigen has 音符翟(テキ)→(エウ) with 意符光.
  - Daijisen has ヨウ（エウ）, the examples 栄耀・炫耀・光耀, and the name readings あき・あきら・てる.
  - JMdict: 光耀 archaic (2568150); 耀う archaic (2580130); 耀く a rarely used form (1224020); 耀き among the spellings of 輝き (1224010). I confirmed 黒耀石 as a search-only form in families-01.xml (1288210).
  - Kanjipedia's 耀く page has 曜く・燿く.
- 聡:
  - Kanjipedia's sense line with 聡哲・聡明.
  - Daijisen's 聡敏・聡明, the older form 〔聰〕, and the name readings (the card's "and other readings" is accurate).
  - 字通's 字訓 さとい・きく, which supports the 菊 note.
  - JMdict: 聡い usually written in kana (both senses); 耳ざとい/耳聡い; 目聡い a rarely used form.

Radicals, stroke counts and look-alikes:
- Radicals and stroke counts match the KANJIDIC2 frozenRaw in 04: 綜 14, 糸 120; 綸 14, 糸 120; 耀 20, 羽 124; 聡 14, 耳 128.
- The component placements and look-alike notes are accurate: 縦 線 崇; 論 編 綿 輪 倫; 躍 濯 翼; 聴 職 恥 総. 総 does have 公 over 心.
- Glyph-image identifications (翟, 聰, 悤) are the writer's reading of the 字通 images, per 06. I did not view the images.

Reading allocation:
- The cards match 04's curatedProjection: no reading questions for 綜, 綸, 耀 or 聡.
- Recognition and source-only rows match the 04 readings list exactly.
- 栄's new note, that 栄耀's よう belongs to 耀, is correct.
- I checked Kanjipedia live and confirmed the collision rationales: 竜 lists リュウ・リョウ・リン, and 陶 lists トウ・ヨウ. These support the 綸 and 耀 notes.

Retained diffs:
- Each of 明, 栄, 経 and 錯 adds the reciprocal link and the JMdict entry ID only.
- Each pair matches requiredReciprocalPairs in 04.

Rejected candidates and the held row 耶:
- All 33 are present. These reasons are consistent with JMdict entries I read: 綜合, 綜絖, 綜/あぜ, 綜麻, 綸言, 綸言汗の如し, 綸子 (also checked live), 栄耀栄華, 耀く, 耀き, 光耀, 耀う, 黒耀石, 聡い, 耳聡い, 目聡い, 利に聡い, 聡敏.
- For the rest I relied on the 06 notes without opening the JMdict entries: 綜覧, 綜括, 綜説, 綜理, 綜算, 綜麻繰, 綜芸, 綜芸種智院, 綸旨, 毛斯綸, 耀かす, 耀かしい, 衒耀, 宣耀殿, 聡明剛毅.
- The 耶 hold is coherent, and I make no claim either way about its validity.
- I treated tags only as JMdict markers, not as frequency or allocation evidence.

Coverage: each card gives what a learner needs. That is its taught sense(s), a recognition word for each reading offered, its register (formal or literary on 経綸; usually written in kana on 聡い; archaic or rarely used marks on the 耀 forms), confusable homophones (栄養, 競輪), and look-alikes. The cards do not overreach into related vocabulary.

**Optional suggestions (non-blocking)**
- 聡明.md: Daijisen sense 1 also says また、そのさま. The card's na-adjective note already covers this.
- 経綸.md: the romanised reading line gives the modern しょうか, and the old-kana しゃうか is explained below it. That is fine as it stands.

**Material read and limits**
- I read, completely and in order: shared-read-list.json, 01-snapshot.json, 02-articles-01 through 06, 03-retained.diff, 04-declarations.json, 05-relevant-families-01.xml, 05-relevant-families-02.xml, and 06-publisher-evidence.json in three ranges (1–400, 400–800, 800–1410).
- Beyond the twelve, I ran one grep of families-*.xml for 黒耀石.
- Live public sources:
  - Kanjipedia search pages for 竜 and 陶.
  - Weblio Digital Daijisen pages for 綸子 and 聡明.
- I did not open live Kotobank (the Seisenban, 字通, the Charter Oath entry), Kanjipedia word pages, or the other Weblio pages. Claims from those sources rely on the author-supplied 06 publisher notes.
- I did not inspect preselection-*, 07-strokes.json, word-donor-screen.json or the render images, because no print-shape claim was in question.
- Stroke counts were checked against KANJIDIC2 in 04 only.
- I used no Git, made no edits and published nothing.