# Source record: EN kana notes, pilot (6)

Notes: `articles/kana-particles-ha-he-wo.md`, `kana-n.md`, `kana-r-row.md`, `kana-fu.md`,
`kana-shi-tsu-so-n-katakana.md` and `kana-sa-ki-handwriting.md`, for
[issue #81](https://github.com/stop-cran/learning-japanese/issues/81). They are the six pilot rows of
[`docs/kana-notes.md`](kana-notes.md) and follow the format in `docs/content-format.md` (Kana notes). Sources were
opened and read on 2026-12-10; Wikipedia revisions are given by ID because the pages change. This record is not part
of the study content and is not shipped to the app.

Scope: only the six notes. The 17 later notes and the Android study UI are not part of this change.

## Mappings (expected and authored)

The authored `kana:` front matter equals the six expected sets, the sets are disjoint, and together they hold 23
distinct kana (checked mechanically against the files and `tools/validate_kana_notes.py`).

| Note | `kana:` | Kana |
| --- | --- | --- |
| `kana-particles-ha-he-wo` | は へ を ヲ | 4 |
| `kana-n` | ん | 1 |
| `kana-r-row` | ら り る れ ろ ラ リ ル レ ロ | 10 |
| `kana-fu` | ふ フ | 2 |
| `kana-shi-tsu-so-n-katakana` | シ ツ ソ ン | 4 |
| `kana-sa-ki-handwriting` | さ き | 2 |

Links are literal and point to existing pages only: published articles 2, 4 and 6 (`kana-sounds-and-mora.md`,
`katakana-for-loanwords.md` and `romaji-and-japanese-input.md`) and the two particle lessons, word and kanji cards, and
the pilot's own `kana-n.md`. There are no links to unshipped notes (`kana-shi-chi-tsu`, `kana-wa-ne`,
`kana-small-ya-yu-yo`).

## Sources inspected and the claims they support

