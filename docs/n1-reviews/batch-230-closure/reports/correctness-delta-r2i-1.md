Snapshot: 33777f56e2f77983d3b1c277a488184cd6183013

B230 delta recheck, r1 295c43bb → r2i 33777f56: correctness and scoped coverage. Read-only. I used no Git, edits, commands, other agents or other reports.

**Result.** There are no actionable findings. All three changed paths are CLEAN for both correctness and coverage. The nine unchanged scopes carry forward from my r1 verdicts (CLEAN/CLEAN). Their runtime hashes in 01-snapshot.json and 06c-integration.json match r1, and 09-revision-bindings.json lists them as unchanged.

**Integration and bindings**
- 06c-integration.json reports `kanjiWordsStrokesTreesEqualAcrossBases: true`.
- 08-article-delta.diff touches only kanji/菖.md, kanji/菫.md and words/茅.md. The changed hashes are 0f9ca511, 0272ee71 and 6418df83.
- Declarations are byte-identical to r1, including selected readings, exclusions and distractors.
- One labelling issue, which does not affect content: 01-snapshot.json calls 5962fc2e "reviewed", but it was not. This review covers r1 → r2i directly.
- I could not independently verify the author's test claims: 71 Type cases with 0 grade changes, 10 茅 hint changes, and byte-identical literal trials. I rely on them as reported.

**Reconciliation of my r1 items**

Optional suggestions:
1. 茅 example 2 (autumn growth): **resolved.** The new example is checked under new claims below.
2. 莞 "mats woven from rush": **withdrawn.** My suggestion was wrong.
   - Digital Daijisen's 莞 entry (kotobank 莞-469060, capture dce14a7f…) gives the plant フトイ and, as a further sense, mats woven from イ. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
   - Kanjipedia glosses い (藺) as a perennial of the rush family, イグサ科. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
   - So the mats are woven from イ, the soft rush, and "rush" is correct. Saying "フトイ" would have introduced an error.
3. 菫 勤/謹 cue: **resolved.** See new claims below.
4. 石菖 listed under 石 Common words: **withdrawn.** This is house convention for retained cards (外苑/外 in B229; 肇国/国, 落胤/落 and 束脩/束 in B228), not a defect.
5. Name usage (茅ヶ崎/茅場町/あかね/すみれ): **optional, declined.** I accept it as outside the cards' scope.

