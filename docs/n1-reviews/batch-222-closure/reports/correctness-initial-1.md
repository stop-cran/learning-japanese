B222 blind correctness + scoped-coverage review — candidate b95991ebb5e6188a12f9226590e836140415ae68 (parent 6b216f6467b5a6922f0a040dabd8bd0c36be4ef2). Read-only; nothing edited or published; no other reviews or writer rationale opened.

OVERALL: Correctness CLEAN. No blocking or medium findings. Two low-severity provenance/wording items and some optional polish.

VERDICT TABLE (correctness / scoped coverage)
| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/皓.md | CLEAN | CLEAN |
| kanji/眸.md | CLEAN | CLEAN |
| kanji/碧.md | CLEAN | CLEAN |
| kanji/碩.md | CLEAN | CLEAN |
| words/明眸皓歯.md | CLEAN | CLEAN (one low provenance item, F1) |
| words/紺碧.md | CLEAN | CLEAN |
| words/碩学.md | CLEAN | CLEAN (optional wording, O1) |
| kanji/学.md (changed ガク row: 碩学 link + metadata ID) | CLEAN | CLEAN |
| kanji/明.md (changed メイ row: 明眸皓歯 link + metadata ID) | CLEAN | CLEAN |
| kanji/歯.md (changed シ row: 明眸皓歯 link + metadata ID) | CLEAN | CLEAN |
| kanji/紺.md (コン row + Common words: 紺碧; metadata reflowed) | CLEAN | CLEAN |

FINDINGS
F1 — Low. Path: words/明眸皓歯.md, the origin/history note (Du Fu 「哀江頭」, recalling Yang Guifei after her death).
- Consequence: the claim is correct, but the "after her death / 楊貴妃" detail rests on Kotobank's 四字熟語を知る辞典 section. 04-declarations.json declares only the Daijisen and Nikkoku headings. Daijisen and Nikkoku support the 杜甫「哀江頭」 attribution and the "the beauty herself" sense, but do not name 楊貴妃.
- Remedy: add the 四字熟語を知る辞典 heading/context URL for 明眸皓歯 to the declarations, or trim the Yang Guifei detail to what Daijisen/Nikkoku support.
- Evidence (fresh): Kotobank 明眸皓歯 page. Daijisen 【明×眸×皓歯】 cites 杜甫「哀江頭」. Nikkoku cites 哀江頭詩 and gives the "that person" sense. 四字熟語を知る辞典 explains the line laments 楊貴妃, after both she and Xuanzong had died. The article's narrower "after her death" is accurate.
- Confidence: high.

F2 — Low, resolved; recorded for the record. The quiz exclusion between 紺 and 碧 runs one way only: 碧 and 紺碧 exclude 紺, but 紺 does not exclude 碧 or 紺碧.
- Gate evidence shows no collision in either direction:
  - gate-word_quiz: 紺碧 is never drawn into 紺's meaning quiz; "excluded from the other side: none".
  - The only 紺↔紺碧 interaction is a reading-quiz option at closeness 4 (こん vs こんぺき), which is unambiguous.
  - 09-reverse-kanji.json: newCardsReachable is empty for every fallback target, and there are no reading collisions.
- No fix needed. Confidence: high (gate evidence accepted as recorded).

OPTIONAL
- O1 (words/碩学.md, example 2): "Leading scholars" is slightly weaker than the headword sense. JMdict gives "great/profound scholar"; Daijisen gives a person of broad and deep learning. Consider "great scholars".
- O2 (kanji/皓.md): Kanjipedia also lists the kun reading きよい ("clean/pure"). It is not in KANJIDIC2 and the article does not claim completeness, so this is optional.
- O3: gate-quiz_safety reports 34 warnings that exclusions are not mentioned in Notes (皓 14, 眸 2, 碧 4, 碩 14). These are a style warning, not an error; 0 errors. A brief note line could cover the most confusable ones (碧: 青/緑/紺/藍; 眸: 瞳/眼).
- O4: 明眸皓歯 quiz_exclusions include 洵美 and 斐然, and 碩学 includes 鴻鵠/画伯. These are harmless and consistent with the pool's literary neighbours.

CHECKS PERFORMED, FRESH (by me)
- Frozen KANJIDIC2 at the parent (git show 6b216f6:docs/n1-sources/kanjidic2-selected.xml). Readings, strokes, radical and grade 9 match:
  - 碧: ヘキ, ヒャク; no kun
  - 皓: コウ; しろ.い, ひか.る
  - 眸: ボウ, ム; ひとみ
  - 碩: セキ; おお.きい
  - quizOnyomi and source-only allocations are consistent; all quizKunyomi lists are empty, which is correct.
- Kanjipedia for 碧, 皓, 眸 and 碩: senses, components and phonetic analysis (碧: 石+玉 with phonetic 白; 皓: phonetic 吿; 眸: phonetic 牟; 碩: 頁 with phonetic 石) agree with the articles. The 碧 article correctly says Kanjipedia gives あお/みどり where KANJIDIC2 has no kun reading.
- Kotobank: 明眸皓歯 (Daijisen, Nikkoku, 四字熟語を知る辞典; raw HTML used because the markdown fetch dropped Daijisen), 碩学 (Daijisen, Nikkoku), 紺碧 (Daijisen, Nikkoku). Senses, register and examples in the articles match; translations are faithful paraphrases. Short quotes only.

CHECKS ACCEPTED AS RECORDED (supplied evidence, read in full)
- shared-read-list.json, 00-readme, 01-snapshot.json
- 02-articles-01/02 (all 11 articles in full)
- 03-retained.diff: the four retained diffs only add links, Common-words entries and metadata IDs. The 紺 metadata reflow is equivalent.
- 04-declarations.json, all 674 lines in four ranges
- 05-selected-families.xml, 06-family-lookup.json, family-packets-01/02/03. JMdict support matches the articles, for example:
  - 紺碧: news2/nf43
  - 碧い and 眸 as 瞳: rarely used kanji forms
  - 双眸 and 眸子: formal
  - 皓々/皓然/皓白
  - 碩儒, 碩老, 大学者
- gate-quiz_safety.txt: 0 errors.
- gate-word_quiz.txt, lines 1-337 including both reverse sections: 0 ATTESTED or too-few-candidate problems; the 184 meaning and 17 reading reverse pairs are all distinct.
- 09-reverse-kanji.json, in full.

LIMITS / NOT READ
- Not read:
  - gate-reading_options, gate-reading_exposure
  - 07, 08, 10, 11, 13, 14, 15, 16, 18, 19, 20, 21, 22
  - the meaning/reading slices
  - the render PNGs
  - issue 60 comment 7058679348 point 4: the examples were judged against the readme's format contract only.
- Therefore I make no independent claim on:
  - preselection alternatives (file 18)
  - link reciprocity
  - stroke data
  - the canonical validator and tests
  - rendering
  - sparse/stocked pool behaviour beyond the full-pool word gate
- No Android or handset verification; renders are not acceptance.
- Article line numbers are not given; findings are located by section.