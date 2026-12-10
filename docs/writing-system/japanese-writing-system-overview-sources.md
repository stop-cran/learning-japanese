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

## Review and reconciliation

Three blind reviews of `915032697be5f7a7cec252d0a58154fd4c96ae7a` on the temporary branch
`review/writing-overview` used the complete article and source record. Each reviewer reported its own model;
the local runtime usage records independently matched the three selected models, with no different response family recorded.

| Facet | Model | Initial verdicts (correctness / scoped coverage / comprehensibility) |
| --- | --- | --- |
| Correctness and scoped coverage | Gemini 4 Neon (`gemini-4-neon`) | CLEAN / CLEAN / UNVERIFIED (not assigned) |
| Consistency and quiz safety | GPT-6.2 Sol (`gpt-6.2-sol`) | NEEDS FIX (one source/wording discrepancy) / CLEAN / UNVERIFIED (not assigned); navigation, manifest and quiz safety CLEAN |
| Beginner comprehensibility and scoped coverage | Claude Opus 5.5 (`claude-opus-5.5`) | UNVERIFIED (not assigned) / CLEAN / NEEDS FIX (one minor) |

- **Resolved, shared (GPT/Gemini):** “of Chinese origin” could be read as applying to every kanji. Ishida's actual claim is
  “mostly derived”; the definition now distinguishes what kanji do from where most came from. GPT classified this as a
  minor discrepancy and Gemini as optional; the same underlying observation was present in both.
- **Resolved, shared (Claude/Gemini):** the kana line changed the script of ノート, and of the literal quote *neko*,
  without making its purpose clear. It now explicitly identifies the second line as a hiragana reading, points a
  pre-kana reader to the Roman letters after the translation and distinguishes the quote from its reading. Keeping
  the illustrative reading line rather than the original katakana lets a reader compare both. Claude classified this
  as a minor comprehension issue; Gemini offered keeping the katakana as optional.
- **Optional, adopted:** Claude's suggestions to name all three spellings on the opening vocabulary card and to gloss
  the long vowel in ノート as an extra beat; GPT and Gemini's suggestion to point more precisely to the W3C quotation guidance.
  The future-article slugs remain plain text until the series linking pass, as the style sheet requires.
- **Pilot re-check (separate item, Gemini):** the definition of “particles” in `articles/kana-sounds-and-mora.md` and the
  passages that rely on it are CLEAN for correctness and scoped coverage; beginner comprehension was not assigned.
  “The ones in this article” limits the role-marking claim to は (topic), へ (direction/destination) and を (direct object),
  without making it a property of all particles. The examples, special readings and greetings are consistent with
  that wording. No change to the pilot.

All three original reviewers independently re-checked the diff through `9adc668c20cb75d849ed0e7d31f27945ebc0e985`.
Gemini confirmed correctness and coverage; GPT confirmed consistency, quiz safety, coverage and the generated manifest;
Claude confirmed beginner comprehensibility and coverage. None found an actionable regression. We kept **hiragana**
bold in the four-script list as well as at its first mention so the list can be scanned on its own. The remaining
suggestions about mentioning “script” before its formal explanation and the punctuation of the long-vowel gloss
were optional, not comprehension or correctness defects.

The [app's Markdown parser at 0f1ddcd](https://github.com/stop-cran/kanji-cards-android/blob/0f1ddcd3d932e485c597e5da98aca938e920aa5e/core/src/main/kotlin/io/github/stopcran/kanji/core/markdown/Markdown.kt)
was run on the revised Markdown. It produced three separate paragraphs in the notebook quotation, the bold linked
“kana” label, and a working relative link to the pilot. The article has no tables, charts or code blocks needing a
wide layout. This was a parser check, not an on-device visual test or a test of the app's entry point.
