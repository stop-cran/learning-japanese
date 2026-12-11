Snapshot: a870776226caada6fad347052cb1a1ea1fd79057

B231 R1: independent read-only correctness and scoped-coverage review. Base b3024d7ec3f3d5b2a1b3d9cb1ef75f6383d67131. Model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)

| Path | Correctness | Coverage |
|---|---|---|
| kanji/萌.md | CLEAN | CLEAN |
| kanji/萩.md | CLEAN | CLEAN |
| kanji/葵.md | CLEAN | CLEAN |
| kanji/蒼.md | CLEAN | CLEAN |
| kanji/蓮.md | CLEAN | CLEAN |
| words/萌芽.md | CLEAN | CLEAN |
| words/萌える.md | CLEAN | CLEAN |
| words/秋萩.md | CLEAN | CLEAN |
| words/葵.md | CLEAN | CLEAN |
| words/山葵.md | CLEAN | CLEAN |
| words/蒼白.md | CLEAN | CLEAN |
| words/蓮.md | CLEAN | CLEAN |
| words/蓮華.md | CLEAN | CLEAN |
| kanji/山.md (changed passages) | CLEAN | CLEAN |
| kanji/白.md (changed passages) | CLEAN | CLEAN |
| kanji/秋.md (changed passages) | CLEAN | CLEAN |
| kanji/芽.md (changed passages) | CLEAN | CLEAN |
| kanji/華.md (changed passages) | CLEAN | CLEAN |
| words/芙蓉.md (changed passage) | CLEAN | CLEAN |

## Actionable findings

None.

## What I checked and confirmed

- **Reading allocation matches the declarations.**
  - Selected for questions: 萌 ホウ (萌芽), 萩 はぎ (秋萩), 葵 あおい (葵), 蒼 ソウ (蒼白), 蓮 レン (蓮華) and はす (蓮).
  - Recognition-only: も.える, きざ.す, きざ.し, キ (葵花, rare), あお.い (蒼い) and はちす.
  - Source-only: 萌 めばえ and 萩 シュウ. The evidence limits stated in the cards match 04-declarations.
  - Every curatedProjection key is consistent with the frontmatter quizOnyomi and quizKunyomi.
- **The 萌 and 蒼 kun prompts are withheld for the stated collision reason.** The provenance of めぐむ, たみ and はじめ (萌) and of あお, しげる and みどり (蒼) matches collisionReadingProvenance, and the jitsuReadingFields entries for the 字鏡集 and 篇立 glosses.
- **The whole-word reading of 山葵 is handled correctly** in words/山葵.md, kanji/葵.md and kanji/山.md:
  - It is labelled jukujikun / whole-word reading, with an explicit "do not divide".
  - Kanjipedia's サンキ appears as a separate Sino-Japanese reading.
  - 向日葵 ひまわり is treated the same way.
  - JMdict 1302710 confirms the usually-kana flag, the ichi1 tag and the colloquial horseradish sense 2.
- **JMdict claims match the pinned families XML**, including:
  - 萌す as an alternative spelling of 兆す; 萌し as a rarely used form of 兆し; 萌む as a spelling of 芽ぐむ; 萌やし usually written in kana; 萌黄 and 萌葱; 萌黎 "the masses".
  - 萩: news1, usually kana, and the Hagi city sense restricted (stagk) to the spelling 萩. 秋萩 has no priority tag. お萩 is a rarely used kanji form, usually written おはぎ.
  - 葵 senses 1 and 2 (Asarum, usually kana); 葵花 rare term "sunflower"; 葵祭 on May 15; 三つ葉葵.
  - 蒼い as a spelling of 青い, including the pale sense; 蒼白い as a spelling of 青白い; 顔面蒼白 tagged yojijukugo; 蒼翠 "blue-green".
  - 蓮: はちす restricted to 蓮 and marked out-dated or obsolete, with the rose of Sharon sense restricted (stagr) to はちす. 蓮根 is also read はすね.
  - 蓮華: the plant senses are usually kana, the spoon sense is not, and 蓮花 is an alternative spelling. 泥中の蓮 has both readings. 斜 can be read はす.
  - 萌える sense 2 is colloquial.
- **Etymology and formation claims match the publisher evidence.** Kanjipedia's Shinjigen markers are 音符明, 秋, 癸, 倉 and 連. 字通 calls each character 形声 with the same sound element; its 蒼 entry quotes 艸の色なり. The old-form stroke counts in the cards match the 字通 headings: 蒼 14, 蓮 15.
- **The mnemonics stay inside their limits.** The retained 秋, 芽 and 華 mnemonics are still labelled as non-etymological. The new cards make no mnemonic claims beyond visual shape notes.
- **The new examples are natural and correctly translated, and their furigana matches.** The register and kana-usage notes correctly reflect JMdict's usually-kana flags (葵, 山葵, 蓮, 蓮華, 萩).
- **The retained diffs are additive and correct.**
  - 山 gains a whole-word reading row and a common-word line for 山葵.
  - 白 gains 蒼白 in the ハク row, the common words and a notes line.
  - 秋 gains 秋萩 in the あき row and the common words.
  - 芽 gains 萌芽 in the ガ row and the common words.
  - 華: the ゲ row now links 蓮華 and gains the spoon gloss and the れん/げ split.
  - 芙蓉 gains a link to 蓮.
  - No reading was moved into or out of a quiz selection by these diffs.

