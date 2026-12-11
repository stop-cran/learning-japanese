# Kana shape notes: Batches B and C

Eleven English notes from the [selection list](kana-notes.md#batch-b-hiragana-shapes-4), on top of the published
content `main` `4fd41ba93b43eb3ca69a36ba6d4e7d290270b99b` (the pilot, [Batch A](kana-notes-batch-a.md) and the
article-marker merge), for [#81](https://github.com/stop-cran/learning-japanese/issues/81). A mapping is a practice
**card**. This record isn't app content.

| Article (`articles/kana-…`) | Exact selection | Cards |
| --- | --- | ---: |
| `nu-me` | ぬ め | 2 |
| `wa-ne` | わ ね. れ keeps its `r-row` mapping. | 2 |
| `so` | そ. ソ keeps its pilot shape note. | 1 |
| `ya-yu-yo` | や ゆ よ ヤ ヨ. ユ is in `ko-yu`. | 5 |
| `ku-ta` | ク タ | 2 |
| `u-wa` | ウ ワ. フ keeps its pilot note. | 2 |
| `ko-yu` | コ ユ | 2 |
| `nu-su` | ヌ ス | 2 |
| `a-ma` | ア マ | 2 |
| `katakana-or-kanji` | ニ エ ト ハ カ | 5 |
| `katakana-like-hiragana` | ヘ キ モ セ. へ keeps its `particles-ha-he-wo` mapping. | 4 |

Batch B: 4 notes / 10 cards. Batch C: 7 notes / 19 cards. Total: **29** new mappings. With the pilot
(6 notes / 23 cards) and Batch A (6 / 107): **23 notes / 159 different cards**, the full selection. The other **49** of
the 208 practice cards intentionally have no note. No mapping of an existing note changed. The regular kana table in
`kana-sounds-and-mora.md` is an article, not a mapped note. The independent catalog check (retained with the
evidence) found no overlap with the pilot, Batch A or within B/C.

## What the sources establish

The notes are **shape and handwriting** notes. Nothing in them states a sound rule that needs more than the labels
already used by the series. The evidence for a shape claim is the app's stroke data, not a typeface.

| Source | Used for | Limits |
| --- | --- | --- |
| The app's [`kana-strokes.json`](https://github.com/stop-cran/kanji-cards-android/blob/8cb298a7d28055f04f1c26d3fd14d8ce37fa5981/app/src/main/assets/kana-strokes.json) at `8cb298a7d28055f04f1c26d3fd14d8ce37fa5981` (KanjiVG `70a0b7ae0c18ceb5cb358274b029cce0234a43bc`, SHA-256 `f0ecf93e7aa5603f7d882708b405b89a573fcbc6dcc889a831493bd15d5756f4`; byte-identical to the Batch A copy) | Stroke counts, order, start/end points, crossings and end loops in the 109-unit square, y downward. `verify_claims.py` passes 102 geometry and stroke-count assertions; source, typeface and card claims were checked by reading, not by assertion. | Tracing data from KanjiVG, one stroke-order standard. It is not a statement about every handwriting style. |
| The repository's `strokes/*.json` for 二 工 八 力 夕 口 (the app imports these files as its kanji stroke data: `ContentSync.kt:140` at `8cb298a…` stores the parsed content's `strokes[c.kanji]` for each kanji, and `core/…/ContentRejections.kt:18` names them `strokes/<kanji>.json`; excerpt retained as `app-stroke-sources-8cb298a.txt`) | Stroke counts of the kanji that the katakana resemble, and where 八's strokes start. | Counting does not separate the pairs; the notes say so. |
| Ten Windows typefaces (Yu Gothic, Yu Mincho, UD Digi Kyokasho, Meiryo, MS Gothic, MS Mincho, BIZ UDGothic, BIZ UDMincho, Noto Sans JP, Noto Serif JP), rendered to contact sheets | One observation in `ko-yu`: ユ's bottom line extends past the upright in all ten. The ハ/八 sheet shows a gap at the top of **both** (and a cap on 八 in some faces), so no print cue for that pair is claimed. | A sample on one machine, not a survey; it says nothing about the typeface the app displays and supports no statement about fonts in general. |
| [en.wikipedia So (kana)](https://en.wikipedia.org/w/index.php?title=So_(kana)&oldid=1385617453), rev 1385617453 (secondary; cites Oshiki 2003, not inspected) | The printed one-stroke form; an alternative form, typically with a disjointed top stroke (it can also be connected), is used in handwriting; any of these forms is acceptable. | Secondary. The note says only that そ may be handwritten in one stroke or with a separate short top stroke, and that both are そ. |
| [ja.wikipedia そ](https://ja.wikipedia.org/w/index.php?title=%E3%81%9D&oldid=111093662), rev 111093662 (secondary) | Both a detached-top and a connected form exist; either is acceptable officially. | It also says the detached form is "more common in Gothic" and the connected form "in Mincho" (marked there as needing a source). The renders do **not** show that (below), so the note makes no font-category claim. |
| [Daijisen: 片仮名](https://kotobank.jp/word/%E7%89%87%E4%BB%AE%E5%90%8D-44906) (the first capture, `-52618`, was a different entry and is retained only as `kotobank-52618-wrong-entry.html`) and ja.wikipedia 片仮名 rev 111848873 | Katakana were made by taking a part of a kanji used as man'yōgana (阿→ア, 伊→イ, 宇→ウ). | ja.wikipedia records competing theories for individual kana (e.g. ト) and a scholar's criticism of reading origins off modern shapes. The notes therefore give **no** per-kana origin, and say a look-alike is not necessarily the source. |
| [NDL Reference Collaboration Database 1000237298](https://crd.ndl.go.jp/reference/detail?page=ref_view&id=1000237298) | The existing pilot claim about さ and き (no official fixed shape; differences are typeface or handwriting choice). Context only. | Not used for any new claim. |

Retained pages and fetch outputs: `sources/` of the evidence directory (SHA-256 of each file in `files.json`).

## Claim by claim

| Note | Claim in the note | Evidence | Disposition |
| --- | --- | --- | --- |
| `nu-me` | ぬ め have two strokes; the long stroke of ぬ ends in a loop and exits to the lower right; め curves round and ends without a loop near the bottom middle. | Strokes: ぬ long stroke has a self-crossing in its last five segments and its last segment points down-right; め has no end loop, its only self-crossing involves the start, and it ends open, heading down-left at (64,89). ね also has the end loop. | Verified. Resemblance only; no frequency. |
| `wa-ne` | わ ね れ start with a near-vertical stroke; the long stroke starts left of it and crosses it; わ ends curving back left without a loop, ね ends in a loop, れ with an up-right flick; they differ mainly at the end. | Strokes: 2 each; stroke 1 near vertical; stroke 2 starts left of it and crosses it (the tracing intersects more than once; no count is claimed); end checks as stated. | Verified. れ is described only as a pointer to `r-row`. |
| `so` | そ may be handwritten in one stroke (as the app traces it) or with a separate short top stroke; both are そ. | App: 1 stroke. en and ja Wikipedia (secondary). Renders: the top is connected to the rest in all ten faces (a render shows the glyph, not a stroke count; only the app's trace counts strokes). | **Narrowed:** the planned "fonts also split the top; Gothic/Mincho" claim was **not** supported. The note speaks about handwriting only and does not call the two forms exhaustive. |
| `ya-yu-yo` | Full-size や ゆ よ ヤ ヨ are a beat each; small ones join (link); や 3 strokes with a tick, ヤ 2; ゆ loop stroke then vertical; よ crossbar then curled vertical; ヨ three bars, like コ plus a middle bar. | The existing small-kana note and Modern Kana Usage I.2 (Batch A record). Strokes: や 3 (curve, tick, long stroke), ヤ 2, ゆ 2, よ 2, ヨ 3. | Verified. "Looks like コ with a middle bar" is a description, not an origin. |
| `ku-ta` | ク 2 strokes, タ the same two plus a short inner third stroke; タ looks like 夕 (3 strokes each); context decides. | Strokes: タ strokes 1–2 match ク within 6 units; stroke 3 is short, inside the glyph, heading down-right. 夕 3 strokes. | Verified. No claim that タ comes from 夕. |
| `u-wa` | ウ = tick (written first) + short left stroke + long stroke; ワ lacks the tick; フ is one stroke (the long stroke). | Strokes: ウ 3, ワ 2, フ 1; ワ strokes match ウ's strokes 2–3 within 10 units; ワ stroke 2 resembles フ within 12. | Verified. |
| `ko-yu` | コ's bottom line stops at the upright; ユ's sticks out past it on the right; look for the same overhang in print. ロ is closed (link). | Strokes: bottom line ends at x=79 (upright 83) for コ and x=91 (upright 73) for ユ, which also starts left of the top line. All ten renders show the overhang. | Verified; no statement about fonts in general. |
| `nu-su` | Same first stroke; ヌ's second stroke starts left of the long diagonal and crosses it; ス's starts at it or very close and doesn't cross (practice: start at or near the diagonal and move away without crossing). | Strokes: first strokes match within 6 units; ヌ starts at (45,46) with 1 crossing; ス starts 2.9 units from stroke 1, 0 crossings. | Verified; "at or very close to" follows the 2.9 units. No ヌ word example is included: the author found no filename containing ヌ in the repository's `words/` folder (a filename listing, not a check of readings); the practice names マスク for ス. |
| `a-ma` | ア: short turn, then a second stroke starting near its end and sweeping far down-left. マ: longer diagonal; short second stroke slanting down-right. | Strokes: ア stroke 2 starts 6.7 units from the end of stroke 1, runs 55 units to the bottom; マ stroke 2 is 34 long, slants +52°, and stroke 1 ends within about 1.2 units of it. | Verified. |
| `katakana-or-kanji` | ニ (ni) エ (e) ハ (ha) カ (ka) have the same stroke counts as 二 工 八 力; a gap at the top does not separate ハ from 八, but the stroke start heights differ; ト vs 卜; 卜 appears in 占; origin only as "usually took part of a kanji … not necessarily the source". Vowel sound of エ is linked. The practice compares the example words as whole words (ニ in テニス with 二 in 二人; ト is a katakana letter in トイレ, 卜 only a part of 占 in 占う); it gives no adjacency rule. | Strokes and repo cards (占 radical 卜; 占う, 努力, 二人, 工事, 八百屋 cards). ハ strokes start at y=37 and y=36; 八's right stroke starts at 27 vs 45. The ten-face sheet shows a gap at the top in both ハ and 八. No stroke data for 卜. | Verified for what it says. **Review correction:** the first draft said 八's strokes "usually meet" at the top; the sheets contradict that and the print cue was removed. ト gets no stroke claim. |
| `katakana-like-hiragana` | ヘ/へ nearly identical (1 stroke each, within 1 unit); キ 3 vs き 4; モ order differs from も; セ 2 vs せ 3; the four share basic readings (the particle へ is read e). | Strokes as stated; き's fourth stroke is the textbook form from `sa-ki-handwriting`; `particles-ha-he-wo` for へ. | Verified. The ヤ/や pointer says only the stroke counts differ. |

**Not claimed:** how often learners confuse any pair; a font or handwriting rule for the whole language; an etymology
of any single katakana; that the app grades stroke order; any typed-answer or navigation behavior.

**Plan corrections.** The selection's S8 row said そ is "one stroke in Gothic and textbook, split top in Mincho". On
this machine every face, including Yu Mincho and MS Mincho, draws the top connected to the rest, and ja.wikipedia's
font-category statement is also not reproduced. The planned claim "occur in handwriting and in fonts" was therefore
reduced to handwriting. The plan's "Unicode confusable" description of ヘ/へ is not used: the note relies on the
traced strokes and the visible shapes.

## Links and series integration

Every new note except `nu-su` is linked from at least one other note; `nu-su` has no natural partner among the other
notes, so it is reached only through its two cards. Each new note links to the pages below (link text is the target's
title; word and kanji cards are not listed):

| New note | Links to notes |
| --- | --- |
| `nu-me` | `wa-ne` |
| `wa-ne` | `nu-me`, `r-row` |
| `so` | `sa-ki-handwriting`, `shi-tsu-so-n-katakana` |
| `ya-yu-yo` | `small-ya-yu-yo`, `ko-yu`, `katakana-like-hiragana` |
| `ku-ta` | `katakana-or-kanji` |
| `u-wa` | `fu`, `vowels` |
| `ko-yu` | `r-row`, `ya-yu-yo` |
| `nu-su` | none |
| `a-ma` | `vowels` |
| `katakana-or-kanji` | `ku-ta`, `r-row`, `vowels` (the sound of エ), `kana-sounds-and-mora` |
| `katakana-like-hiragana` | `particles-ha-he-wo`, `sa-ki-handwriting`, `ya-yu-yo` |

Reciprocal links in existing text (the six changed files; one or two sentences each): `r-row` → `wa-ne` and `ko-yu`,
`sa-ki-handwriting` → `so`, `fu` → `u-wa`, `small-ya-yu-yo` → `ya-yu-yo`, `vowels` → `a-ma`, `u-wa` and
`katakana-or-kanji`, and the series article `kana-sounds-and-mora.md` → `katakana-or-kanji` and
`katakana-like-hiragana` (in "Where the two scripts came from"). `particles-ha-he-wo` has no link to
`katakana-like-hiragana`: its body is 1,942 code points, and a link with the full target title would exceed the 2,000
limit, so the reciprocal link was omitted and only the new note links to it. The overview, its marker and the README
were not changed. All other reviewed blobs are byte-identical.

## App and navigation

The app catalog at `8cb298a7d28055f04f1c26d3fd14d8ce37fa5981` (`KanaCatalog-8cb298a.kt`, SHA-256
`ea16f832978d9c5164768bd464015260cc42703d9bda253df1c5e760c3057d66`) has the 208 cards. These notes use only
stroke data and the plain labels, so they make no claim about typed answers, including the typed-o behavior for
を/ヲ, and no claim about how or when the study screen offers a note. Static review is not a device test.

## Blind review and reconciliation

Three fresh, independent Desktop folder sessions reviewed all 11 complete notes on the same frozen packet of 143
files: the notes, the six changed existing files and the exact diff, this record and the plan, the linked word/kanji
cards, the stroke data, the catalog, the retained sources and sheets, and the validator and rules. Packet ID: SHA-256
`158c75bdb836a2ce56b8a0dc358a79e3c9b59fa981be3d931c5b641fb9303c94` of the compact JSON list of sorted
(path, LF-normalized SHA-256) pairs from `files.json` (**not** a Git commit). The reviewers did not see each other's
reports. Model IDs were read from each session's `session.start` `selectedModel` and from its assistant events
(`provenance.py`), not from the requested launch model.

| Facet (all 11 notes; coverage scoped separately) | Reviewer | Initial verdicts |
| --- | --- | --- |
| Correctness (shape, stroke, source claims) | GPT-6.2 Sol (`gpt-6.2-sol`) | Six notes CLEAN for correctness and coverage (`nu-me`, `wa-ne`, `ya-yu-yo`, `ku-ta`, `u-wa`, `a-ma`). Five NEEDS FIX for both (`so`, `ko-yu`, `nu-su`, `katakana-or-kanji`, `katakana-like-hiragana`). Both records NEEDS FIX; the `fu` passage UNVERIFIED (its pre-existing font clause is not in the packet), five other passages CLEAN. 0 blocker, 1 major, 11 minor, 1 optional. |
| Consistency and quiz safety | Claude Opus 5.5 (`claude-opus-5.5`) | Ten notes CLEAN for both; `katakana-or-kanji` NEEDS FIX for both. Six changed passages CLEAN; both records NEEDS FIX. No quiz-safety finding. 0 blocker, 1 major, 2 minor, 5 optional. |
| Absolute-beginner comprehensibility | Gemini 4 Neon (`gemini-4-neon`) | Seven notes CLEAN for both; `ko-yu` UNVERIFIED (its contact sheet was not viewed); `ya-yu-yo` and `ku-ta` NEEDS FIX for clarity (coverage CLEAN); `katakana-or-kanji` NEEDS FIX for both. Six changed passages CLEAN; `kana-notes-batch-bc.md` NEEDS FIX. 0 blocker, 3 major, 4 minor, 4 optional. |

| Finding | Disposition |
| --- | --- |
| The ハ/八 print cue ("the strokes of 八 usually meet at the top") is wrong: no typeface in the sheets draws it so (GPT major, Gemini major; checked again on the zoomed crop `sheets/zoom-ha-hachi-1.png`). | Removed from the note and the record. The note says a gap does not separate them and keeps the traced start-height difference (ハ's strokes at y=37 and 36, 八's at 45 and 27). |
| The practice "look at the neighbors" fails for a lone 力 and for 占, and セン is unexplained (GPT minor, Gemini major). | Examples changed to [占う](../words/占う.md) and [努力](../words/努力.md), with 卜 introduced as "a part of some kanji"; the practice now compares the listed words (see the round-2 rows below). |
| `katakana-or-kanji` omitted the labels of its five kana and all romaji of the kanji examples (Gemini major, Claude optional). | Added (ni), (e), (to), (ha), (ka) and romaji for each word. |
| The note on エ did not link the sound note, unlike its siblings (Claude major). | Added the link to `kana-vowels.md`. |
| "Sound the same" for へ ignores the particle's reading (GPT minor, Claude optional). | "Share the same basic readings"; the particle へ "is read e". |
| ス "starts on" the diagonal is stronger than the 2.9-unit trace (GPT minor). | "Starts at the long diagonal, or very close to it"; the title is now "ヌ crosses the long stroke, ス does not". |
| そ wording is too exhaustive; the lower curve is not "the same" (GPT minor, Gemini optional). | "May be handwritten in one stroke or with a separate short stroke at the top"; no claim about the rest of the shape. The suggestion to describe a bar and curve was not adopted: no source or trace describes the parts of a split form. |
| The ユ "fonts usually" hedge exceeds a ten-face sample (GPT minor). | "Look for the same overhang in print"; the record states the ten-face observation only. |
| "Stroke data" is internal jargon; the katakana/kanji pair lacks romaji for 夕, 夕方; the small ャ ュ ョ are not named on a note mapped to ヤ and ヨ; 卜 has no label (Gemini minor). | "The app's stroke reference"; romaji added; ャ, ュ, ョ named; 卜 labelled. |
| A Daijisen link resolved to another entry (GPT minor). | Replaced with the correct entry (`-44906`), retained; the first capture is kept as `kotobank-52618-wrong-entry.html`. The note sentence now follows the series ("usually took part of a kanji used for its sound"). |
| Record errors: three crossings, not one; め "closes"; マ "touches"; the 102 assertions are geometry only; the particle note body is 1,942 code points; S8 still reads as evidence (GPT minor); the link inventory was incomplete; the record had no review section; `git-name-status.txt` omitted new files (Claude minor/optional). | Corrected; full link table added; this section added; the name-status file now lists untracked files; S8 is marked in `kana-notes.md` as an unreproduced hypothesis. |
| ヨ "is" コ with a middle bar reads as construction (Claude optional); the モ/も practice counts strokes where only the order differs (GPT optional); ヨ's stroke grouping (Gemini optional). | "Looks like"; the practice now counts キ/き and セ/せ and checks the first stroke of モ/も; "its first stroke also runs down the right side". |
| A ヌ example word; a モ/も cue that も's vertical starts above the bar; practice for ゆ and よ (Gemini optional). | Not adopted: no ヌ word example is included (the author found no filename containing ヌ in the repository's `words/` folder; a filename listing, not a check of readings) and no unlinked word is introduced; the モ/も order cue is enough for the practice, and the positional cue is not needed (in this trace も's first stroke does start above its bar and モ's last stroke below its top bar, which the note does not claim); the stroke counts in the bullets already cover ゆ and よ. |
| The pre-existing font-difference clause in `kana-fu.md` could not be verified from the packet (GPT, UNVERIFIED). | Unchanged: it is a pilot claim outside this packet's diff. |

### Round 2: confirmation by the same reviewers

The same three sessions (kept open; their models were re-read from `session.start` `selectedModel` and the assistant
events: `gpt-6.2-sol`, `claude-opus-5.5`, `gemini-4-neon`) confirmed the changed passages against a second frozen
packet of 145 files (packet ID `03eb9887b311f15a62e330d190e6b1062aafdbabd7a657a2eeefb4fbc5cfec82`, computed as above;
`review-2-changes-vs-review-1.patch` is the exact diff between the packets). Each marked its own round-1 findings
RESOLVED, PARTIAL or UNRESOLVED and gave per-note verdicts for its facet and, separately, for the coverage of the
mapped glyphs.

| Facet | Round-2 result |
| --- | --- |
| Correctness | NEEDS FIX, no blocker or major. Nine round-1 findings RESOLVED, four PARTIAL. All 11 coverage verdicts CLEAN. Eight notes CLEAN for correctness; `ku-ta` UNVERIFIED for one new source attribution; `nu-su` and `katakana-or-kanji` NEEDS FIX. |
| Consistency and quiz safety | CLEAN. All eight round-1 findings RESOLVED; no new finding. All 11 notes CLEAN for consistency and coverage. |
| Absolute-beginner comprehensibility | NEEDS FIX, minor only. All round-1 findings RESOLVED or accepted. Ten notes CLEAN; `katakana-or-kanji` NEEDS FIX for one new wording slip. All 11 coverage verdicts CLEAN. |

| Round-2 finding | Disposition |
| --- | --- |
| "Kanji with hiragana point to kanji" contradicts four of the five kanji examples (二人, 工事, 八百屋 and 努力 have no hiragana), and "Let the characters around it decide" overpromises (Gemini minor, GPT minor). | The lead is now "Let the whole word decide." and the practice (reworded again after round 3: an adjacency rule has counterexamples, e.g. ト beside hiragana in 八百屋でトマトを買いました) reads: "read the words above aloud and compare each pair as whole words, such as ニ in テニス with 二 in 二人. In トイレ, ト is a katakana letter; in 占う, 卜 is only a part of the kanji 占." |
| The ス practice ("Starting at the diagonal makes ス") brings back contact as the test (GPT minor). | "For ス, start at or near the diagonal and move away without crossing it." |
| The practice of `katakana-like-hiragana` names three of the four pairs (Gemini optional). | "For ヘ/へ, check the script around it." added. |
| Calling the そ renders "one connected stroke" is a claim about strokes that only the trace supports (GPT minor). | The records now say the top is drawn connected to the rest in all ten faces; the one-stroke statement rests on the app's trace only. |
| The record says the 2,000 limit prevented a link from `particles-ha-he-wo` (GPT minor). | It now says a link with the full target title would exceed the limit and the reciprocal link was omitted. |
| The attribution of the kanji counts and the 八 start height to "the app's stroke reference" has no packet evidence (GPT minor, UNVERIFIED). | Checked at `8cb298a…`: the app imports `strokes/<kanji>.json` from the content (`ContentSync.kt:140`, `ContentRejections.kt:18`; excerpts retained in `app-stroke-sources-8cb298a.txt`), and the kana come from its `kana-strokes.json` asset (`KanaStudyViewModel.kt:153`). The note wording stays. |
| "No ヌ word card exists" was a packet-limited statement; the モ/も positional cue is supported by this trace (GPT minor). | The record now says only that the author found no filename containing ヌ in the repository's `words/` folder and that no ヌ example is included, and that the cue is supported in this trace but not needed. |
| The round-1 count in this section said eight beginner notes were CLEAN (Gemini optional). | Corrected to seven CLEAN and `ko-yu` UNVERIFIED (its sheet had not been viewed). |

### Round 3: second confirmation

Packet 3 (ID `8d658987ff5901cb28fc67981f558e6bd04ef13900b6c6abdb0e6f6931cdc9ee`, 147 files; diff against packet 2 in
`review-3-changes-vs-review-2.patch`) went to the same three sessions. Beginner comprehensibility: CLEAN (its three
round-2 items resolved; all 11 notes CLEAN for comprehensibility and coverage). Consistency and quiz safety: CLEAN, no
finding. Correctness: NEEDS FIX, minor only; the ス drill, the そ render wording, the particle-link wording and the
kanji stroke-source attribution were confirmed RESOLVED, and two items stayed PARTIAL.

| Round-3 finding (correctness) | Disposition |
| --- | --- |
| The practice "kanji or hiragana next to it … points to kanji" is still a general adjacency rule with counterexamples (ト beside hiragana in 八百屋でトマトを買いました, カ after の in このカメラで), and the う of 占う is next to 占, not to 卜 (GPT minor). | The rule is gone from the note and the record. The practice compares the listed words: "compare each pair as whole words, such as ニ in テニス with 二 in 二人. In トイレ, ト is a katakana letter; in 占う, 卜 is only a part of the kanji 占." |
| "No ヌ word card exists" still overstates a filename listing (GPT minor). | Rephrased in the claim table and both review tables: no ヌ example is included and the author found no filename containing ヌ in the repository's `words/` folder. |
| The packet 2→3 patch headers were labelled review-1/review-2 and it also contained `existing-notes.patch` (Claude process note). | `packet_diff.py` now labels headers with the packet names; the extra hunk only carries the そ wording change in the embedded plan diff. |

### Round 4: last check and final state

Packet 4 (ID `4f9df653d0396fb7182192404c892690991789292a24ab21473cdc0aa54c1083`, 147 files; the exact diff against packet 3
is in `review-4-changes-vs-review-3.patch`: one note sentence, this record and the manifest excerpt) went to the same
three sessions. All three returned CLEAN with no open finding: correctness (both round-3 PARTIAL items RESOLVED; all
11 notes CLEAN for correctness and for scoped coverage), beginner comprehensibility (all 11 notes CLEAN for both) and
consistency and quiz safety (0 findings; all 11 notes CLEAN for both). The reviewers recorded the following as
unverified, and this record does not claim them: the pre-existing `kana-fu.md` font-variation clause, an independent
recomputation of the full manifest, and the links that leave the packet.

Final checks on the reviewed tree (outputs retained in the evidence directory as `checks-4-*.txt`): 539 unit tests OK
(`python -m unittest discover -s tools -p "test_*.py"`); `tools/validate.py` 0 errors; `tools/validate_kana_notes.py`
OK; `tools/check_content_budget.py` OK (11,649 files, 11,665 entries, retained 61,478,460 bytes, inflated 61,933,908,
local ZIP 38,996,284, listening-task media 5,893,602, no legacy ZIP warning); `tools/grammar_vocabulary.py check` OK
(3201/3539 reviewed prompts, stage pilot); `verify_claims.py` 102 of 102 geometry and stroke-count assertions;
`check_bc.py`: 23 notes, 159 covered glyphs, 49 intentionally uncovered, 208 in the catalog. Reviewer models were read
from `session.start` `selectedModel` and the assistant events across all rounds (`provenance-final.txt`): GPT-6.2 Sol,
Claude Opus 5.5 and Gemini 4 Neon, one reviewer per family. These are static content checks; there is no native,
emulator or device claim.

Packet IDs are SHA-256 digests of the file lists, not Git objects. The signed commit and tree IDs, the bundle digest and
the per-file hashes of the reviewed blobs are given in the hand-off to the coordinator, not here, because a file
cannot contain its own commit ID. This final section was added after the last review; the rest of the record is as
reviewed.
