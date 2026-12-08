# B217 review reconciliation

The initial review examined `d3cf673ae41850635f48687b1e1e2a22f104ef97` (R2). The correction is `e90c017fb2a18a4e30302bfc5f6ccf76024952da` (R3); each has the sole public parent `ed78ce679a5b9bc2709b61c77770e6be6894be78`. R1 was an unreviewed local draft. Before review, R2 added missing visual comparisons for 13 declared distractors and clarified source labels.

The initial correctness, quiz-safety and comprehension reviews all covered the same ten new articles and the changed passages on six retained cards. Consistency identified the citation issue on 洲. Correctness suggested the translation improvement on 浩然. More than one reviewer noted the wider dictionary sense of 洸洋; it was not a finding unique to one reviewer.

The first R3 correctness confirmation is preserved under `nonqualifying/correctness-r3/`, **not counted as approval**: two direct file reads overlapped. The same reviewer then read the complete R3 sample and supplement again, one call at a time. Its earlier live check of Kanjipedia is attributed to the first attempt, not repeated in the qualifying confirmation. The quiz-safety reviewer separately reopened the corrected 洲 character entry.

All three qualifying R3 reports returned CLEAN on their assigned facet and scoped coverage for each of the 16 paths. The comprehension reviewer inspected five R3 captures: the desktop and mobile versions of both edited articles, plus the right edge of the 洲 reading table. The other captures were not part of that reviewer’s direct visual check. The linked Kanjipedia entries identify their *Shin Jigen* source; no conclusion here depends on whether the printed work has its own website.

## What changed for learners

- **洲:** The original citation supported 州／洲 as noun spellings but did not take a reader to the character entry for 洲. The two Daijisen links now identify their separate purposes. The character entry classifies す as kun; KANJIDIC2 lists ス among the on readings. 中洲 (なかす) illustrates the word, not independent evidence for a distinct on use. The exercise still asks for シュウ in 五大洲.
- **浩然:** The English for 日々の争いの中で、浩然たる安楽をどこに求めればよいのか now asks where one can find “a sense of ease and inner freedom.” It no longer relies on an earlier comparison to explain “such.” The Japanese, its kana, the literary context and the practice answers did not change.

These are the only two article bodies that differ between R2 and R3. All front matter, strokes, six retained-card passages, word identities, spellings requested in Type and dictionary-family selections are unchanged. No word received a JLPT assignment.

## Source distinctions

五大洲 does not always refer to the same five regions. The scheme that groups Europe and Asia together is supported by *Seisenban Nihon Kokugo Daijiten*, not by JMdict’s second list. The catalogue writes 洲 in 五大洲探検記; the 1952 speech writes 州 in its five-region breakdown. The travel title shows the historical spelling, while the example with 五大洲別 shows how the word works in a sentence. The catalogue's five volumes do not establish one volume per continent.

Both the water and thought senses taught for 洸洋 have headed Japanese dictionary evidence. The pinned entry also has a critical gloss; adding a note about prose that is hard to pin down remains optional. For 浩, Kanjipedia places the written boundary at おお.きい and KANJIDIC2 at おおき.い, with the same pronunciation. The source packet comprises 46 discovery families and 40 comparison families; the whole family for the supporting citation 大きい (1588880) was supplied separately to each reviewer. It is not an 87th original selection.

淳良 describes a person's disposition. 醇良 is a publisher-listed spelling, whereas 純良 is a distinct, partly overlapping word that can also describe the quality of a product. The Type cue asks for water dots beside 享. The grade for a different spelling of a broadly similar concept is not a judgment that it is bad Japanese.

## What the checks establish

All 2,276 required kanji–word pairs were linked in both directions, including all 810 frozen pairs. The selector checks exercised 34 distinct kanji and 28 distinct word meaning-exclusion pairs. The spelling-specific Type test covered 47 inputs in each arm. Removing the five new cues changed the displayed hint in 36 cases, not the grade. Three small-pool controls on retained words (州, 広々 and 止す) yielded the same 13 positive two-card combinations before and after the additions.

The general two-card kanji reading test had 168 arms of 128 trials each. In 137 arms no question was produced; the other 31 generated questions without a tracked wrong alternative. That driver did not include 淳's name reading あつ. A separate exact-core test found あつ in 128/128 artificial 淳＋圧 questions, but in none of the 128 full-deck draws or 128 draws that included 享, 涼 and 浮 along with 圧. The solo target generated no question. The outcome was reproduced on both R2 and R3. This is a name reading, not an alternative On answer, and the two-card pool is not a claim about a stock practice session.

The canonical validator returned zero errors and the suite passed 526 tests. The historical lint did **not** pass: ten of its 17 errors reject supported phonetic fields or tags, and seven literal reading rows on 然, 美 and 良 were already missing at the public parent. It also reported 41 warnings. The separate historical quiz-safety check returned zero errors and 31 warnings. A baseline comparison found all 17 remaining whole-word citation leads on retained cards already present; substring matches were not counted as whole words.

Each revision has 32 full desktop/mobile captures and 11 right-edge captures. Four additional contact sheets are not four more right-edge views. R3 had 134 local references and 32 distinct external URLs. The references to 浩然の気 with and without の気 in the URL slug resolved to the same headed Daijisen entry. The Kanjipedia formation sections for 洸 and 淳 credit the revised *Shin Jigen*. A response status alone would not have verified either attribution.

The stock Android core importer loaded R3's four **locally built** packages: 11,482 files including the manifest, 60,584,089 bytes, 2,102 deck kanji, 5,866 words and zero problems. R2's test and R3's test have different, separately bound receipts. Neither is a public release download, Room test, native screenshot or phone/font acceptance. Public delivery and accounting require the subsequent publication receipts.
