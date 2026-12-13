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



===== words/緋色.md at base 552bab5ec40907b5f043731c5e25b06347e92c80 (B227 precedent) =====

---
word: 緋色
reading: ひいろ
title: scarlet; vivid red
type: kango
kanji: [緋, 色]
tags: [kango, noun, color]
typing_hint: ～色
quiz_exclusions: [赤, 赤い, 真っ赤, 色, 色彩, カラー]
---

# 緋色 (ひいろ) — scarlet; vivid red

## Meaning

緋色 is **scarlet**, a vivid shade of red. It is a color noun: 緋色の followed by an object tells you what color the object is.

- 白い壁に緋色の布を掛けた。 (しろいかべにひいろのぬのをかけた。) — I hung a scarlet cloth on the white wall.
- 箱を開けると、中の糸は鮮やかな緋色だった。 (はこをあけると、なかのいとはあざやかなひいろだった。) — When I opened the box, the thread inside was a vivid scarlet.

## How the kanji combine

[緋](../kanji/緋.md) (ひ) specifies the shade of [色](../kanji/色.md) (いろ), “color.” The readings are mixed: the first is an on reading and the second a kun reading. Keep the two parts audible: **ひ・い・ろ**, not ひろ.

## Synonyms and antonyms

[赤](赤.md) (あか) names red in general; 緋色 narrows it to a particular shade. [真っ赤](真っ赤.md) (まっか) emphasizes how thoroughly or vividly red something is, without naming that particular shade. None of these terms sets a precise numerical boundary between colors.

## Distinctive meaning

Use 緋色 when the shade matters, as in describing a fabric or choosing a paint. If the important distinction is simply red versus white, 赤 is enough. Compare the grammar: 緋色**の**布 (ひいろのぬの, “scarlet cloth”), but [赤い](赤い.md)布 (あかいぬの, “red cloth”).

緋 (ひ) can also mean “scarlet” by itself. In this card's spelling exercise, write the compound ending in 色: 緋色.

Dictionary: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), continuation 2026-12-01, entry 2180160, sense 1; compare entries 2857752 (緋), 2013900 (赤), 1363250 (真っ赤) and 1383240 (赤い). [Digital Daijisen, 緋色](https://kotobank.jp/word/緋色-192936); [Kanjipedia, 緋色](https://www.kanjipedia.jp/kotoba/0005845000). The examples are original.


===== words/翠玉.md at base 552bab5ec40907b5f043731c5e25b06347e92c80 (B227 precedent) =====

---
word: 翠玉
reading: すいぎょく
title: emerald
type: kango
kanji: [翠, 玉]
tags: [kango, noun, gemstone]
typing_hint: 羽 on the first kanji
quiz_exclusions: [宝石, 玉, 石, 鉱物, 碧玉]
---

# 翠玉 (すいぎょく) — emerald

## Meaning

翠玉 is an **emerald**. For everyday conversation, learn the loanword エメラルド first. Recognize 翠玉 when reading a jewelry description: it names the stone, not just its color. A written label can use エメラルド too.

- この指輪の説明には「翠玉」と書いてある。 (このゆびわのせつめいには「すいぎょく」とかいてある。) — The description of this ring says “emerald.”
- 展示されていた翠玉を、虫眼鏡でじっくり観察した。 (てんじされていたすいぎょくを、むしめがねでじっくりかんさつした。) — I took a close look at the emerald on display through a magnifying glass.

## How the kanji combine

[翠](../kanji/翠.md) contributes the green color and [玉](../kanji/玉.md) means a jewel or precious stone. The readings are すい + ぎょく. The parts suggest “green gem,” but the whole word names **one kind** of gem, not every green stone.

## Synonyms and antonyms

[宝石](宝石.md) (ほうせき) is the general word “gemstone.” 翠玉 and エメラルド name a particular gemstone within that category. [碧玉](碧玉.md) (へきぎょく) looks similar on the page but, as a mineral name, means **jasper**.

## Distinctive meaning

Do not swap 翠玉 and 翡翠 (ひすい) on a jewelry label. 翠玉 is emerald; 翡翠 in its gemstone sense is **jade**. The shared 翠 and a similar green appearance do not make the stones the same. In the spelling exercise, write the two-kanji term beginning with the character that has 羽 at the top, rather than the loanword エメラルド.

Dictionary: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), continuation 2026-12-01, entry 1653690, sense 1; compare entries 1029970 (エメラルド), 1516220 (宝石), 1509390 (碧玉) and 2869691 (翡翠). [Digital Daijisen, 翠玉](https://kotobank.jp/word/翠玉-539631) and [翡翠](https://kotobank.jp/word/翡翠-119804); [Kanjipedia, 翠玉](https://www.kanjipedia.jp/kotoba/0003761700). For a real label using エメラルド, see [Geological Survey of Japan, specimen GSJ M14677](https://www.gsj.jp/Muse/hyohon/mineral/m14677.html). The examples are original.
