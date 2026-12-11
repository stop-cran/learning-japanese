Snapshot: a4f584ffc1bde27c3be4d705d3015ba09f09c8d6

B232 R2: independent read-only review (correctness and scoped coverage)
Reviewer model: Claude Opus 5.5 (claude-opus-5.5). Base 6735099a5976ee409abd097dccb1c2ccdbb5d859.

## Verdicts (correctness / scoped coverage)
| Path | Correctness | Coverage |
|---|---|---|
| kanji/蔦.md | CLEAN | CLEAN |
| kanji/蕉.md | CLEAN | CLEAN |
| kanji/蕗.md | CLEAN | CLEAN |
| kanji/蘭.md | CLEAN | CLEAN |
| kanji/衿.md | NEEDS FIX (low) | CLEAN |
| words/蔦.md | CLEAN | CLEAN |
| words/芭蕉.md | CLEAN | CLEAN |
| words/蕗.md | CLEAN | CLEAN |
| words/蘭学.md | CLEAN | CLEAN |
| kanji/学.md (diff + direct interactions) | CLEAN | CLEAN |
| words/襟.md (diff + direct interactions as えり support for 衿) | CLEAN | CLEAN |

I found nothing of high or medium severity.

## Actionable findings

F1. kanji/衿.md, Meaning and origin, sentence 2: "Kanjipedia's Shinjigen account … [金](金.md) or [今](今.md) gives the sound (キン)."
- Severity: Low
- Confidence: Medium
- Evidence:
  - The captured Kanjipedia formation marker is only `音符金` (06-publisher-evidence characterEntries.衿, formationSource 角川新字源 改訂新版).
  - The 今 attribution is supported only for 字通 (`声符は今`).
  - The publisher's own gaiji note (118de5) ties Shinjigen's 金 to the variant form 衤+金.
- Impact:
  - The sentence attributes 今 to Shinjigen without captured support.
  - It also tells the learner that 金 is the sound element of a character that visibly contains 今, without explaining that the 金 belongs to a variant form.
- Remedy: Attribute only 金 to Shinjigen and add that this is the variant form written 衤 + 金. Keep 今 as 字通's analysis, which the next sentence already gives. For example: "Kanjipedia's Shinjigen account analyses it through the variant form written with 金 (衤+金), 金 giving キン; 字通 takes 今 as the sound element …"

## Evidence gaps (claims probably true, but not supported by the packet's citations)
G1. kanji/衿.md, Common words, "半衿 (はんえり) … also written 半襟"
- The cited JMdict entry 1902370 lists only 半衿, and the packet has no Digital Daijisen or Kanjipedia capture for 半襟.
- From general dictionary knowledge, 半襟 is a standard spelling (Daijisen and Kōjien headword), so the claim is very likely correct. It is still unsourced as written.
- Suggestion: add a Daijisen 半襟 citation, or soften to "dictionaries also write 半襟".

G2. kanji/衿.md, Notes: "Kanjipedia's meaning of 衿 includes えりくび"
- The captured Kanjipedia terms are only 衣服の首回りの部分 and 襟, so えりくび is not in the packet.
- The exclusion of 首 is independently justified by JMdict 1588750 sense 2 (nape of the neck), which the same sentence also cites. The rationale holds either way.

G3. kanji/蘭.md, Notes: "あららぎ, which Kanjipedia and Digital Daijisen give as an old name of … ノビル and another name of … イチイ"
- The Daijisen capture matched only イチイの別名. Kanjipedia matched both senses, and JMdict 2448060 has both senses.
- This is very likely true of Daijisen as well. The packet only partly verifies it.

## Optional suggestions (not defects)
- words/蕗.md, Distinctive meaning: 石蕗 (つわぶき) is marked gikun/jukujikun in JMdict 2060110. As a ふき→ぶき example next to 伽羅蕗, it could suggest that 石 is read つわ. Consider adding "(a special whole-word reading)" or keeping only 伽羅蕗.
- words/芭蕉.md: "はせお is an old way of writing the same word" matches Daijisen subentry 4, は‐せお〔‐セヲ〕, "古い表記". Consider adding the historical-kana form はせを, which is how it actually appears in old texts and signatures.
- kanji/蘭.md, Notes, para 2 ("a 蘭 card could offer らん as a wrong reading for 卵"):
  - The phrase "a 蘭 card" is ambiguous; "a 蘭 word card" would be clearer.
  - Both Notes paragraphs explaining why there is no reading question (here and in 衿) describe quiz internals to the learner. The probe rows in 04-declarations confirm them; this is a presentation choice.
- kanji/蘭.md: 1549430 has a re_nokanji ラン reading with spec1. A short "the flower is often written ラン in katakana" would help learners reading labels or shop signs. Optional.
- kanji/蘭.md, Meaning: Daijisen says 蘭 transliterates foreign words in general (梵語や外国語の音訳字), not only country names. 盂蘭盆 (Sanskrit) on the same card is another example. The current wording ("country names such as 阿蘭陀") is narrower but not wrong.

## Checks that passed (summary)

**Strokes and metadata**
- Stroke counts 14/15/16/19/9, radicals and on/kun lists all match the KANJIDIC2 frozenRaw.
- 蘭 is the 19-stroke 東-inside form. The card correctly hedges with "in the stroke data", and 字通 gives the old form as 21 strokes.

**Phonetic analyses**
- 鳥, 焦, 路 and 闌 match the Kanjipedia/Shinjigen markers and 字通 `声符`.

**説文 quotes**
- 蔦 寄生する艸 and 蘭 香艸 are correct.