UNVERIFIED wordings, each checked against r1-unverified-wordings.json:
- 石菖, "strongly fragrant": **resolved.** Digital Daijisen describes the plant as smaller than the one it resembles and strongly fragrant. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 石菖, other names いしあやめ and せきしょうぶ: **resolved.** Digital Daijisen lists ねがらみ, いしあやめ and せきしょうぶ as other names. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 茜, 字通 on red roots and dye: **resolved.** 字通 says the plant's roots are red and are used as a dye. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 茜, Shinjigen セイ→セン: **resolved.** Kanjipedia's Shinjigen account classifies 茜 as a sound-and-meaning compound of 艸 with the sound element 西, whose セイ became セン. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 茅, 字通 on thatching: **resolved.**
  - 字通 says the grass is used to thatch roofs (the verb's 葺 is an image the captured text drops), and its [訓義] line lists the kun glosses かやふく and かやぶき. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The dropped image glyph is plausibly 葺, which the かやぶき 訓 line supports.
- 莞, 字通's borrowed "smiling" sense: **resolved, with a minor residual.**
  - 字通's third sense says the character stands for a similar-sounding character (an image the capture drops) meaning to smile or the look of smiling, which supports "taken over from a similar-sounding character". [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The lending character is an image dropped from the capture, so its identity is not confirmed. The card does not name it, so this does not matter.
- 菖, 字通 on 尚武: **resolved.** 字通 says the plant's name sounds like 尚武, which is why it came to be used in Japan. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 莞爾, Daijisen ほほえむさま: **resolved.** Digital Daijisen defines 莞爾 as the manner of smiling, giving ほほえむさま as one of its glosses. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 菫, Daijisen plant description: **resolved.** Digital Daijisen gives the plant a height of about 10 centimetres and says it has no stem above ground. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

Limit: these are short windows in hashed captures that the author located. I did not re-fetch the live pages.

**New and changed claims**
- **words/茅 example 2:** 「川原には茅が高く茂っている。」 (かわらにはかやがたかくしげっている。) — Thatching grass grows tall and thick on the riverbank.
  - The sentence is natural, and the には…茂っている existential-state pattern is idiomatic.
  - The reading is correct: 川原 is a JMdict 1590760 kanji form of かわら, and 茂る is しげる (JMdict 1533740, "to grow thickly").
  - "tall and thick" matches 高く茂る, and the seasonal claim is gone. Correct.
- **words/茅 typing_hint**, "矛 under 艹; not 萱 or 蚊帳": correct.
  - 茅 is 艹 over 矛.
  - 萱 is a valid alternative spelling of かや (JMdict 1209310; the Daijisen heading is かや【×茅／×萱】).
  - 蚊帳 is the homophone "mosquito net" (JMdict 1590620).
  - The hint gives a component cue but not the answer string. That is acceptable for an IME-selection task.
- **words/茅 Distinctive meaning**, "萱 is a correct spelling elsewhere, but the exercise does not accept it": accurate and appropriately framed. It tells the learner that 萱 is legitimate Japanese and is rejected only by the exercise.
- **kanji/菫, "墨入れ (すみいれ) or 墨壺 (すみつぼ), an ink holder":** correct.
  - Digital Daijisen's すみれ etymology says the flower's shape resembles a 墨入れ, with 墨壺 (すみつぼ) in parentheses as a gloss. Daijisen gives 墨壺 as a parenthetical gloss of 墨入れ, and "or" presents the two as names for the same object, which is faithful. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The readings すみいれ (JMdict 2835779) and すみつぼ (JMdict 1521660) are correct.
  - "ink holder" fits both the "inkpot" senses and the carpenter's ink-line tool sense of 1521660.
- **kanji/菫, 菫花色 きんかしょく:** only the script of the gloss changed, to hiragana. The reading matches Kanjipedia's キンカショク.
- **kanji/菫, 勤/謹 structure:** correct.
  - 勤 is the 堇 element with 力 on the right.
  - 謹 is 言 on the left with 堇 on the right.
  - "Same sound element as 菫, without 艹" is consistent with Shinjigen's 音符堇.
- **kanji/菖 Metadata:** adding 2138430 端午の節句 (たんごのせっく) and 1349340 尚武 (しょうぶ, "warlike spirit") matches terms the card already uses. No prose changed.
- **kanji/菫 Metadata:** adding 2835779 and 1521660 matches the new prose.

**Regressions**

Every hunk in 08-article-delta.diff is confined to the lines described above. The changes did not alter:
- the front matter beyond typing_hint;
- reading tables beyond the 菫花色 gloss;
- links;
- quiz exclusions;
- reciprocity links.

The remaining 茅 example (茅葺き) and the Dictionary line are unchanged and still consistent. I found no regressions.

**Verdicts for the changed paths**
| Path | Correctness | Scoped coverage |
| --- | --- | --- |
| kanji/菖.md | CLEAN | CLEAN |
| kanji/菫.md | CLEAN | CLEAN |
| words/茅.md | CLEAN | CLEAN |

The unchanged paths keep their r1 verdicts, CLEAN for both correctness and coverage, by identical hash: kanji/茅, 茜, 莞, 爾, 石 and words/茜, 莞爾, 石菖, 菫.

**Optional suggestions (non-blocking)**
- words/菫.md is unchanged and still says "墨入れ (すみいれ), an ink holder" without 墨壺. This is not an error, but it is now slightly asymmetric with kanji/菫. Aligning it is optional.
- In kanji/菫, "an ink holder" could say "a carpenter's ink pot (ink-line tool)", which is the sense of 墨壺 usually meant in this etymology. This is optional; the current wording is not wrong.

**Material read (complete files, in order)**

Under b230-33777f56e2f7-blind:
- shared-read-list.json
- 01-snapshot.json
- 02-articles-01.txt to 02-articles-04.txt
- 03-retained.diff
- 04-declarations.json
- 05-relevant-families-01.xml
- 05-relevant-families-02.xml
- 06-publisher-evidence.json (read in full)
- 06c-integration.json
- 08-article-delta.diff
- 09-revision-bindings.json

Under b230-33777f56e2f7-delta-evidence:
- revision-sources.json
- jmdict-entries.xml
- r1-unverified-wordings.json

Every file was read completely; none was split into ranges.

Limits:
- I made no live page fetches. The publisher wordings come from the author's short clauses in hashed captures and from the packet's publisher notes, not from live entries.
- I did not inspect the family-index, the families-*.xml files or the stroke data in this delta, because they are unchanged and outside the changed scope.
- I ran no tests.

Model: Claude Opus 5.5 (claude-opus-5.5).