B229 R1 review — candidate 4e75145966a4a3779297e32056ac1b620929431f, base d0578da5b22b. Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
- kanji/芙.md — CLEAN / CLEAN
- kanji/芹.md — CLEAN / CLEAN
- kanji/苑.md — CLEAN / CLEAN
- kanji/蓉.md — CLEAN / CLEAN
- words/外苑.md — CLEAN / CLEAN
- words/芙蓉.md — CLEAN / CLEAN
- words/芹.md — CLEAN / CLEAN
- kanji/外.md (retained diff and direct interactions) — CLEAN / CLEAN

No NEEDS FIX findings. Each path has one or more minor claims that this packet does not support. I list them under Limits. None of them changes a verdict.

## Checks that passed
- **Readings and allocation.** Each reading matches its source. 外苑: 外 is read がい and 苑 is read えん. 芙蓉: 芙 is read ふ and 蓉 is read よう. 芹 is read せり. 苑 practises エン only. 芹 practises せり only. 芙 and 蓉 practise no reading at all. Those two cards say so explicitly, and they keep フ/ヨウ in their data. The 芙蓉 word card teaches ふよう, so learners still meet the reading. The declarations' curatedProjection, readings and support match the card frontmatter and tables.
- **Source-only reading.** う.つ on 苑 is correctly marked source-only. Kanjipedia gives ウツ as an on reading and ふさ.がる as a kun reading. Other readings that are not practised (オン, その, キン) are labelled "Recognition only/examples".
- **JMdict flags.** 芙蓉 is marked "usually kana" for sense 1 only, which matches entry 1625090. These flags also match their entries:
  - 芹: usually kana (1637170)
  - 紫苑: usually kana (2249170)
  - 毒芹: usually kana (2603360)
  - オランダ芹: usually kana (2744150)
  - 献芹: humble and archaic (2858254)
  - 公苑: "occ. in park names", search-only form (1273270)
  - 苑 as a non-primary spelling of その (1176240)
  - 苑地 as a spelling of 園地 (2522490)
- **Other entries checked.** 芙蓉峰 is marked poetic, glossed Mount Fuji. 神宮外苑 is glossed "outer gardens of Meiji Shrine". The 春の七草 gloss includes Java water dropwort. 三つ葉 also carries the gloss "Japanese parsley", so the card's ambiguity note is correct.
- **Homophones and typing hints.** 外延/外縁, 不要/扶養 and 競り are all real homophones in the packet XML.
- **Examples and translations.** All six original examples are natural Japanese. Their kana readings and English translations are accurate. 芙蓉の花は一日でしぼむ matches Daijisen ("1日でしぼむ").
- **Etymology.** The phonetic elements 夫, 斤, 夗 and 容 match the Kanjipedia/Shinjigen markers (音符…) and 字通 (声符は…) in the publisher evidence.
- **Stroke counts and radicals.** They match KANJIDIC2 (7, 7, 8 and 13 strokes; radical 140).
- **Distractors.** The visual distractor notes are accurate, for example: 腕 has 宛, which is 宀 over 夗; 折 has 扌 and 斤.
- **Live checks on Kotobank.**
  - 芙: Daijisen gives ［名のり］はす, and 字通 gives 声符は夫 and 字訓 はす. This confirms the 芙 card's name-reading claim.
  - 蓉: Heibonsha's 世界大百科事典, in its 成都 entry, says that because cotton roses were planted inside the city walls in the tenth century, under the Five Dynasties, Chengdu came to be called 蓉城. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the sentence.] This confirms the 蓉 card's claim, including "inside the city" and "tenth century".
- **外 retained diff.** It adds 外苑 in three places: the ガイ row, Common words and Notes. The reading split is correct (がい + えん), and the relative links resolve correctly from kanji/. The rest of 外 is unchanged.

## Actionable but unverified (to check, not confirmed defects)
1. **Possible 蓮 overlap in the 芙/蓉 meaning quiz.** Severity: Low–Medium. Confidence: Low, because the packet does not show whether a 蓮 card exists.
   - Passage: the quiz_exclusions of 芙 and 蓉 do not include 蓮 (or 荷).
   - Impact: if a 蓮 kanji card glossed "lotus" exists, the meaning quiz could offer 蓮 as a "wrong" answer to "lotus; cotton rose" or "lotus blossom in compounds".
   - Remedy: add 蓮 (and 荷 if it has a lotus gloss) to both exclusion lists if those cards exist.
2. **Rationale for dropping the 芙/蓉 reading questions.** Severity: Low. Confidence: Medium-high that the claims are true.
   - Passage: the cards say Kanjipedia records フ for 舗 and ヨウ for 陶.
   - Evidence: neither claim is in the packet. From my own knowledge, both are plausible (舗 ホ/フ; 陶 トウ/ヨウ).
   - Remedy: if not already done, record these collisions in the evidence.

## Optional suggestions (not defects)
- **芹 card, キン row.** 芹菜 キンサイ is a modern loan from Mandarin qíncài. JMdict records the source language as Chinese (lsource chi) and also gives the reading キンツァイ. Daijisen does list 芹菜 under キン, so the card is source-backed. Still, a short note such as "loan from Chinese" would stop learners treating キンサイ as a normal on'yomi word. 献芹 is the true Sino-Japanese example.
- **芙蓉 examples.** Both examples write 芙蓉 in kanji, although JMdict marks the shrub sense "usually kana". The card already says so, and kanji is reasonable for a kanji card. No change needed.
- **外 card.** 外苑 now appears in the Common words of an N5 card. That is acceptable because the reciprocal pair requires it, but it sits beside much more common words.
- **芙 card.** You could add Daijisen's 難読 entry 芙蓉蟹 (フーヨーハイ) as a reading trap. This is not needed for the card to be usable.

## Material read
- Packet b229-4e75145966a4-blind, read completely in shared-read-list order: shared-read-list.json, then 01-snapshot.json, 02-articles-01/02/03.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01.xml, 05-relevant-families-02.xml and 06-publisher-evidence.json.
- Two live public pages: kotobank.jp/word/蓉-652712 and kotobank.jp/word/芙-614906.

## Limits
- Most publisher claims were checked against the packet's publisher-note summaries (matched terms and hashes), not against live entries. The exceptions are the two live Kotobank pages above.
- These claims were not checked against full source text:
  - 苑: Kanjipedia/Shinjigen's "pasture" reading and Daijisen's 鹿苑 example
  - 芙蓉峰: Kanjipedia's "lotus-shaped peak" explanation
  - 芹 word card: Daijisen's list of the plant family
  - 芹: 字通's note on ritual use
  - 苑: the "pile up" gloss for ウツ
  All are plausible and low-impact.
- I did not inspect the stroke JSON, the membership or progress files, or the repo, so I could not confirm which cards exist for link targets such as words/庭.md, words/公園.md and words/扶養.md, or for 蓮.
- No Git, edits or other agents were used.