**Botany**
- 蔦: ブドウ科, deciduous, suction-pad tendrils, three-lobed leaves, red in autumn.
- 木蔦: ウコギ科, evergreen.
- 芭蕉: China origin, about 5 m, leaf-sheath stem, about 2 m leaves that split along the veins, rarely fruits, garden plant.
- 水芭蕉: サトイモ科, wetlands.
- バナナ: same family; Daijisen says its leaves resemble バショウ.
- 蕗: キク科, 原野・道端, edible leaf stalks and 蕗の薹 in early spring.
- 鈴蘭: キジカクシ科, a different family. 胡蝶蘭: ラン科.
- フジバカマ: キク科.

**Bashō and the person-name use**
- 1644–1694, 芭蕉は俳号, 深川の芭蕉庵, 江戸前期の俳人 all match Daijisen.
- 蕉風 and 蕉門 are glossed correctly.
- The example 松尾芭蕉は、江戸時代の俳人だ is correct, and its translation is accurate.
- The 芭蕉 vs 場所 long-vowel warning is correct.

**蘭学**
- Kyōhō era 1716–1736 and the subject list match Daijisen.
- JMdict "historical term" is correct.
- 杉田玄白 as a 蘭学者 is correct.
- 蘭学者 and 蘭方 are JMdict historical terms. 洋学 as the broader term is consistent with Daijisen and JMdict.
- 欄 is a homophone; the 艹 vs 木 contrast is correct.

**Kana-usage notes**
- 蔦, 芭蕉, 蕗, 鈴蘭, オランダ, 木蔦, 蕗の薹 and 石蕗 are uk in JMdict, and all the card statements match.
- 阿蘭陀 is ateji + rK, as stated.
- ふふき: re_restr 蕗 plus out-dated kana. The card's "old name; only for spelling 蕗" matches JMdict and Daijisen ("フキの古名").
- 蕗 alternate spellings 苳, 款冬, 菜蕗 are in JMdict, Daijisen and Kanjipedia.
- 蕗草 ろそう (rare, licorice) is in JMdict and in 字通's compounds.
- 盂蘭盆: JMdict gives only うらぼん, and the Daijisen うらんぼん alternative is captured.

**衿/襟 alternate spellings**
- JMdict 1588750 has 襟 (ichi1/news1/nf17), then 衿 and 領 with no priority tags. "Only 襟 carries frequency marks" is correct.
- Daijisen kanji item: used interchangeably with 襟. 字通: the same word written with a different character. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 開襟/開衿: JMdict 1728590 has 開襟 first, and Daijisen's headword is 開襟. "Usually written 開襟" is reasonable.
- 半衿/半襟: see G1.

**Reading allocation**
- Selected: 蔦 つた, 蕉 ショウ, 蕗 ふき.
- Recognition-only: 蕗 ロ, 蘭 ラン/ラ, 衿 キン/えり.
- Source-only: 蔦 チョウ, 蕗 ル, 衿 コン.
- The card text matches 04-declarations readings, curatedProjection and support.
- The withheld 蘭 and 衿 prompts are justified by the 字通 古辞書の訓 collisions: 名義抄 タク for 蘭 (gaiji 119eae identification) and 名義抄/字鏡集 ツツム for 衿.

**Withdrawn standalone 蘭 word**
- Withdrawing it is justified by JMdict 2647530 (卵 らん, zoology) and by the probe rows: 64/64 collisions in the two-card arms and 21/64 in the small arm, against 0 without 蘭.
- Note: the published 欄 already produces the same 卵/らん collision (the "Published-two/-small" rows). That is outside this batch and not a defect here.
- The card text does not claim a word card exists. The orchid sense stays visible as an unlinked Common word, and ラン is practised via 蘭学.

**Examples and translations**
- All ten examples across 蔦, 芭蕉, 蕗 and 蘭学 have accurate readings and translations, in natural, neutral register.

**Exclusions and distractors**
- 蔦 [藤], 蘭 [花, 華], 衿 [襟, 首] and the word exclusions are consistent with 04 kanjiQuizAudit and wordQuizAudit.
- The distractor descriptions in the cards are accurate: 集 = 隹 over 木; 落 = 艹 over 洛; 露 = 雨 over 路; 間 = 日 inside 門; 欄 = 木 + 闌; 吟/琴 contain 今.

**学 diff**
- Adds one Common-words line for 蘭学 and the JMdict 1549440 metadata. Both are accurate, the reciprocal pair 学↔words/蘭学 is satisfied, and nothing else changed.

**襟 diff**
- Adds the typing_hint, the 衿 alternate-spelling sentence (supported by Daijisen きん【衿】, which says it is used interchangeably with 襟) and the Daijisen link. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- It is consistent with the existing "JMdict also lists 衿 and 領" passage and with kanji/衿.md's [衿（襟）] link and statement that the card's main spelling is 襟. For えり support for 衿, the learner gets the spelling equivalence, the visual 今 vs 禁 contrast and the reading.

## Material read, and limits
- **Read in full, in list order, one call each:** the shared-read-list.json entries 01-snapshot.json, 02-articles-01..04.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01/02.xml and 06-publisher-evidence.json (read in full).
- **Not read:** family-index.json, the full families-*.xml, the preselection files, 07-strokes.json, the donor evidence and withdrawn-ran-probe.json/.tsv. I relied on the probe rows embedded in 04-declarations.
- **No live sources:** I accessed no live dictionary pages. Publisher claims rest on the packet's captured headings, matchedSourceTerms and jitsu fields (publisher notes, not full entry text), plus my general dictionary knowledge where noted (G1, G3).
- **Relative links not checked:** I could not confirm that link targets exist, for example words/藤.md, words/場所.md, words/欄.md, words/盆.md and words/卵.md.
- **No tools beyond the packet:** I used no Git, commands, other agents or reports, and made no edits.