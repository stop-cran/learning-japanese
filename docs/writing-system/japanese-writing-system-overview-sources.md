# Source record: Four ways to write Japanese

Article: `articles/japanese-writing-system-overview.md` ([issue #82](https://github.com/stop-cran/learning-japanese/issues/82),
article 1). References below were opened and inspected on 2026-12-10.

## Sources inspected and the claims they support

| Source | Claims supported in the article |
| --- | --- |
| Richard Ishida, [Japanese orthography notes](https://r12a.github.io/scripts/jpan/ja.html), updated 27 April 2026; also the W3C [Japanese Script Overview](https://www.w3.org/International/jlreq/jpan/) | Four scripts, including Latin; kanji largely derived from Chinese Han characters and used for word roots; kana as two sets of phonetic signs; katakana for foreign loanwords and names, sometimes emphasis; the vowel lengthener. The overview, “Word” discussion and boundary-selection discussion distinguish no regular spacing from no word structure: meaning and phrase structure give cues, and a single word can contain kanji and hiragana. |
| [Tae Kim, “Chapter Overview,” The Writing System](https://guidetojapanese.org/learn/grammar/writing), “The Scripts” | Hiragana and katakana represent the same basic sounds. Kanji in nouns and verbs, hiragana for grammar and lexical words, katakana for newer borrowings; different scripts help readers identify word divisions. We do not present kanji as necessary to recognize *every* boundary. |
| [W3C, Requirements for Japanese Text Layout](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/), discussion accompanying figs. 58–60 and the following horizontal-quotation examples; [Japanese punctuation](https://en.wikipedia.org/wiki/Japanese_punctuation), “Comma” | The glyphs 、 and 。 are a comma and full stop; 「 and 」 are paired corner brackets for quotations. The comma sets elements apart within a sentence. A particular choice of marks is not obligatory for all horizontal writing. |
| [Romanization of Japanese](https://en.wikipedia.org/wiki/Romanization_of_Japanese), opening section; [ローマ字](../../words/ローマ字.md) | Romanization represents Japanese using Roman letters, including names on signs and Japanese input on a computer. The card distinguishes the alphabet from romanized Japanese; the article uses the latter sense. Neither an English gloss nor every Latin-script string in a Japanese text is romanized Japanese. |
| Jisho.org (JMdict) entries inspected through its dictionary API: [朝](https://jisho.org/search/朝), [ノート](https://jisho.org/search/ノート), [猫](https://jisho.org/search/猫), [書く](https://jisho.org/search/書く), particles [に](https://jisho.org/search/に%20%23prt) and [と](https://jisho.org/search/と%20%23prt) | あさ “morning,” ノート “notebook,” ねこ “cat,” かく “to write”; target/location senses of に and the quoting sense of と. These are senses used in the example, not definitions of either particle in all contexts. |
| Repository word cards [ノート](../../words/ノート.md), [書く](../../words/書く.md), [猫](../../words/猫.md), [朝](../../words/朝.md), [ありがとう](../../words/ありがとう.md) | ノート in its school-notebook sense, ー lengthening ノ, and a model of ノートに + writing; く written after 書 within the same verb; lexical readings and meanings, including usual hiragana ありがとう. |
| Repository word cards [漢字](../../words/漢字.md), [仮名](../../words/仮名.md), [平仮名](../../words/平仮名.md), [片仮名](../../words/片仮名.md), [送り仮名](../../words/送り仮名.md), [振り仮名](../../words/振り仮名.md); [article 2](../../articles/kana-sounds-and-mora.md) | Script names, two kana scripts, particles and endings in hiragana, recognition-level signposts to trailing kana versus a printed reading aid. Pilot charts pair ね and ネ with ne, and point to Kana practice. |

## Approximations and editorial choices

- The notebook sentence is original. The quoted *neko* deliberately remains Latin in the text and in the English translation:
  a learner writing a word in a notebook has a reason to use actual romaji (as opposed to an English word or acronym).
  The kana line gives the *sound* of the quote and is not meant as a copy of what the writer put in the notebook.
- The English “I” and “my” fit the stated note-to-self setting, not a Japanese spelling of either pronoun.
  The time phrase, comma and the same quotation serve the punctuation section without a second set of vocabulary.
- “In the notebook” and “to the cat” render the two local uses of に; these are not interchangeable translations in all contexts.
  Spaces help readers group the kana line. No segmentation theory, layout diagram or chart is needed.
- The spelling *nooto* follows the series convention of doubling the vowel for ー; *arigatou* represents the kana spelling.

## Verified but deliberately omitted

- Ishida also lists specialized uses of katakana and discusses vertical layout. Neither a catalogue of those uses nor
  a guide to typesetting in different directions is needed to read the example.
- The romanization source describes multiple systems; comparing them and teaching actual keystrokes belong to article 6.

## UNVERIFIED and excluded

- No frequency estimate for script choice, no percentage of Japanese words written in kanji, and no claim that script
  changes find every boundary: no corpus or segmentation study was used.
- No historical dates for the scripts, and no universal rule about placing commas or full stops inside quotations.