## Claims I verified against live public entries (beyond the packet)

- **Digital Daijisen, 蒼白** (kotobank 553047). It has a single sense: pale, with the blood gone from the face, illustrated by a face turning deathly pale. This supports the card's paraphrase and its note that 蒼白 "does not describe things that are simply white". I had suspected a second, general "bluish-white" sense; there is none. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **字通, 蓮** (kotobank 601328). It cites 説文 defining 蓮 as the fruit of the lotus (芙蕖), and says the fruit was called 蓮, the leaf 荷 and the flower 芙蓉. This confirms both claims in kanji/蓮.md: 説文 defines 蓮 as the fruit, and the flower was called 芙蓉. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **Digital Daijisen and Nihon Kokugo Daijiten, はす/はちす.** はす is a sound change of はちす; はちす comes from the seed head looking like a bees' nest; はちす sense 2 is ムクゲ; the lotus originated in India and came from China. This confirms the 蓮 kanji and word cards.

## Optional suggestions (not defects)

1. **words/萌芽.md, example 1: 暖かくなると、種子が萌芽する。** Digital Daijisen and Kanjipedia define 萌芽 as plants putting out buds or shoots. With seeds as the subject, 発芽する is the more idiomatic verb. 萌芽 typically describes buds or shoots on plants or stumps (compare the forestry term 萌芽更新). Consider 春になると、木々が萌芽する。 or 切り株から萌芽する。. Severity: optional. Confidence that the sentence is less idiomatic, not wrong: medium. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
2. **words/萌える.md.** In modern use the plant sense is mainly written or poetic, and learners meet the slang 萌え far more often. The card already covers the slang. A one-line register note ("mainly written or poetic in the plant sense") would help. JMdict gives no register tag for sense 1, so this is a judgment call.
3. **words/蓮華.md, example 1.** In everyday speech, れんげ most often means the spoon or the milk vetch (れんげ畑). 蓮の花 is the ordinary phrase for a lotus flower. A short usage note would help learners. JMdict's fourth sense, a lotus-shaped gravestone pedestal, is reasonably omitted.
4. **kanji/萌.md, Notes, wording.** "Kanjipedia's other readings are ボウ, めぐ.む and も.やし" repeats めぐむ from the previous paragraph and omits たみ, which KANJIDIC2 also lacks. Consider "Kanjipedia's further readings, not in KANJIDIC2, are ボウ, めぐ.む, も.やし and たみ".
5. **kanji/葵.md.** 字通's 古辞書の訓 quotes 名義抄 glossing 葵 itself as ワサヒ. The statement that わさび is not a reading of 葵 holds for modern usage. A note such as "old glossaries also gloss 葵 as ワサヒ" is optional.
6. **kanji/白.md** (pre-existing, outside the diff). The 青白い common-word line uses " - " instead of " — ".

## Exact material read

- **The whole packet, in order:** shared-read-list.json, then all fourteen entries: 01-snapshot.json, 02-articles-01 to 07.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01 to 03.xml and 06-publisher-evidence.json (read in full).
- **Live public pages:** kotobank 蒼白 (553047, the Digital Daijisen section) and kotobank 蓮 (601328: the Digital Daijisen, Nihon Kokugo Daijiten and 字通 sections).

## Limits

- **Publisher-dependent claims rest on the publisher notes, not live entries,** except for the three entries verified live above. 06-publisher-evidence.json gives only headings and matched terms, not full text. The following were therefore taken from those notes:
  - the Kanjipedia sense ordering, including the よもぎ and たみ senses;
  - Kanjipedia's サンキ and コウジツキ;
  - 日国's statement that あおい today usually means the hollyhock;
  - Digital Daijisen's statement that 葵 stood for the Edo shogunate;
  - 字通's 萩/椿/柊 remark;
  - the explanation of the 葵祭 name (アオイカズラ);
  - Kanjipedia's lotus-petal remark about 散り蓮華;
  - 萠 as a popular variant form of 萌.

  None looked implausible.
- **Files not opened:** the optional full families (family-index.json, families-*.xml), the preselection, 07-strokes.json, the donor evidence and the withdrawn-hagi probe files (.json and .tsv). I relied on the withdrawnSupport summary in 04-declarations. It is consistent with the 萩 cards: 萩 alone is recognition-only, and はぎ is taught through 秋萩.
- **Stroke data was not checked.**
- **No quiz-engine behaviour was run.**
- **No frequency or allocation was inferred from the presence of an entry.**
- **No Git, primary checkout, other agents or reports were used. Nothing was edited.**