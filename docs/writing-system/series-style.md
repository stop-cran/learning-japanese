# Writing-system series: style sheet

Shared conventions for the six learner articles of [issue #82](https://github.com/stop-cran/learning-japanese/issues/82).
`articles/kana-sounds-and-mora.md` is the tone pilot; the other five imitate it. This sheet adds series-specific
choices on top of [the article checks](../../.github/copilot-instructions.md#article-checks) and
[content format](../content-format.md); where they conflict, those documents win.

## The six articles

Read in this order. Article 1's **Next** section lists all six in reading order. Articles 2 to 5 point to the following
article and back to the overview; article 6 points back to the overview and to the app's Kana section.

| # | Slug (`articles/<slug>.md`) | Title |
| --- | --- | --- |
| 1 | `japanese-writing-system-overview` | Four ways to write Japanese |
| 2 | `kana-sounds-and-mora` | Hiragana and katakana: sounds and rhythm |
| 3 | `dakuten-handakuten-and-small-kana` | Dakuten, handakuten, small kana and long vowels |
| 4 | `katakana-for-loanwords` | Katakana for loanwords |
| 5 | `kanji-furigana-and-okurigana` | Kanji in the whole system: readings, okurigana and furigana |
| 6 | `romaji-and-japanese-input` | Romaji and typing Japanese |

**Linking rule.** All six articles are on `main`: link to them with relative links and the article title as the link text,
for example `[Katakana for loanwords](katakana-for-loanwords.md)` (`../articles/katakana-for-loanwords.md` from a word card).
Link the whole article, without a `#fragment`: the app opens an article, not a heading. `tools/validate.py` rejects links to
missing files. Back-links from an existing word card or lesson go only where its passage is about what the article teaches:
one sentence, no mass linking. [series-integration.md](series-integration.md) lists the ones added.
The overview's front matter holds the series' one `app_entry: writing-system` marker, which the app uses as its entry
point ([format](../content-format.md#article-app-entries)): keep it when editing the overview and never copy it to another article.
Docs under `docs/` are not shipped to the app, so learner articles never link here.
Each published article also gets a row in the **Writing** section of the [article catalog](../articles.md#writing) (the
article table formerly in the README); the README section *Writing-system series* is the repository entry to the ordered series.

## Audience and depth

- An absolute beginner who reads English, at or before JLPT N5. Assume no kana in articles 1 and 2 (article 2 teaches
  the basic table); from article 3 on, assume the basic table and only what earlier articles taught.
- Answer the article's question; signpost the rest. Do not re-teach material owned by another series article or an
  existing one: rendaku and compound っ ([compound-sound-changes](../../articles/compound-sound-changes.md)), particle grammar
  ([nouns and particles](../../articles/japanese-nouns-and-basic-particles.md), [は, が and も](../../articles/wa-ga-mo-topic-and-inclusion.md)),
  verb and adjective endings ([verbs](../../articles/japanese-verb-foundations.md), [adjectives](../../articles/japanese-adjective-foundations.md)).
- No full history of writing. An origin note is at most one short section, hedged and sourced.
- Reference articles, no exercise set: the app's Kana section is the practice.

## Opening and closing pattern

1. H1 title, then one or two questions the article answers, with a real example.
2. A bold **Assumes:** paragraph: what the reader should already know and where it was taught.
3. Body sections with plain, descriptive H2 headings (they become the app's contents list).
4. `## Next`: the next article in the series, the way back to the overview, and any link that only becomes useful now.
5. `## Sources`: HTTPS links, each with the claim it supports, then one sentence on scope limits.

## Japanese, readings and glosses

These follow the dominant convention of the existing articles (for example
[verb foundations](../../articles/japanese-verb-foundations.md) and [nouns and particles](../../articles/japanese-nouns-and-basic-particles.md)).

- **Words in running text:** `漢字（かな, "gloss"）` with full-width parentheses and no space before them, as in
  `[今晩](../words/今晩.md)（こんばん, "tonight"）`. Words already in kana skip the reading. Link the word card when it exists.
  Every Japanese word gets an English gloss.
- **Romaji for pre-kana readers:** in articles 1 and 2, and wherever the point is a sound, add romaji after the kana
  (`（こんばん, konban, "tonight"）`, `こんにちは (konnichiwa)`) so a reader who cannot yet read kana sees the sound.
  If an example uses a kana not yet taught (for example a dakuten kana in article 2), say where it is explained.
- **Sentence examples:** one blockquote per example with three paragraphs: Japanese, kana reading, English translation,
  separated by `>` lines. Do **not** rely on two trailing spaces: the app's parser joins a paragraph's lines with a space,
  so older three-line examples run together on the phone. Separate examples with a blank line (a new blockquote).
  Space the kana reading after each particle phrase (`わたしは がくせいです。`), as the particle articles do.
  When the point is pronunciation, add a romaji reading after the translation: `I am a student. (Read watashi wa gakusei desu.)`
- **Line breaks:** the app joins the lines of a paragraph with a space, so never break a source line inside a run of Japanese.
- Use attested or ordinary dictionary words. Do not invent rare collocations to make a point.

## Romaji in explanations

- Romaji appears as lowercase plain text (`shi`, `kin'en`), never as the only reading of a Japanese example.
- Use **Hepburn spellings**, matching the app's Kana practice (`KanaCatalog.kt`): shi, chi, tsu, fu, ji, and
  sha, cha, ja. The app's labels are Hepburn-based, not pure Hepburn: it labels を as `wo` and ぢ, づ as `di`, `du` (it also
  accepts `ji`, `zu`), older spellings that keep those kana apart from お, じ and ず. Articles may say the labels "mostly"
  follow Hepburn, never that `wo`, `di` or `du` are modern Hepburn spellings. Comparing Hepburn, Kunrei, the 2025 Cabinet rules,
  the app's labels and IME input is article 6's job. Articles say what learners will see in the app, but explanations give the
  **sound**: particle を is "o", は "wa", へ "e".
- ん before a vowel or y is written `n'` (`kin'en`), as in modified Hepburn.
- **Long vowels are spelled kana by kana** in explanations: おう → `ou`, えい → `ei`, いい → `ii`; katakana ー doubles the
  vowel (コーヒー → `koohii`). Reason: these articles teach counting beats, and one letter group per kana keeps the beat
  count and the written kana visible. Macron spellings (`ō`, `Tōkyō`) and signage
  spellings (`Tokyo`) belong to article 6, which presents them as conventions a learner meets. The app's reading search
  accepts both (`Romaji.kt` maps ō to おう).
- Say that romaji names a kana, not its exact sound. Describe the sound for English speakers instead
  ("close to the 'ts' in 'cats'"), labelled as approximate.
- Avoid IPA in learner text. Source records may use IPA to record what a source states. For a beginner, name a consonant
  with a plain letter in quotes ("m", "ng"); slashes (/p/, as in `compound-sound-changes.md`) are for contrasting a sound
  with its spelling, from article 3 on.

## Terminology

Introduce each term in **bold** with a short English explanation on first use in each article. Established English
term names keep their macrons (gojūon, yōon); that is separate from the kana-by-kana romaji rule above. Keep these spellings:

| Term | Use |
| --- | --- |
| kana | hiragana and katakana together; plural also "kana" |
| hiragana, katakana, kanji, romaji | lowercase in prose; no macrons |
| mora (plural morae), beat | the timing unit; "beat" is the friendly synonym |
| gojūon, basic kana table | the あいうえお grid; link the 五十音 word card |
| dakuten (゛), handakuten (゜) | the marks; "voiced kana" for が and similar |
| small kana | ゃ ゅ ょ っ ぁ and similar; name the specific one |
| yōon | optional label for きゃ-type combinations, after the plain description |
| sokuon | small っ; already used in `compound-sound-changes.md` |
| long vowel, long-vowel mark ー | not "dash" |
| moraic nasal | ん; use only alongside "ん" |
| loanword | preferred to "gairaigo" in learner prose |
| furigana, okurigana | article 5; link the 振り仮名 and 送り仮名 word cards |
| on'yomi, kun'yomi | article 5 only, at overview level |
| particle | short word after a word or phrase; define on first use, scoped to the particles the article uses (not all particles mark a role) |
| Hepburn, Kunrei | The app's labels are Hepburn-based, with を `wo` and ぢ, づ `di`, `du` as older spellings; comparing systems is article 6 |

## Claims and sources

- Pronunciation and history claims need an inspected reference (phonetic description, dictionary, official rule), not memory
  or a search summary. Record them in `docs/writing-system/<slug>-sources.md`: the source, the claims it supports, and
  anything left UNVERIFIED and excluded.
- Separate rules (official spelling rules), tendencies (devoicing, roughly equal morae) and approximations (English
  comparisons). Hedge tendencies with "often", "usually", "tends to".
- Label memory aids as memory aids, never as a character's history.

## Tables, charts and narrow screens

Checked against the reader at [kanji-cards-android 0f1ddcd](https://github.com/stop-cran/kanji-cards-android/blob/0f1ddcd3d932e485c597e5da98aca938e920aa5e/app/src/main/java/io/github/stopcran/kanji/ui/MarkdownView.kt)
and its [Markdown parser](https://github.com/stop-cran/kanji-cards-android/blob/0f1ddcd3d932e485c597e5da98aca938e920aa5e/core/src/main/kotlin/io/github/stopcran/kanji/core/markdown/Markdown.kt):

- Every table column is at least 8 em wide. On a phone about 360 dp wide, **two columns fit**; three or more scroll
  sideways with a scroll hint, and more than about eight are paged. Prefer two-column tables with short cells.
- Grids whose positions matter (the kana table) go in a ```` ```text ```` code block, which keeps its layout and scrolls
  sideways. Kana and the ideographic space `　` (U+3000) share one width, so pad empty kana cells with `　`, not ASCII
  spaces. Put romaji to the right of the kana, padded with ASCII spaces. A code block has no styling or links, so explain
  its columns in prose.
- Code blocks scroll sideways **without** the scroll hint that tables get, so say in prose that a chart scrolls.
- Lists suit one-item-per-line comparisons on phones. No raw HTML.
- Link targets must not contain `(` or `)`: the app's parser ends a link at the first `)`. Percent-encode them
  (`https://en.wikipedia.org/wiki/Wo_%28kana%29`).
- Before review, read the article as the app would: table widths at 360 dp, code-block alignment, paragraph line joins
  and link targets.

## Length

About 1,200–1,800 words (8–12 KB of Markdown) per article, excluding the sources list. Split a topic rather than exceed it.
