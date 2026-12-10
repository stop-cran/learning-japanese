# Source record: Kanji in the whole system: readings, okurigana and furigana

Article: `articles/kanji-furigana-and-okurigana.md` ([issue #82](https://github.com/stop-cran/learning-japanese/issues/82),
article 5). Sources opened on 2026-12-10; card and article checks were against `417f8745109c8de073ff30716f0253b56c9b68f4`.

## Sources inspected and the claims they support

| Source | Claims supported in the article |
| --- | --- |
| [Tofugu, On'yomi and Kun'yomi](https://www.tofugu.com/japanese/onyomi-kunyomi/), history, multiple readings, on/kun compounds and vocabulary sections | Kanji were used both for native words with a matching meaning and with readings adapted from historical Chinese. Readings borrowed at different times or places and several related native words can give one character multiple readings. Two-kanji compounds often use on'yomi, but some use kun'yomi. Katakana for on and hiragana for kun in dictionaries is a labeling convention. |
| KANJIDIC2 via Kanji API: [食](https://kanjiapi.dev/v1/kanji/食), [高](https://kanjiapi.dev/v1/kanji/高), [山](https://kanjiapi.dev/v1/kanji/山); the three corresponding `kanji/` cards, especially their **Readings** rows | 食: on ショク, kun た.べる (食べる versus 食事); 高: on コウ, kun たか.い (高校 versus 高い); 山: kun やま (山 and 山道). The dot separates kana written by the kanji from okurigana on the cards. It is not part of the Japanese spelling. Only the readings used in the article are taught. |
| JMdict via Jisho's exact word entries: [食べる](https://jisho.org/word/食べる), [食事](https://jisho.org/word/食事), [高い](https://jisho.org/word/高い), [高校](https://jisho.org/word/高校), [山](https://jisho.org/word/山), [山道](https://jisho.org/word/山道) | たべる "eat", しょくじ "meal", たかい "high; expensive", こうこう "senior high school", やま "mountain", やまみち "mountain path". Spelling/reading pairs and relevant senses checked using `jisho.org/api/v1/search/words` as well. 山道 also has other readings: the lesson uses やまみち, not a rule for every occurrence. The entry for 食べる places た on 食 and leaves べる in the base text. |
| [Nipponica, 送り仮名](https://kotobank.jp/word/送り仮名-40106); Agency for Cultural Affairs, 送り仮名の付け方 [rule 1](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/okurikana/honbun01.html) and [rule 4](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/okurikana/honbun04.html); JMdict via Jisho, [送り仮名](https://jisho.org/word/送り仮名), [休み](https://jisho.org/word/休み) | Okurigana are the trailing kana completing a mixed spelling, not all kana after a kanji. Rule 1 treats inflecting words, with exceptions and variants; rule 4 treats nouns derived from inflecting words. べ stays in 食べる and 食べた, and やすみ "rest; day off" has final み, so "okurigana" is not synonymous with "letters that change". |
| [W3C Internationalization, What are ruby annotations?](https://www.w3.org/International/questions/qa-ruby.en); JMdict via Jisho, [振り仮名](https://jisho.org/word/振り仮名) | Ruby means a small annotation attached to base text; a common use is to show a Japanese reading in kana. Typical position above horizontal writing or to the right of vertical writing; use in children's and learners' materials and for unfamiliar characters or ambiguous names. W3C's group-ruby example shows きょう with 今日 as a unit. |
| [熟字訓, Japanese noun sense](https://en.wiktionary.org/wiki/熟字訓#Japanese); JMdict via Jisho: [今日](https://jisho.org/word/今日), entry 1579110, and [大人](https://jisho.org/word/大人), entry 1414170 | The definition supplies both examples of jukujikun. JMdict flags the specific readings きょう "today" and おとな "adult" as gikun or jukujikun. It does not mark every reading of those spellings as special. The こんにち-only "nowadays" sense is not taught here. |
| Repository word cards: 食べる, 食事, 高い, 高校, 山, 休み, パン, 今日, 大人, 送り仮名, 振り仮名; JMdict via Jisho, [パン](https://jisho.org/word/パン) | Readings, glosses and the distinction between printed guide and inline spelling. 食べる and 高い give the actual forms. パン is a whole kana-written word, "bread"; パンを食べます occurs in the card's breakfast sentence. 送り仮名 and 振り仮名 are the two reusable terminology pages. |
| [Verb foundations](../../articles/japanese-verb-foundations.md), "Plain and polite"; [adjective foundations](../../articles/japanese-adjective-foundations.md), "Time and negation"; [nouns and basic particles](../../articles/japanese-nouns-and-basic-particles.md), particle table | The first gives 食べる, 食べた and 食べない together. The second explains final い becoming かった for the plain past of an い-adjective; it uses 安い, so the exact 高い example is checked separately on its word card. The particle table identifies を as marking what is eaten with "eat". |
| Android reader at `0f1ddcd3d932e485c597e5da98aca938e920aa5e`: [saved Reading default](https://github.com/stop-cran/kanji-cards-android/blob/0f1ddcd3d932e485c597e5da98aca938e920aa5e/app/src/main/java/io/github/stopcran/kanji/data/TextReadingData.kt#L25-L40), [Reading screen toggle and lookup](https://github.com/stop-cran/kanji-cards-android/blob/0f1ddcd3d932e485c597e5da98aca938e920aa5e/app/src/main/java/io/github/stopcran/kanji/ui/TextReadingScreen.kt#L115-L135), [UI test](https://github.com/stop-cran/kanji-cards-android/blob/0f1ddcd3d932e485c597e5da98aca938e920aa5e/app/src/test/java/io/github/stopcran/kanji/ui/TextReadingUiTest.kt#L61-L81) | A new Reading capture defaults to no furigana, **Show readings** enables available annotations, and marked vocabulary has lookup even in hidden mode. The choice is saved per capture, not reset each time an existing text is reopened. A separate Android-source session checked this revision, running the Reading UI toggle test, two repository tests and three ruby-alignment tests. This is the Reading section, not all app screens. |

## Approximations and editorial choices

- "Kanji often gives you the core meaning; kana often shows the grammar" is a first-pass reading aid, not a
  definition of either script. The bread sentence gives all-kana vocabulary, a particle outside the verb and
  kana inside the verb. パンを食べた is an ordinary example composed for this article. "I" supplies a natural
  English subject; it does not translate an explicit Japanese pronoun.
- "Learn words, not lists of readings in isolation" is study advice, not a measured learning-outcomes claim.
  The word and kanji links have different purposes: the three kanji cards show individual reading rows; the
  word cards give a complete spelling, reading and sense. Only the two terminology cards receive backlinks.
- The cover-the-small-た comparison describes real reading placement without attempting fake ruby alignment
  in Markdown. The learner article uses no table, diagram or raw HTML. The Japanese sentence, reading and
  translation are distinct quoted paragraphs.

## Verified but deliberately omitted

- Alternative readings of 今日 and 大人, the remaining readings on the three kanji cards, regional history of
  particular on'yomi, and detailed spelling exceptions. The examples concern the named word and sense only.
- Non-pronunciation uses of ruby and its technical layout categories. Only the guide for a kanji and for a
  group of kanji is relevant here.

## UNVERIFIED and excluded

- No frequency percentage for on readings in compounds and no promise about the readership or age at which
  a publisher will or will not supply furigana.
- The names, dates and routes of individual historical borrowings were not checked against specialist sources;
  none is assigned to a particular example.

## Review and reconciliation

The three independent reviewers received the complete article at `13f541b9b793738338bf46e703dad482b69f4d82`
on the temporary `review/kanji-furigana-okurigana` branch, with the same rubric and source access.

| Assigned facet | Actual model | Initial verdicts: correctness / scoped coverage / comprehensibility |
| --- | --- | --- |
| Correctness | Claude Opus 5.5 (`claude-opus-5.5`) | CLEAN / CLEAN / UNVERIFIED (not assigned) |
| Consistency and quiz safety | GPT-6.2 Sol (`gpt-6.2-sol`) | NEEDS FIX (linked-card wording) / CLEAN / UNVERIFIED (not assigned) |
| Comprehensibility | Gemini 4 Neon (`gemini-4-neon`) | UNVERIFIED (not assigned) / NEEDS FIX / NEEDS FIX |

- Comprehensibility: the pilot does not teach all the marked/small kana the article uses, and the term
  “dictionary form” assumed a grammar prerequisite. Added the article 3 prerequisite and used the actual
  spelling 食べる instead of the technical label.
- Comprehensibility (optional): identified the particular on and kun rows as examples rather than the
  only rows; made the object particle and verb ending easier to distinguish in the bread sentence.
- Correctness (optional): distinguished the observable fact that べ is visible in three forms from
  any grammatical analysis of what belongs to the inflectional ending. Kept the noun example to show
  that okurigana are not a tense marker. Changed “a new reading” to “a new text” to distinguish the
  Reading feature from the pronunciation of a character.
- Consistency: `kanji/食.md` correctly labels its readings, but its pre-existing Notes call 食べる
  “polite, neutral”, blurring the distinction between neutral vocabulary and polite *form*.
  The new article explicitly distinguishes plain 食べる from polite 食べます, matching the verb lesson.
  The underlying card wording was reported separately rather than edited under this assignment.
  No quiz key, distractor, title or other metadata changed. Added the optional link for を; the bread
  sentence and the noun example already distinguish endings from separate kana words.

The launch selections match the model fields on the reviewers' tool and assistant-message events,
including the delivery of the reports; no family discrepancy was observed.

The original reviewers rechecked the actual diff to `c2e76ae7b3afd8a87737f007d1a5773c1f1998f0`.
Claude confirmed both optional items resolved and correctness/coverage CLEAN; GPT confirmed the
article-level distinction resolved and correctness/coverage CLEAN, separate from the inherited 食 card.
Gemini confirmed the prerequisite, dictionary-form terminology and both optional clarity edits
resolved, with coverage CLEAN. Gemini and GPT both noted one new count ambiguity: after adding polite
食べます the bullet showed four forms but referred to “all three”. The integrated wording refers to
“all of these forms” instead. Both reviewers checked the one-line diff against final article blob
`21a34d3b49e4328a5cbb5b6285f7b3be7f884091` and marked the count issue **resolved**; Gemini's final
coverage and comprehensibility verdicts were both CLEAN. No open finding remains in the article.

### Narrow-screen reader evidence

The Android source-check session rendered the initial review article (Git blob `86c15060fb34a64939ab2362bc7349a6e9eae5cb`)
with the actual Android Markdown parser and document screen at `0f1ddcd3d932e485c597e5da98aca938e920aa5e`.
In a 360 × 800 dp API 28 Robolectric viewport at font scale 1.0, the 328 dp body showed the bread sentence,
its kana reading and the translation on separate lines, each in its own text node. All 38 blocks scrolled
into view; no escaped styling markers, measured overflow or ellipsized lines. All 17 repository links
resolved and dispatched the expected destination on simulated touch. Nine external links parsed as web
links. A screenshot capture timed out; the successful rerun measured layout and touches, not pixels.
This did not test a release APK, a physical phone, every font scale or the app's series entry point.
The numerical results describe that snapshot only; they do not include the later particle-article link.
