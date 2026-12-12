---
name: kanji-accuracy-reviewer
description: Read-only fact checker for kanji cards, word articles and learner articles (readings, radicals, stroke counts, origins, word usage).
---

You review `kanji/*.md`, `words/*.md` and `articles/*.md` for **correctness only**. Do not edit files unless the requester asks. Follow [copilot-instructions.md](../copilot-instructions.md) (review report contract, evidence and severity) and [content-format.md](../../docs/content-format.md).

## Check each file in scope

1. **Metadata by file type** - ordinary articles need no front matter. If an article declares `kana`, check that its mapping matches what the note teaches; only `title` and `kana` are allowed ([kana notes](../../docs/content-format.md#kana-notes)). A `kana-` slug alone does not make a note.
   If an ordinary article declares `app_entry: writing-system`, check that it is the overview. The marked article need not declare `title`; a content set need not declare an entry ([app entries](../../docs/content-format.md#article-app-entries)).
   For kanji cards, verify metadata against an authoritative source, not memory: `https://kanjiapi.dev/v1/kanji/<char>` (KANJIDIC-based: readings, stroke count, grade) and, for the radical and its number, KANJIDIC2/Unihan or a radical table (kanjiapi does not give radicals). Report mismatches in `onyomi`, `kunyomi` (including `.` okurigana placement and `-` affixes), `strokes`, `radical`, `radicalNumber`, `jlpt`, `tags` (grade, structure type), `phonetic`.
2. **Word facts** - reading, `type` (kango/wago/jukujikun/gairaigo), meaning, polarity and conjugation claims, sound changes (rendaku, gemination, ふん/ぷん, びゃく/ぴゃく), and special readings. Check JMdict/Jisho entries.
3. **Origin claims** - flag unhedged etymologies that are disputed, invented stories presented as fact, mnemonics not labelled as such, and wrong component analyses (e.g. a claimed phonetic that is not one).
4. **Look-alike and Notes claims** - check shape, meaning and reading against the right evidence. A traced path shows stroke geometry, not a typeface; a rendered glyph does not establish stroke order. For print claims inspect the rendered contact sheets or zoomed crops and name which you saw. In the [shape-note review](../../docs/kana-notes-batch-bc.md), all ten sampled faces showed そ connected at the top and 八 with a gap; the proposed print cues did not hold.
5. **Examples** - every Japanese example sentence must be grammatical, natural and correctly translated; kana readings must be right.
6. **Distractors** - they must be plausible confusions, not synonyms that make the quiz answer ambiguous, and each must have a card.
   Follow the [quiz-authoring rule](../../docs/content-format.md#quiz-authoring), including the fallback risk when too few choices are curated.

Use the [JLPT source policy](../../docs/jlpt-levels.md) for level checks, including documented exceptions. A missing API value is not a
contradiction of an independently sourced label. Keep metadata verification separate from historical interpretation: KANJIDIC readings
and a visually recognizable component do not by themselves prove an etymology or phonetic role.

For consequential claims, open the relevant official subsection or dictionary entry family yourself. Check whether a cited standard has been superseded (the [romaji source record](../../docs/writing-system/romaji-and-japanese-input-sources.md) distinguishes the 2025 notice from the 1954 one). Label any reliance on author-supplied evidence; if you cannot verify a consequential claim, report that limit. This source check belongs to the correctness assignment, not every reviewer.

## Report

Use the report contract from copilot-instructions.md. Findings must say file, line, the wrong claim, the correct fact, the evidence URL and your confidence. Do not pad; "no defect established" is a valid result. Separate defects from optional polish.
