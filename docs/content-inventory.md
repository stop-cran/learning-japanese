# Content inventory: kanji cards, word articles and level sources

This page holds the detailed inventory of the kanji, word and stroke collections and where their level sources are
recorded. The [README](../README.md#kanji-cards-and-words) keeps a short overview and links here. Format rules are in the
[content format](content-format.md); the level policy and its documented exceptions are in
[jlpt-levels.md](jlpt-levels.md).

## Snapshot

Counted on `main` at `af174fc` (2026-12-12, `contentVersion` `3511f72ed24a6dd7`). These figures change with every content
batch; recount rather than trusting them.

| Collection | Count | Level labels |
| --- | ---: | --- |
| `kanji/` cards | 2,180 | 80 N5, 166 N4, 371 N3, 374 N2, 1,189 N1 |
| `strokes/` files | 2,180 | one per card |
| `words/` articles | 5,942 | 672 N5, 636 N4, 1,625 N3, 1,739 N2, 3 N1 and 1,267 without a sourced word-level label |
| `articles/` | 113 | 23 are kana notes; see the [article catalog](articles.md) |

The manifest's `files` map holds 10,674 entries (kanji, words, articles, strokes, counters and grammar sets). To recount the
folders and manifest sections:

```text
python -c "import json,collections;m=json.load(open('manifest.json',encoding='utf-8'));print(dict(collections.Counter(p.split('/')[0] for p in m['files'])));print({k:len(v) for k,v in m.items() if isinstance(v,dict)})"
```

Level labels are the `jlpt` front-matter values (kanji cards and word articles). Count them from the files; no tool
reports them.

### N1 kanji expansion state

The frozen scope of [issue #60](https://github.com/stop-cran/learning-japanese/issues/60) (still open) is 1,228 additions to
the 985-card baseline, plus four source members that already had cards. Matching `docs/n1-sources/source-index.json`
(1,232 source rows) against `kanji/` on this snapshot, **1,194 rows have cards and 38 do not**. That agrees with the
newest ledger, [batch 236](n1-sources/batch-236-progress.json). Its `acceptedBaselineAccounting` records the state before
the batch: 1,185 of 1,228 additions delivered (1,179 N1 plus six deliberately kept at N2), with 43 remaining, all name-use
kanji. The batch then publishes five more (阿, 霞, 靖, 鞠, 頌), and its post-publication `accounting` records 1,190
delivered and 38 undelivered. A ledger is not proof of publication: take the current state from `origin/main`, as the
[N1 batch rules](../.github/copilot-instructions.md#n1-kanji-batches) require, and see the
[N1 authoring notes](n1-authoring-notes.md). The six N2-placed members are explained under
[N3/N2 supplementary study placements](jlpt-levels.md#n3n2-supplementary-study-placements).

## Kanji cards (`kanji/`)

One card per kanji: meaning, radical, readings, common words, and origin notes or explicitly labelled modern-shape mnemonics.
The deck covers all 79 N5, 166 N4, 367 N3 and 367 N2 kanji in the selected [kanjiapi.dev](https://kanjiapi.dev) community sets.
分 is a documented N5 exception. The [N2 expansion](n2-review.md) added 365 cards
to the two existing N2 cards in twenty-four 15-card batches and a final five-card batch.
All 25 batches have independent GPT/Claude review and reconciled reports, including changed-passage confirmations.
These community level sets are not official JLPT kanji lists.
The `starter` tag identifies the original 118-card cohort, not the later expansions.
The [N1 kanji expansion](n1-authoring-notes.md) is described above.

## Word articles (`words/`)

One article per written word form: native words, Sino-Japanese compounds and loanwords, including kana-only spellings.
Articles explain meaning, spelling or formation, synonyms, antonyms and usage distinctions.
The selected community vocabulary list's 684 N5 and 640 additional N4 rows are covered by 1,308 articles:
924 new articles and 384 reused ones. Multiple source readings can share an article.
Its 1,730 additional N3 rows are covered by 1,698 articles: 1,490 new and 208 reused from the preceding collection.
The level indexes overlap where an existing article teaches an additional reading or meaning.
The [N2 vocabulary expansion](n2-vocabulary-review.md) covers all 1,812 further
source rows with 1,793 articles: 1,669 new and 124 reused. All 91 batches have sequential
independent GPT/Claude reviews, reconciled findings and post-review confirmations.
Word and applicable existing N2 kanji cards link reciprocally; the
[completion audit](n2-vocabulary-completion-audit.json) records the exact coverage and limits.
The N1 kanji batches add supporting words when an existing article does not teach the needed spelling,
reading and sense. Their vocabulary levels are not inferred from kanji membership.

Source-covered word articles carry their own `jlpt` metadata: 672 N5, 636 N4, 1,625 N3, 1,739 N2 and three N1 articles, independently of the kanji they contain.
This article-level label does not assign every subsidiary sense or reading to that level. The remaining 1,267 articles
have no sourced word-level label (an earlier README revision counted 664, before later additions such as the N1 support
words, which by rule carry no JLPT level). In particular, the pinned list's N1 labels for くらい and だけ are not recommendations to postpone these basic particles.
Vocabulary-aware app versions use explicit levels first and retain kanji-based inference only when the
field is absent; older versions ignore word-level metadata. N4 study includes N5; N3 study includes both.
Known ambiguous word pairs are marked with [`quiz_exclusions`](content-format.md#word-article);
these require an exclusion-aware app version and do not imply that every possible ambiguity has been identified.

The 308 onomatopoeia-tagged word cards are described in the [onomatopoeia collection notes](onomatopoeia.md).

## Stroke data (`strokes/`)

Generated stroke data, one file per kanji card, converted from KanjiVG. Never edit by hand; validate with
`python tools/validate.py` and regenerate missing files with `python tools/generate_strokes.py`.

## Level sources and snapshots

The revised JLPT does not publish exhaustive kanji or vocabulary syllabi. Level coverage here means the exact named community set,
not a guarantee about every examination question or a complete beginner curriculum.
See the [level-source policy](jlpt-levels.md) and the [N4](n4-source-snapshot.json) and
[N3](n3-source-snapshot.json) kanji source snapshots. The
[N5/N4 vocabulary snapshot](n5-n4-vocabulary-snapshot.json) and
[source-row index](n5-n4-vocabulary-sources.tsv) preserve the pinned list, spelling normalizations, corrected dictionary identities
and sense qualifications.
The separate [N3 vocabulary snapshot](n3-vocabulary-snapshot.json) and
[source-row index](n3-vocabulary-sources.tsv) extend that same pinned list and dictionary snapshot.
The [N2 vocabulary snapshot](n2-vocabulary-snapshot.json) and
[source-row index](n2-vocabulary-sources.tsv) cover its N2 rows using the later 2026-10-21 dictionary snapshot.
The [article-subject snapshot](article-subjects-source-snapshot.json) records the six additional kanji,
17 new word cards, and reuse of 訳 for わけ, including dictionary-reading caveats and the 妖 level exception.
作家 is shared with the N3 vocabulary expansion, so merging these additions adds 16 distinct word cards to that collection.

## Historical publication checkpoint

At [published commit `1790fe151075`](https://github.com/stop-cran/learning-japanese/commit/1790fe15107584831b73ce46b41a573937fd4602),
the release contained **2,045 kanji cards, 2,045 stroke files and 5,808 word articles**.
Of the 1,228 planned additions, **1,055** had cards: 1,049 labelled N1 and 6 deliberately
[taught at N2](jlpt-levels.md#n3n2-supplementary-study-placements). The four original source members
and the separate 妖 exception are not additions. Study levels across the whole collection:
80 N5, 166 N4, 371 N3, 374 N2, 1,054 N1.
See the [manifest](../manifest.json) and [publication checkpoints](https://github.com/stop-cran/learning-japanese/issues/60).
That checkpoint is superseded by the [snapshot](#snapshot) above.
