docs/content-format.md lines 229-291 at base 552bab5ec40907b5f043731c5e25b06347e92c80

### Typing-only spelling hints

Use a hint when the meaning and reading do not identify the expected spelling. For example, 搾る uses `typing_hint: 扌`
and 絞る uses `typing_hint: 糸`. Explain the two components in the articles too; the cue does not make the words
interchangeable in every expression. Do not put these cues in shared `tags`, which also appear beside multiple-choice questions.

A near-synonym collision, where the shown `title` and tags fit two words and no honest distinction can be put in the title, is not
a spelling problem: do not hide it behind a cue, and use [typing alternatives](#typing-alternatives) instead. First sharpen a
meaning title when a real distinction exists, and use the smallest script cue, such as a first kana, a first character or a
component, only when the spelling really is the distinction. Do not add hints in bulk.

Declare `typing_hint` once, with a top-level unquoted key and a plain, unquoted, single-line value of 1–32 Unicode code points
after trimming surrounding whitespace. Prefer language-neutral values such as radicals: the app displays the value verbatim
after a localized "Spelling hint" caption. These characters are forbidden:

```text
[]{}'"#:&*!|>%@`\
```

Control characters, the null literals `~`, `null`, `Null`, `NULL`, and prefixes `- ` or `? ` are also forbidden.
The value is text even when it resembles a number, boolean or date. Other word-header rules still apply.

Authoring validation rejects invalid or duplicate hints. A typing-hint-aware app
([stop-cran/kanji-cards-android#153](https://github.com/stop-cran/kanji-cards-android/issues/153)) defensively drops only that hint
from an otherwise valid word. Block or multiline values still reject the whole file under the existing header rules.
Older apps ignore the new field. Updated apps show it only in Type, not in English→Japanese choices or other directions;
it changes neither answer grading nor word identity. Keep both existing word IDs and their separate review histories.

### Typing alternatives

`typing_alternatives` names other words whose spelling is also accepted when this card's Words → Type prompt is answered. Use it for
a confirmed near-synonym collision: the shown English `title` and tags fit both words and no honest distinction can be put in the
title. ちょっと declares `typing_alternatives: [少し]` and 少し declares `typing_alternatives: [ちょっと]`; each side is declared
explicitly, not inferred from their similar titles "a little; somewhat" and "a little; a bit". ちょっと also keeps a
`quiz_exclusions: [少し]` entry, declared on one card and applied in both directions, for the multiple-choice quizzes;
alternatives do not replace exclusions. First sharpen a meaning title when a real distinction exists.

Field semantics:

- Values are exact `word` IDs (the file stem under `words/`, such as 少し), not readings, titles, variant spellings such as 一寸,
  or kanji IDs.
- A declaration applies only to the declaring card's Type prompt. It changes no other quiz direction, title, tag or word identity.
- It is explicitly authored and one-directional. It is neither reciprocal nor transitive by inference: A listing B does not make
  A acceptable for B, and A→B with B→C does not make C acceptable for A. Declare each direction you intend.
- Nothing is inferred from glosses, tags, word type or shared kanji; an undeclared pair stays unaccepted however close the meanings.
- The alternative is accepted by its exact written form only. Typing just its reading is still the usual partial recall, not a
  correct answer.
- An accepted alternative is graded as a correct answer for the asked card only; the alternative's own card is not credited.
- Explain in both articles why the alternative is accepted, without implying the words are interchangeable in every context.

Declare `typing_alternatives` once, as a top-level unquoted key with an inline list, the same form as `quiz_exclusions`. Omission or
`[]` means none. Authoring validation rejects duplicate, quoted, indented or otherwise shadowed declarations, repeated entries, the
word's own ID and IDs with no word article. An alternatives-aware app
([stop-cran/kanji-cards-android#155](https://github.com/stop-cran/kanji-cards-android/issues/155)) reads it with the same
front-matter strictness as the other word-ID lists. A malformed declaration rejects only that file. A reference to a word the
source does not provide removes only the referring word, with a diagnostic naming its path and the missing IDs. If a removal leaves
other references dangling, the cleanup repeats until nothing changes; the whole source is not rejected. Authoring rejects
unknown IDs so that no removal ships. Older apps ignore the field, so there the alternative is accepted only when its title and
type are identical to the asked card's, and the article text above should not be read as a promise for those apps.

Add alternatives only after review, pair by pair, not in bulk. They do not make a pair unique against other synonyms such as 少々
and 多少.



===== words/ちょっと.md at base 552bab5ec40907b5f043731c5e25b06347e92c80 (typing_alternatives precedent named by the contract) =====

---
word: ちょっと
reading: ちょっと
title: a little; somewhat
jlpt: 5
type: wago
kanji: []
tags: [wago, adverb, conversation]
typing_alternatives: [少し]
quiz_exclusions: [少し]
---

# ちょっと - a little; somewhat

## Meaning

ちょっと means "a little," "somewhat," or "for a moment." It often reduces the apparent size of a request or softens an evaluation.

- このかばんはちょっと重いです。 (このかばんはちょっとおもいです。) - This bag is a little heavy.
- ちょっと待ってください。 (ちょっとまってください。) - Please wait a moment.

It modifies the following adjective or action without に. With a noun, ちょっとの時間 (ちょっとのじかん) means "a little time."

## How the kanji combine

The usual spelling is kana. 一寸 and 鳥渡 are rare written forms for this word; there is no need to interpret their characters literally when using everyday ちょっと.

## Synonyms and antonyms

[少し](少し.md) (すこし) is another word for a small amount or degree, and both are often translated "a little." ちょっと is typically the more casual of the two and is usually written in kana; 少し is the neutral choice, written with [少](../kanji/少.md) but also often in kana. They are not interchangeable in every expression (see the soft-refusal use below). たくさん means a lot. [しばらく](しばらく.md) means for a while, with a context-dependent duration.

**Typing quiz:** when Words → Type asks for ちょっと from the clue "a little; somewhat," 少し is also accepted, because the clue fits both words. This is a quiz convenience for that clue and does not mean the two words can replace each other everywhere.

## Distinctive meaning

ちょっと does not always measure a genuinely small amount. 明日はちょっと… (あしたはちょっと…), "Tomorrow is a bit difficult...", may function as a soft refusal even when the problem is substantial. Conversely, an abrupt ちょっと! can be a sharp call for attention; the word alone does not guarantee politeness.

Dictionary: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), entry 1163940, senses 1-3, 5 and 6.


===== words/少し.md at base 552bab5ec40907b5f043731c5e25b06347e92c80 (typing_alternatives precedent named by the contract) =====

---
word: 少し
reading: すこし
jlpt: 5
title: a little; a bit
type: wago
kanji: [少]
tags: [wago, adverb]
typing_alternatives: [ちょっと]
---

# 少し (すこし) — a little, a bit

## Meaning

少し is an adverb for a small amount or degree: 少し待ってください (please wait a little), 少し疲れました (I'm a little tired), もう少し (a little more), 少しも〜ない (not at all, with a negative).
It can also express a small number: 切手を少し買いました。 (きってをすこしかいました。) — I bought a few stamps.

## How the kanji combine

[少](../kanji/少.md) with okurigana し: すこ + し. 少し is the kun reading すこ, whereas 少ない uses すく ([少ない](少ない.md)).

## Synonyms and antonyms

- Close: [ちょっと](ちょっと.md) (a bit, casual), わずか (barely, a mere), 少々 しょうしょう (a little, polite).
- Antonym: たくさん (a lot), 多く おおく ([多い](多い.md)).

**Typing quiz:** when Words → Type asks for 少し from the clue "a little; a bit," [ちょっと](ちょっと.md) is also accepted, because the clue fits both words. This is a quiz convenience for that clue and does not mean the two words can replace each other everywhere (see the soft-refusal use of ちょっと on its own page).

## Distinctive meaning

少し is the neutral "a little"; ちょっと is more casual, and 少々 is more formal or a service word (少々お待ちください). 少し is often written in kana.

Source for the quantity use: [JMdict](https://www.edrdg.org/jmdict/j_jmdict.html), entry 1348870, sense 1.