| Source | Claims supported |
| --- | --- |
| [現代仮名遣い 第2](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gendaikana/honbun_dai2.html) | Particles は, へ, を are written は, へ, を (examples 本を読む, 故郷へ帰る). こんにちは and こんばんは are listed under は. |
| [ローマ字のつづり方 (2025-12-22 Cabinet notice No. 4)](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/pdf/94303201_01.pdf) | Main table: ヲ = o, フ = fu, シ = shi, ツ = tsu, ン = n. Note 7: particles は, へ, を are written wa, e, o. Note 4: an apostrophe separates n from a following vowel or y (tan'i). Comparison table: the 1954 Table 2 spelling wo is "sometimes used in proper names". The notice replaces the 1954 one (bunka.go.jp index page). |
| [TUFS Japanese pronunciation](https://www.coelang.tufs.ac.jp/ja/en/pmod/practical/) modules 01-02-01 (ら), 02-03-01 and 02-04-01 (ん), 03-06-01 (ふ) | ら is a tap on the alveolar ridge, not to be confused with na/da where the tongue closes first. ん is one mora whose sound follows the next sound (m, n, ŋ; nasalized before vowels, ya, wa). ふ is like blowing out a candle, upper teeth away from the lower lip. |
| Wikipedia [Japanese phonology](https://en.wikipedia.org/wiki/Japanese_phonology), rev 1390302499 | /r/ is prototypically an apical tap, [l] a common variant, especially utterance-initially and before i; ん assimilates (m before m/p/b, n before n/t/d, ŋ before k/g, nasal vowel-like before vowels, y, w; utterance-final realization variable); ふ is [ɸ], sometimes weak friction. |
| Wikipedia [Help:IPA/Japanese](https://en.wikipedia.org/wiki/Help:IPA/Japanese), rev 1388942619 | ɾ ≈ American English "atom"; ɸ ≈ "phew". |
| Wikipedia [Flap consonant](https://en.wikipedia.org/wiki/Flap_consonant), rev 1386820727 | American English taps intervocalic /t, d/ (latter/ladder), the basis for "better" as a practice word. |
| Wikipedia [Wo (kana)](https://en.wikipedia.org/wiki/Wo_%28kana%29), rev 1385918754 | を is used almost exclusively as the particle; ヲ is rare, mostly in all-katakana text; pronounced [o] by almost all modern speakers; romanized o or wo. |
| Wikipedia [N (kana)](https://en.wikipedia.org/wiki/N_%28kana%29), rev 1382824510 | ん is the only kana without a vowel; it counts as a whole mora; apostrophe before a vowel or y in some romanizations. |
| Wikipedia [Ha](https://en.wikipedia.org/wiki/Ha_%28kana%29) rev 1375752898, [He](https://en.wikipedia.org/wiki/He_%28kana%29) rev 1375752904, [So](https://en.wikipedia.org/wiki/So_%28kana%29) rev 1385617453, [Sa](https://en.wikipedia.org/wiki/Sa_%28kana%29) rev 1389491370, [Ki](https://en.wikipedia.org/wiki/Ki_%28kana%29) rev 1375752929 | は/へ particle readings; シ ツ ソ ン similar except slant and stroke shape; さ/き written with or without the lower stroke joined. Cross-checked, not relied on alone. |
| Wikipedia [Ra](https://en.wikipedia.org/wiki/Ra_%28kana%29) rev 1375753024, [Fu](https://en.wikipedia.org/wiki/Fu_%28kana%29) rev 1379399027, [Tsu](https://en.wikipedia.org/wiki/Tsu_%28kana%29) rev 1376076380, [Voiceless bilabial fricative](https://en.wikipedia.org/wiki/Voiceless_bilabial_fricative) rev 1385538043 | Read 2026-12-10 for ふ, ら and ツ background; the revisions were not pinned when read (the IDs are the then-current ones). Only conservative claims depend on them. |
| 国立国会図書館 レファレンス協働データベース, id 1000237298 (Sakai City Library) | There is no official standard for hiragana shapes; the さ/き joined or separate forms are typeface differences, not errors; 国語 and 書写 textbooks show the separate form. |
| [Unicode confusables.txt 18.0.0](https://www.unicode.org/Public/security/18.0.0/confusables.txt) | U+30ED ロ is listed as a visual confusable of U+53E3 口 (not evidence of origin). |
| App: [kanji-cards-android `0f1ddcd`](https://github.com/stop-cran/kanji-cards-android/tree/0f1ddcd3d932e485c597e5da98aca938e920aa5e), `KanaCatalog.kt`, `KanaStudyViewModel.kt`, `kana-strokes.json` (KanjiVG `70a0b7ae`) | The app labels を and ヲ `wo` with no alternate, ん `n`, ふ and フ `fu`. A typed answer is accepted if it equals the label (ignoring case) or an alternate, so for ん it is exactly `n`. Stroke counts and directions below. |
| Word and kanji cards in this repository | Readings and glosses for 花, 部屋, 本, 日本, 新聞, 銀行, 今度, 電話, 禁煙, 記念, 空, 来る, 船, 不安, こんにちは, こんばんは and the kanji 口. |

## Claim-by-claim reconciliation

### kana-particles-ha-he-wo

| Claim in the note | Evidence |
| --- | --- |
| は, へ and を written so as particles and read wa, e, o | 現代仮名遣い 第2; 2025 notice note 7. |
| In most words は = ha and へ = he (花, 部屋); the two greetings こんにちは and こんばんは are exceptions that end in は read wa | Word cards 花 (はな), 部屋 (へや); 現代仮名遣い 第2 examples (the greetings are listed under は); article 2 source record (Kotobank: greetings shortened from 今日は…, 今晩は…). |
| を is read o, the same as お, in standard Japanese; used almost only as the particle; ヲ rare, katakana form | Wo (kana) rev 1385918754 (secondary); the 現代仮名遣い sound comparison table lists お and the particle を in the same オ group (found in the correctness review). "Almost all modern speakers" was dropped: the standard is not a population estimate. |
| Government romanization writes the particle and を/ヲ as o; older wo survives in some older systems and in names | 2025 notice main table (ヲ = o) and note 7; its comparison table (1954 Table 2 wo "sometimes used in proper names"); Wo (kana): wo in Nihon-shiki and traditional Hepburn. |
| The app's practice cards label は ha and へ he (their sounds inside words) and を and ヲ wo; the labels name the kana and are not instructions to say w | `KanaCatalog.kt` (は = `ha`, へ = `he`, を/ヲ = `wo`, no alternates; お/オ = `o`); the series rule "romaji names a kana, not its exact sound" in `docs/writing-system/series-style.md`; the 2025 notice for the contrast. The は/へ clause was added in the consistency review: the typed answer is the label, so a learner who has just read "は is read wa" must not be left to guess. The note does not say which typed answers are accepted: a typed `o` for を/ヲ is a separate Android change (kanji-cards-android#195, not shipped), so the wording stays true when it lands. |
| Example sentences 私は学生です, 駅へ行きます, 水を飲みます | Ordinary textbook sentences, as in article 2; readings are plain hiragana. |
| With a Japanese romaji input method on a computer, the keys wo give を and o gives お | `articles/romaji-and-japanese-input.md` (typing table) and its source record `docs/writing-system/romaji-and-japanese-input-sources.md`; the correctness review also read Mozc's pinned romaji table (`wo` → を, `o` → お). Limits: Microsoft IME was tested; phone keyboards were not verified, so the note says "on a computer". |

### kana-n

| Claim in the note | Evidence |
| --- | --- |
| ん is the one basic kana with no vowel in it; a full beat, about as long as the kana beside it; ほん is two beats, にほん three | N (kana); Japanese phonology (mora); Japan Foundation (Toda) via article 2; TUFS 02-03-01 (roughly equal length as a practice instruction); counted on the word cards 本 and 日本. "A consonant without a vowel" was dropped as a phonetic over-statement. |
| Common patterns: m-like before p, b, m (the first ん of 新聞); ng-like before k, g (銀行); n-like before t, d, n (今度); nasal vowel, with air through the nose, before a vowel, y, w (電話); varies before a pause (ほん said alone) | Japanese phonology rev 1390302499; TUFS 02-03-01 and 02-04-01; the correctness review also read Youngberg (Glossa 2024) on ほん alone versus before a particle. Word readings from the cards. |
| Practice: しんぶん (lips close for the first ん), ぎんこう (back of the tongue lifts) | Same sources; a listening/speaking action, not a source claim. |
| 禁煙 is four beats (き・ん・え・ん) and 記念 three (き・ね・ん); in romaji an apostrophe separates ん from a following vowel or y: kin'en, kinen | Beat count of きんえん and きねん; apostrophe from 2025 notice note 4. |
| The app labels ん n, so that is what you type in its practice; with a Japanese romaji input method on a computer, nn enters ん | `KanaCatalog.kt`; typed ん must be exactly `n` (nn is rejected). Keyboard typing: `articles/romaji-and-japanese-input.md` (ん is `nn`; one `n` suffices before most consonants); Microsoft IME tested, phone keyboards not verified. |

### kana-r-row

| Claim in the note | Evidence |
| --- | --- |
| A quick tap: the tongue tip touches the ridge behind the upper front teeth very briefly and lightly, then flicks away; not the English r; not a d or n held against the ridge | TUFS 01-02-01; Japanese phonology (apical tap); Help:IPA/Japanese (American "atom"). Changed in the correctness review: a tap also makes a brief closure, so the earlier "not a d or n, where the tongue first closes" taught the wrong distinction; the note now contrasts a brief tap with a held d or n (Arai, Interspeech 2013, on brief closure and variants). |
| Practice with American English "better", where the tt is often a tap | Flap consonant rev 1386820727 (intervocalic /t, d/ tap); Ooigawa (2016) found the North American flap the closest English consonant for Japanese listeners. The note says American English and "often". |
| The sound varies with the speaker and its place in the word; to an English ear it can come across as r, l or d; a light tap is a good target, not one exact sound | Japanese phonology ([l] a common variant); Arai (2013) on stop, tap and approximant variants. The earlier claim that it sounds "more like l at the start of a phrase and in り" was dropped: Arai describes phrase-initial /r/ as often stop-like and lateral or stop-like outputs before /i/ only as observations, so the specific environments exceeded the evidence the reviewers could confirm. |
| る ends in a small loop, ろ has none; れ ends with a flick up and to the right; ね ends in a loop and わ curves inward | App stroke data (re-checked at `9420e4c`): る 1 stroke with an end loop, ろ 1 stroke without, れ 2 strokes whose second ends up and to the right; ね's second stroke crosses itself (a loop, total turn about 404°), わ's second stroke curves (about 168°) without crossing; rendering below. |
| ロ is a closed square of three strokes; it looks almost like 口 | Stroke data (ロ 3 strokes); Unicode confusables (visual only). |

### kana-fu

| Claim in the note | Evidence |
| --- | --- |
| Lips, not teeth; gently blowing out a candle; the upper teeth stay away from the lower lip; some speakers make it so lightly that it is little more than a breath | TUFS 03-06-01 (candle image is the source's; the note presents it as a practice image); Japanese phonology and Voiceless bilabial fricative (weak or no lip friction; hedged as "some speakers"). The earlier "close to the f of phew" and "h of who" comparisons were dropped in the review: three reviewers found "phew" points back at the teeth-on-lip f the note says to avoid, and the "who" comparison was not verified. |
| ふ has four strokes (top, central curve, small left, small right); fonts draw the small strokes differently; フ is one stroke | App stroke data (ふ 4, フ 1, KanjiVG); font renders (below). |
| The app labels both fu | `KanaCatalog.kt`; consistent with the 2025 notice (フ = fu). |
| ファ フィ フェ フォ are taught in the loanwords article | Real link to `katakana-for-loanwords.md` (published). |

### kana-shi-tsu-so-n-katakana

| Claim in the note | Evidence |
| --- | --- |
| シ: two short strokes stacked on the left, then a long stroke rising from the lower left | Stroke data: 3 strokes; two dots, then a stroke from (33,85) to (89.5,41). |
| ン: one short stroke, then a long rising stroke from the lower left | Stroke data: 2 strokes, long stroke rising. |
| ツ: two short strokes side by side at the top, then a long stroke falling from the top right | Stroke data: 3 strokes; dots side by side; long stroke from (84.6,28) to (38,88). |
| ソ: one short stroke, then a long stroke falling from the top right | Stroke data: 2 strokes, long stroke from the top right. |
| Practice: short strokes first; watch where the long stroke starts | A writing action derived from the table above. |
| In print the short strokes of ツ and ソ usually stand steeper and those of シ and ン lie flatter | Added from the correctness and comprehensibility reviews, which found that stroke direction is invisible on a static glyph. App stroke data (author re-check at `9420e4c`): the short strokes run about 34-37° below horizontal in シ, 42° in ン, 65-71° in ツ and 59° in ソ. Reviewers saw the same ordering in Meiryo, BIZ UDGothic, MS Gothic and Yu Gothic; "usually" because it was checked in a few fonts only. |
| ン is the katakana of ん | Link to `kana-n.md`. The note does not describe the sounds of シ and ツ (the future `kana-shi-chi-tsu` note covers them). |

### kana-sa-ki-handwriting

| Claim in the note | Evidence |
| --- | --- |
| Some fonts join the bottom curve to the stroke above; school handwriting textbooks show it separate; same kana either way | NDL Reference DB id 1000237298 (the library found separate shapes in the primary-school Japanese-language (国語) and handwriting (書写) textbooks and joined shapes in some other subjects' books, so "school textbooks" was narrowed to "school handwriting textbooks" after the correctness review); Sa and Ki pages (rev above); font renders: separate in Noto Sans JP, Klee One, UD Digi Kyokasho; joined in Yu Gothic, Meiryo, Noto Serif JP, Yu Mincho. The note says "some fonts" and does not say which one the app shows. |
| Textbook form: さ three strokes (short horizontal, slanting stroke, bottom curve), き four (two short horizontals, slanting stroke, bottom curve) | App stroke data (さ 3, き 4; the bottom curve is a separate stroke in KanjiVG). |
| The app's stroke reference also has three and four strokes | `kana-strokes.json`. |

## Displayed forms

The writing cues were checked against the app's own tracing data and against several fonts, not only against
descriptions. Stroke counts, order and direction come from `kana-strokes.json` (KanjiVG revision
`70a0b7ae0c18ceb5cb358274b029cce0234a43bc`; the app's kana study screen uses the system default font). Contact sheets
were rendered in Noto Sans JP, Klee One (the app's Textbook font), UD Digi Kyokasho, Yu Gothic, Meiryo, Noto Serif JP
and Yu Mincho. Only cues that hold in the app data and in the textbook face are written as rules; differences between
faces are described as "some fonts". A claim that り is joined in some fonts could not be reproduced and was dropped.

## Not included, or limited

- The 2025 notice and Shimbashi/tempura note for ん were left out to keep the note short; the 2025 spelling is
  stated only where it changes what a learner sees (を/ヲ).
- No frequency claim ("learners often confuse…") beyond the observation that these shapes look alike.
- The Japanese government romanization applies to written romanization; the notes use it only for labels and
  spelling, never as a description of sound.
- Not tested on a device with these real notes. The study UI that shows notes
  ([kanji-cards-android#193](https://github.com/stop-cran/kanji-cards-android/issues/193)) was delivered by
  [PR #196](https://github.com/stop-cran/kanji-cards-android/pull/196) (merged; `main` at
  `9420e4c2bdd37f1be6595faabf6efd9bb95c0c3a`; the app's `KanaCatalog.kt` and `kana-strokes.json` are identical to the
  `0f1ddcd` data used above). #193 ran an exact-shape fixture through the old JVM importer and the new
  archive-to-Room path, which is compatibility evidence, not a visual test of these notes. Real-note device acceptance
  is separate and is not claimed here.
- Quiz safety: the notes state the app's romaji labels. They are meant to be shown at introduction or after an answer,
  not before a recall prompt. The consistency review read the app at `9420e4c`: the note is expanded on the Study
  (introduction) screen, which already shows the kana, its "romaji" label and stroke count, and collapsed after a wrong
  multiple-choice answer, a wrong typed answer or an unrecognized drawing; it is never shown on an unanswered
  question screen, and only when the UI language equals the source `baseLanguage`. The #193 coordinator's summary of
  the exposure rule (shown until the first scored review across modes of the same script; an unanswered Study view is
  not lasting exposure) is stated here as reported and was not re-derived. No note reveals an answer on its own
  beyond its stated label.
- A typed `o` answer for を and ヲ (kanji-cards-android#195) has not shipped; the particle note does not depend on it.
