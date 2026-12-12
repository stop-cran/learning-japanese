# Learning Japanese

English-language Japanese learning content: standalone articles, kanji cards, word articles, grammar practice, and
listening, reading and counter exercises. It is the content source for the
[Ensō Nihongo](https://github.com/stop-cran/kanji-cards-android) Android app, which reads this repository directly;
anyone can fork it and point the app at their fork. A Russian edition is adapted in
[learning-japanese-ru](https://github.com/stop-cran/learning-japanese-ru).

This is a growing, reviewed collection, not a complete course or an official JLPT syllabus. Level labels are editorial study
placements taken from named community sources (see the [level policy](docs/jlpt-levels.md)), and coverage claims name the
exact source set they use.

## Start here

| If you want to… | Go to |
| --- | --- |
| understand how Japanese is written | [Four ways to write Japanese](articles/japanese-writing-system-overview.md), the first of a [six-article series](#writing-system-series) |
| learn a grammar point | the [article catalog](docs/articles.md); basics begin with [verb foundations](articles/japanese-verb-foundations.md), [adjective foundations](articles/japanese-adjective-foundations.md) and [nouns and basic particles](articles/japanese-nouns-and-basic-particles.md) |
| look up a kanji or a word | `kanji/<character>.md` or `words/<word>.md`; see [Kanji cards and words](#kanji-cards-and-words) |
| tell confusable words apart | [Confusable vocabulary](#confusable-vocabulary) |
| find listening, reading or counter practice | [Listening, reading and counters](#listening-reading-and-counters) |
| contribute or review | [Working on the repository](#working-on-the-repository) |

## What is in the repository

| Folder | Content | Details |
| --- | --- | --- |
| `articles/` | Standalone English explanations (grammar, vocabulary, writing system, counters, onomatopoeia) and 23 kana notes | [Articles](#articles) |
| `kanji/`, `strokes/` | One card per kanji; stroke data generated from KanjiVG | [Kanji cards and words](#kanji-cards-and-words) |
| `words/` | One article per written word form | [Kanji cards and words](#kanji-cards-and-words) |
| `grammar/`, `curriculum/` | Contrast-focused exercise sets and the grammar prerequisite roadmap | [Grammar articles and practice](#grammar-articles-and-practice) |
| `listening/`, `audio/` | N5 listening passages with English questions | [Listening, reading and counters](#listening-reading-and-counters) |
| `listening-tasks/`, `task-audio/`, `task-images/` | Japanese-language listening task packages (N5 pool, N4 pilots) | [Listening, reading and counters](#listening-reading-and-counters) |
| `reading/` | N5 reading passages | [Listening, reading and counters](#listening-reading-and-counters) |
| `counters/` | Numbers and counters practice | [Listening, reading and counters](#listening-reading-and-counters) |
| `scenes/`, `images/` | Named onomatopoeia scene catalogs and generated WebP pictures (word scenes plus two listening illustrations) | [Onomatopoeia collection](#onomatopoeia-collection) |
| `manifest.json`, `content-language.json` | Generated file hashes and content version; the edition's base and target language | [Content format](docs/content-format.md) |
| `docs/` | Contributor documentation, source ledgers and review evidence | [Working on the repository](#working-on-the-repository) |
| `tools/` | Validators, generators and the CI checks | [Content format: Tools](docs/content-format.md#tools) |

Counts below were taken on `main` at `af174fc` (2026-12-12) and change with every batch. The
[content inventory](docs/content-inventory.md#snapshot) explains how to recount them; `manifest.json` is the source of truth
for what ships.

## Articles

`articles/` holds 113 pages: 90 learner articles and 23 [kana notes](#kana-notes). Most started as an answer to a specific
question; each says what it assumes and can be read on its own.

| Area | Articles | Starting points |
| --- | ---: | --- |
| Grammar, N5 and N4 | 36 | [verb foundations](articles/japanese-verb-foundations.md), [adjective foundations](articles/japanese-adjective-foundations.md), [conditionals](articles/japanese-conditionals.md) |
| Grammar, N3 series | 19 | [advice, certainty and partial denial](articles/advice-certainty-and-partial-denial.md), [concession and supposition](articles/concession-and-supposition.md) |
| Vocabulary | 6 | [ayashii and related words](articles/ayashii-and-related-words.md), [kaeru](articles/kaeru-change-replace-and-return.md) |
| Numbers and counters | 1 | [numbers, counters, time and dates](articles/numbers-and-counters.md) |
| Onomatopoeia | 22 | [index of 308 words](articles/japanese-onomatopoeia.md) |
| Writing | 6 | [four ways to write Japanese](articles/japanese-writing-system-overview.md) |

The [article catalog](docs/articles.md) lists every article with the question it answers.

## Writing-system series

The six Writing articles are one series on how Japanese is written. Start with
[Four ways to write Japanese](articles/japanese-writing-system-overview.md): it lists all six in reading order.
Articles 2 to 5 link to the next article and back to that overview; the last one links back to it and points to the app's
Kana practice. Every article says what it assumes and can be read on its own.
The [series style sheet](docs/writing-system/series-style.md) fixes the shared terminology, kana and romaji conventions and
link rules, and each article has a source record in [docs/writing-system](docs/writing-system). The
[integration record](docs/writing-system/series-integration.md) lists the cross-links, the word cards and lessons that link
back to the series, the independent review and what remains to check on a device.

**Status.** All six articles are published and [issue #82](https://github.com/stop-cran/learning-japanese/issues/82) is
closed. The app opens the series from its Kana section and starting guide
([kanji-cards-android#194](https://github.com/stop-cran/kanji-cards-android/issues/194), closed), using the optional
`app_entry: writing-system` marker on the overview article (see the
[content format](docs/content-format.md#article-app-entries)). The acceptance evidence is bounded Android emulator (API 35)
checks. A physical-phone check and heard-audio acceptance are **not** claimed. The list-link fix,
[kanji-cards-android#199](https://github.com/stop-cran/kanji-cards-android/issues/199), was closed on 2026-12-12 after
[kanji-cards-android#201](https://github.com/stop-cran/kanji-cards-android/pull/201) merged. The integration record's
[2026-12-12 entry](docs/writing-system/series-integration.md#2026-12-12-list-fix-landed-step-7-remains-partial) records that
fix and keeps TalkBack step 7 PARTIAL. Its evidence is API 35 emulator checks only, with speech read from TalkBack logs, not
heard, and no physical phone. Whole-article TalkBack reading order remains open in
[kanji-cards-android#200](https://github.com/stop-cran/kanji-cards-android/issues/200), and full-title speech for every
link is not established.

### Kana notes

The app's Kana section is built in (104 hiragana and 104 katakana practice cards). A **kana note** is a short article that
content attaches to some of them: pronunciation for speakers of English, a special reading, or a look-alike. The 23 notes
are `articles/kana-*.md` pages with a `kana:` front-matter line, and together they cover 159 of the 208 practice items; the
other 49 intentionally have no note. The kana study view shows a note beside its character
([kanji-cards-android#193](https://github.com/stop-cran/kanji-cards-android/issues/193), closed;
[issue #81](https://github.com/stop-cran/learning-japanese/issues/81), closed). The notes, sources and selection rules are in
[docs/kana-notes.md](docs/kana-notes.md); `articles/kana-sounds-and-mora.md` has no `kana:` line and is series article 2.

## Grammar articles and practice

Grammar articles are paired with versioned, contrast-focused exercise sets in `grammar/` for the app's Grammar section:
119 sets with 3,539 exercises. Their `jlpt` labels are grammar-only editorial estimates (Bunpro is the primary reference, with
documented JLPT Sensei comparisons), not an official syllabus, and are independent of vocabulary and kanji difficulty:
**599 N5, 973 N4, 1,139 N3, 104 N2 and four N1** among the 2,819 labelled exercises; 720 carry no label, mostly the
onomatopoeia sets. An exercise count is not a count of independent scenarios, and accepted alternatives are not independent
discrimination of every answer.

Most grammar articles belong to three level series below; earlier standalone sets (particles, conditionals, のに, listing,
formal nouns and similar) are recorded among the
[practice batches](docs/grammar-exercises.md#practice-batches-and-design-notes).

### N5 grammar series

Tracked in [issue #16](https://github.com/stop-cran/learning-japanese/issues/16). Four foundation guides (verbs, adjectives,
actions/states/time, requests/permission/rules) come first. Installments follow, from pointing and questions to explanations
and endings, plus a desire follow-up. Details: [N5 installments](docs/grammar-exercises.md#n5-grammar-series) and the
[foundations ledger](docs/grammar-n5-foundations-sources.json).

### N4 grammar series

Tracked in [issue #17](https://github.com/stop-cran/learning-japanese/issues/17). It first consolidates existing groups, then
adds installments from ability and perception to conversation endings. Details:
[N4 installments](docs/grammar-exercises.md#n4-grammar-series) and the
[consolidation ledger](docs/grammar-n4-consolidation-sources.json).

### N3 grammar series

19 articles and 905 new exercises against a frozen 220-entry Bunpro N3 denominator. Details:
[N3 series](docs/grammar-exercises.md#n3-grammar-series) and the [ledger](docs/grammar-n3-series-sources.json). The N3
content is on `main` and model-reviewed. Its ledger, recorded on 2026-11-17, lists native-speaker review, physical-phone
acceptance and an observed public sync on a device as **not performed**.

### Records and contracts

Every installment has a source ledger in `docs/`; the prerequisite roadmap (21 chapters) is
[`curriculum/grammar.json`](curriculum/grammar.json), and its ownership ledger is
[grammar-curriculum-sources.json](docs/grammar-curriculum-sources.json). The exercise contract is in the
[content format](docs/content-format.md#grammar-exercises); for authoring evidence start from the
[grammar authoring source guide](docs/grammar-authoring-sources.md). The full batch inventory, per-batch design notes and
the list of source records are in [docs/grammar-exercises.md](docs/grammar-exercises.md).

## Kanji cards and words

Kanji cards, word articles and stroke data feed the [Ensō Nihongo Android app](https://github.com/stop-cran/kanji-cards-android). The
format is described in [docs/content-format.md](docs/content-format.md); data sources are in [NOTICE.md](NOTICE.md).

| Folder | Content | Count and levels |
| --- | --- | --- |
| `kanji/` | One card per kanji: meaning, radical, readings, common words, and origin notes or explicitly labelled mnemonics | 2,180 cards: 80 N5, 166 N4, 371 N3, 374 N2, 1,189 N1 |
| `words/` | One article per written word form, including kana-only spellings: meaning, formation, synonyms, antonyms, usage | 5,942 articles; 672 N5, 636 N4, 1,625 N3, 1,739 N2, 3 N1 and 1,267 with no sourced word level |
| `strokes/` | Generated stroke data, one file per card; never edit by hand | 2,180 files |

Kanji levels follow the exact community sets named in the [level policy](docs/jlpt-levels.md), not official JLPT lists; the
revised JLPT publishes no exhaustive kanji or vocabulary syllabus. A word's `jlpt` value is independent of its kanji. The
N1 kanji expansion ([issue #60](https://github.com/stop-cran/learning-japanese/issues/60), open): 1,194 of its 1,232 source
rows have cards, and the 38 that remain are all name-use kanji. Re-derive such counts from `origin/main` before relying on
them.

### Content inventory

Coverage by level, the N2 and N1 expansions, source snapshots and the superseded 2,045-card publication checkpoint are in
the [content inventory](docs/content-inventory.md), which also shows how to recount from `manifest.json`.

## Listening, reading and counters

### N5 listening

`listening/` and `audio/` hold 36 original passages (26 dialogues, ten monologues) with 108 English multiple-choice
questions and about 20m15s of audio. Each has transcript, translation, explanations and vocabulary tips. The recordings use
Microsoft Azure Speech stock Japanese voices at mildly slower -10% or -5% rates; the
[casting rule](.github/instructions/listening-authoring.instructions.md) and [voice catalog](tools/listening_voices.json)
match voices to each speaker's apparent age, gender and role. They are synthetic speech, not human actors, and each exact
final recording was listened to and approved against its questions. The
[2026-12-08 voice recast](docs/listening-n5-expansion/voice-recast-2026-12-08.json) re-recorded 12 passages under that rule
with unchanged scripts and rates; the owner re-approved them after listening, and no physical-device playback was observed.
Two optional contextual illustrations show unselected classroom and reception settings. These are N5-oriented learning
materials, not official JLPT items. See the [authoring and approval contract](docs/listening-n5.md), the
[expansion coverage ledger](docs/listening-n5-expansion/coverage.json), and the
[audio](docs/listening-n5-expansion/audio-generation.json) and [image provenance](docs/listening-n5-expansion/images.json).
PCM caches and Azure configuration do not belong in this repository.

### Listening tasks

`listening-tasks/`, `task-audio/` and `task-images/` hold 40 Japanese-language task packages: 28 scored and four
worked-example N5 tasks, plus eight N4 pilots, with 128 recordings and 11 illustrations. They are published for owner
testing under explicit authorizations; general-release device and media acceptance is still pending, and the full N4 pool is
not done. See the [task contract](docs/listening-tasks.md), the [N4 profile](docs/listening-n4.md) and the
[scoped authoring instructions](.github/instructions/listening-authoring.instructions.md).

### Reading

`reading/` holds three N5 passages (*Momotaro*, *The Community Garden*, *A Letter for Grandmother*), each with eight
sections and 20 questions. Authoring record: [docs/reading-n5.md](docs/reading-n5.md); format:
[content format](docs/content-format.md#reading). They are not runtime clearance or JLPT certification.

### Numbers and counters

`counters/` holds 140 files (40 legacy v1 suffix files and 100 v2 whole-expression files), mostly N5 to N3 by their editorial
`level`: 22 N5, 33 N4, 84 N3, and one N2 file (`mon.json`, 問 for questions on tests and quizzes). See [N5](docs/counter-n5.md),
[N4](docs/counter-n4.md) and [N3](docs/counter-n3.md) (whose physical-phone acceptance is recorded as incomplete) and the
companion [article](articles/numbers-and-counters.md).

## Onomatopoeia collection

The [308-word index](articles/japanese-onomatopoeia.md) preserves the first 100 and adds a
[second 100](articles/japanese-onomatopoeia.md#second-100-word-cards), grouped by everyday situation, with later additions
listed separately and guides for each family (see the [catalog](docs/articles.md#onomatopoeia)). Cards carry the
`onomatopoeia` tag, a broad `giongo`, `giseigo` or `gitaigo` category and a form tag where applicable; these tags are not new
word types or JLPT levels. The app has an Onomatopoeia stack with the normal word quizzes, and eligible named scenes
(`scenes/`, `images/`) support picture-to-word and word-to-picture quizzes. See the
[collection and source notes](docs/onomatopoeia.md).

### Generated images

The word-scene pictures are AI-generated, text-free by design, and each illustrates one selected use, not every sense;
earlier batch acceptance does not cover later additions. Generation, compression and acceptance details are in the
[onomatopoeia notes](docs/onomatopoeia.md#app-use-and-generated-images-summary-moved-from-the-readme) and the
[named-scene provenance](docs/onomatopoeia-scene-images.json).

## Confusable vocabulary

The [candidate inventory](docs/confusable-words.md) collects overlapping meanings, misleading English glosses,
similar forms, false friends, and other easy-to-conflate cases for future comparison articles. It is a working list with
provisional notation and links to existing material, not yet a complete usage reference or new app metadata.

## Working on the repository

Guidance for contributors and reviewers:

| Document | Covers |
| --- | --- |
| [Writing and review guidance](.github/copilot-instructions.md) | Review report format, article checks, evidence, independent review, large expansions, N1 batches, publishing |
| [Content structure](.github/instructions/content-structure.instructions.md) and [listening authoring](.github/instructions/listening-authoring.instructions.md) | File layout, card and article rules; listening exercise authoring |
| [`.github/agents/`](.github/agents/) | Read-only reviewer profiles (accuracy, comprehension, consistency) |
| [REVIEW.md](REVIEW.md) | Review process, reusable lessons and per-batch review records |
| [Content format](docs/content-format.md) | The contract for every content type |
| [Level policy](docs/jlpt-levels.md) and [grammar source guide](docs/grammar-authoring-sources.md) | Level sources, exceptions and authoring evidence |

To validate a change, install `pyyaml pillow requests fonttools svgpathtools==1.8.0` and run what CI runs
([`validate.yml`](.github/workflows/validate.yml)):

```text
python -m unittest discover -s tools -p "test_*.py"
python tools/validate.py
python tools/check_content_budget.py
python tools/grammar_vocabulary.py check
python tools/build_manifest.py        # commit the regenerated manifest.json with the content change
python tools/content_packages.py check
```

`manifest.json` is generated and CI fails when it is stale. Edits only to validators, tests or `docs/` leave it unchanged.

### Delivery to the app

The same runtime content reaches the app in two ways: the legacy source ZIP that GitHub generates for a commit, and
commit-bound content packages.

#### App archive packaging

GitHub source ZIPs omit `.github/`, `docs/` and `tools/` using `.gitattributes` `export-ignore`. Those contributor
instructions, source ledgers, review evidence and tools remain in Git and clones; no runtime content or manifest entry is
excluded. Use a clone, not a source ZIP, when contributing or inspecting the complete audit trail.
`python tools/check_content_budget.py` checks the exportable tree: it rejects exclusions of the manifest or any manifested
runtime file, per-file import limits and the 20 MiB listening-task media budget, and only **warns** when the legacy
single-archive guards are exceeded (18,000 entries, 62 MiB retained, 42 MiB compressed, 80 MiB inflated; `--strict-legacy`
makes them fail). Current apps (Android `7b547e9` or later) download the commit-bound content packages instead. The verified
public ZIP for `af174fc` ([CI run 48991765845](https://github.com/stop-cran/learning-japanese/actions/runs/48991765845))
has 11,766 entries and 61,168,253 retained bytes, with no warnings. A local run of the tool on this draft's Windows working
tree reads 61,832,261 retained bytes instead, because that checkout has CRLF line endings (`core.autocrlf=true`) while
GitHub's ZIP keeps LF. The full contract, both measurements and the N1 capacity history are in
[docs/app-archive-packaging.md](docs/app-archive-packaging.md).

#### Content package releases

Content packages are bounded, commit-bound archives plus an `index.json`, published as GitHub Release assets that clients
verify against `manifest.json` at the pinned commit. After the `validate` job passes on a push to `main`, the
`publish-packages` job builds, verifies and publishes the release `content-<commit>`; pull requests only run
`python tools/content_packages.py check`. The format is in [docs/content-packages.md](docs/content-packages.md) and the
publication steps, trust model and failure behavior are in its
[publication workflow](docs/content-packages.md#publication-workflow-content-releases).

## Sources and licensing

Original articles and cards are licensed [CC BY-SA 4.0](LICENSE); `strokes/` derives from KanjiVG and stays under CC BY-SA 3.0.
Readings, stroke counts, radicals and word data are checked against KANJIDIC2 and JMdict; [NOTICE.md](NOTICE.md) lists every
source, license and snapshot. Level sources and exceptions are in [docs/jlpt-levels.md](docs/jlpt-levels.md).

## Approach

- Keep each article independently readable, with a short explanation of the central distinction.
- Write explanations in English; retain Japanese spellings and examples, with English translations.
- Distinguish useful learning shortcuts from strict grammatical or semantic rules.
- Note differences in register, context, and classification where they matter.
- Link to references for further study. Some source material is in Japanese even though the articles are in English.

The notes focus on practical understanding rather than exhaustive coverage. Examples illustrate particular uses; their translations are not intended as universal replacements for the Japanese expressions.

For contributors and reviewers, see the [writing and review guidance](.github/copilot-instructions.md) and [REVIEW.md](REVIEW.md).
