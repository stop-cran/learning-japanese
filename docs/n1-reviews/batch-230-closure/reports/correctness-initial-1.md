Snapshot: 295c43bb6b69ec2d906e9cdbc71de3750c582078

B230 R1 independent correctness and scoped-coverage review (base 3be75931523c3e62bef4453ab4e756b8294b34ea). Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
| Path | Correctness | Coverage |
|---|---|---|
| kanji/茅.md | CLEAN | CLEAN |
| kanji/茜.md | CLEAN | CLEAN |
| kanji/莞.md | CLEAN | CLEAN |
| kanji/菖.md | CLEAN | CLEAN |
| kanji/菫.md | CLEAN | CLEAN |
| words/茅.md | CLEAN | CLEAN |
| words/茜.md | CLEAN | CLEAN |
| words/莞爾.md | CLEAN | CLEAN |
| words/石菖.md | CLEAN | CLEAN |
| words/菫.md | CLEAN | CLEAN |
| kanji/爾.md (changed passages + 莞爾 interaction) | CLEAN | CLEAN |
| kanji/石.md (changed passages + 石菖 interaction) | CLEAN | CLEAN |

## Actionable findings
None. I found no error that needs a fix before acceptance.

## What I checked against the packet
- Reading allocation: 莞爾 = 莞 かん + 爾 じ, which matches quizOnyomi カン and 爾's ジ. 石菖 = 石 せき + 菖 しょう, which matches quizOnyomi ショウ. 菫青石 = きん/せい/せき. All agree with JMdict 2172650, 2416110 and 2454970.
- Selected vs source-only readings: these match 04-declarations and KANJIDIC2 frozenRaw.
  - 茅 ミョウ, 茜 セン and 莞 い are source-only. Each has an evidenceLimit that matches the card text.
  - 菖 has no kun reading in KANJIDIC2. The card correctly reports Kanjipedia's しょうぶ as outside the quiz.
  - 莞 むしろ and 菫 とりかぶと are correctly reported as Kanjipedia-only.
- Cards with no practiced reading (茅, 茜, 菫): each rationale is supported by evidence.
  - 茅 ち: Kanjipedia kun has ち, Daijisen has ち【茅】 チガヤの古名, and JMdict 2244580 lists ち restricted to 茅.
  - 茜 あか and 菫 くさ: both appear in sourcesForSafety from 字通.
  - The cards state the exclusion plainly. The readings あかね and すみれ still have their own word articles. 茜 and 菫 rest on old 字通 glosses, so their rationale is weaker than 茅's ち rationale. It is still internally consistent.
- Register and spelling:
  - The JMdict "usually kana" flag is reported correctly for 茜 sense 1, 石菖, 菫, 茅 ちがや and 秋茜. 茜 sense 2, "madder red", correctly has no kana flag.
  - 莞然 is correctly marked archaic.
  - 菖蒲 sense 2, Japanese iris, is colloquial in JMdict. The card gives it only as "another name", which is acceptable.
  - The 茅 word card's alternative spelling 萱 and typing hint 蚊帳 are correct (JMdict 1209310 and 1590620).
  - All three senses of 茅屋 are assigned to ぼうおく, which matches JMdict's stagr. The card also gives かやや (Daijisen heading).
  - 三色菫 さんしきすみれ is correct (JMdict 1579410 re_restr).
- Etymology and name origin:
  - Phonetics 矛, 西, 完, 昌 and 堇 match Kanjipedia's 新字源 markers.
  - 赤根 for 茜 and 墨入れ for すみれ are standard Daijisen etymologies.
  - 説文解字 on 莞 ("艸也，可以作席") is correct.
  - 菫 as aconite in the old poem is correct (詩経 "菫荼如飴").
  - The 菖蒲 vs 尚武 pun is standard.
  - "菖蒲 was originally the Chinese name of セキショウ" is supported by the Kanjipedia 菖蒲 match on セキショウ.
  - The 爾 helper-character claim is supported by Digital Daijisen's 爾 entry, which describes 爾 as a helper character that marks a state and cites 莞爾. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - 菫's stroke counts (11, with 12 for the old form) match KANJIDIC2 and the 字通 heading.
- Examples and translations: all ten Japanese example sentences are natural and match their furigana and English translations. 爾 and 石 add no new sentences.
- 爾 and 石 diffs: the change is limited to the reading-table example, one Common words line, one allocation note and the JMdict IDs. None of it conflicts with existing text. The 爾 note says 爾 "points to nobody" in 莞爾. This fits the card's existing distinction between 爾 meaning "you" and 爾 meaning "that".

## Optional suggestions (not defects)
1. words/茅.md, example 2: 「秋になると、川原の茅が高く伸びる。」 These grasses do most of their growing in summer. By autumn they are tall and putting out plumes. 「秋になると、川原の茅が穂を出す。」 or 「…茅が高く茂っている。」 would be more accurate. Low impact, medium confidence.
2. kanji/莞.md, Meaning: the card says "Digital Daijisen gives フトイ … and mats woven from rush." Daijisen's mats are woven from フトイ, a sedge (softstem bulrush), not a true rush. Consider "mats woven from it". Low impact. I am moderately confident; I could not see the full Daijisen text.
3. kanji/菫.md, look-alike note: the left part of 勤/謹 has a 廿-like top, which looks almost the same as 艹. "Without 艹" is structurally accurate but gives a weak visual cue. Adding "勤 adds 力, 謹 adds 言" would help.
4. kanji/石.md: 石菖 is a rare plant name with no JMdict priority tags. It is listed under "Common words" next to 石油 and 宝石. If the section label should imply frequency, keep 石菖 only in the reading row and the allocation note. This is a house-style decision.
5. Name usage could be useful learner context: あかね and すみれ are given names, and 茅 appears in place names such as 茅ヶ崎 (ちがさき) and 茅場町 (かやばちょう). 茅ヶ崎 would also illustrate the ち reading behind the 茅 exclusion. This is not required by the card's scope.

## Material read and limits
- I read the following files completely, in order, with direct views only:
  - shared-read-list.json
  - 01-snapshot.json
  - 02-articles-01 to 02-articles-04 (all twelve articles)
  - 03-retained.diff
  - 04-declarations.json
  - 05-relevant-families-01.xml and 05-relevant-families-02.xml
  - 06-publisher-evidence.json (in full)
- I did not read family-index.json, families-*.xml, preselection, 07-strokes.json or donor evidence, and I did not fetch any live dictionary pages.
- Publisher checks used only the packet's publisher notes (headings, matched terms and hashes), plus my own knowledge of the sources.
- The following attributions are UNVERIFIED in wording. The notes do not cover them, though each is plausible:
  - 石菖: "strongly fragrant" and the other names いしあやめ and せきしょうぶ (Daijisen)
  - 莞: 字通's sense "taken over from a similar-sounding character"
  - 茜: 字通 on red roots used for dye, and Shinjigen's "セイ, which became セン"
  - 茅: 字通 on thatching
  - 菖: 字通 on 尚武
  - 莞爾: Daijisen's ほほえむさま (the notes show this term only in Kanjipedia)
  - 菫 word card: Daijisen's plant description (10 cm, sunny fields)
- I did not check whether the linked targets exist: にっこり, にこにこ, 微笑む, 笑顔, 漢字, 感じ, 赤, 紫, 爾来 and the kanji links. I also did not check the quiz engine's behaviour, stroke data or the manifest.
- Access: I had no denials. I used no Git, primary checkout, commands, other agents or reports, and made no edits.