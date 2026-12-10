# Kana notes: format decision, source plan and selection list

Issue: [#81](https://github.com/stop-cran/learning-japanese/issues/81). App consumer: the kana study view,
[kanji-cards-android#193](https://github.com/stop-cran/kanji-cards-android/issues/193). Format reference:
[content-format.md § Kana notes](content-format.md#kana-notes). This record fixes **which** notes are written and
**what each may claim**. It contains no note text; notes are written in the batches below, pilot first.

## Format and mapping decision

**Decision:** option (a). A note is an ordinary article `articles/kana-<id>.md`; its own flat front matter
`kana: [...]` declares the practice kana it belongs to. No new manifest section, folder, file type or schema change.

Evidence (app inspected read-only at kanji-cards-android `0f1ddcd`, full history):

- `ContentParser.parseArticle` reads `FrontMatter.parse(text)` and keeps only `slug`, `title` and `body`
  (`core/.../content/ContentParser.kt`); `ArticleEntity(sourceId, slug, title, body)` persists nothing else
  (`app/.../data/Database.kt`). The function is unchanged since the first commit `a7134df` (2026-10-08), where the
  same flat reader (`key: value` lines, inline `[a, b]` lists, unknown keys kept in a map and ignored) already existed.
  Every released reader therefore imports a note as a normal article and ignores `kana`.
- Unknown keys never reject an article; a header line without `:` only makes the whole file plain text (the validator
  already enforces the flat subset through `check_android_front_matter`, now including `kana`).
- `tools/build_manifest.py` hashes every file in `articles/` into the existing `files` map, which
  `ManifestInventory` and `tools/content_packages.py` already classify as core; `SafeZip` already allows `articles/`.
  Nothing new to classify.
- Articles are already linkable (`Markdown.kt` accepts `articles/<name>.md`; `DocumentRepository` opens them).

Alternatives considered:

| Option | Old reader | Mapping integrity | Verdict |
|---|---|---|---|
| (a) `kana:` in each note's front matter | Imports the note as an article; ignores the key | The mapping lives in its target, so it cannot point to a missing note; a note that fails to import maps nothing | **Chosen** |
| (a') one mapping file, e.g. `articles/kana-notes.json` | `ContentParser.add` has no branch for `articles/*.json`: hashed, then silently skipped | Can reference missing or renamed notes; a second file to keep in sync | Rejected: weaker integrity, no gain |
| (b) dedicated section/folder (`kana-notes/`, new manifest map) | Ignored at best (`ignoreUnknownKeys`), not linkable as articles, needs `SECTIONS` classification and package changes | Same as (a) | Rejected: schema-level change with no benefit; would need the user's decision |

Consequences for the app (#193): retain the `kana` list at import (strict `FrontMatter.parseStringList`), store it per
source with the articles, and bump an article parser epoch (as `WORD_PARSER_EPOCH` did for `typing_hint`) so a revision
already imported without the mapping is re-parsed. Lookup rules are in the format reference.

Rule chosen for overlaps: **one note per kana.** The app shows at most one note, so a kana that has a sound topic and a
shape topic gets one note covering both, or a short link to the other note. This merged several candidates below.

Info-only kana: **none.** Small っ/ッ, standalone small ゃゅょ/ャュョ, small vowels, ゎ, ー and ヴ are not practice cards,
so no app surface would show a note for them. They are covered by the writing-system articles 3 and 4 of
[#82](https://github.com/stop-cran/learning-japanese/issues/82) (`dakuten-handakuten-and-small-kana`,
`katakana-for-loanwords`). `KANA_INFO_ONLY` stays empty until an app surface needs it.

## Sources inspected

Primary or normative unless marked secondary. Wikipedia revisions are pinned; they are secondary summaries of the cited
phonetics literature (Vance 2008, Okada 1999, Labrune 2012) and are used only for conservative claims.

| ID | Source | Used for |
|---|---|---|
| S1 | 現代仮名遣い (1986 Cabinet notice), [第2: 表記の慣習による特例](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gendaikana/honbun_dai2.html), inspected 2026-12-10 | Particles は/へ/を written so (1-3, examples こんにちは, 故郷へ帰る, 本を読む); ぢ/づ only by 同音の連呼 (ちぢむ, つづく) and 二語の連合 (はなぢ, みかづき), otherwise じ/ず (せかいじゅう, いなずま allowed variants) |
| S2 | 現代仮名遣い [第1](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gendaikana/honbun_dai1.html) | ん as 撥音, small っ, small ゃゅょ ("なるべく小書き"), long-vowel spellings (pointer only) |
| S3 | ローマ字のつづり方 (2025-12-22 Cabinet notice No. 4, [PDF](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/pdf/94303201_01.pdf)), replacing the 1954 notice | Main table: シ shi, チ chi, ツ tsu, フ fu, ヲ o, ヂ ji, ヅ zu (marked as pronounced like ジ/ズ); ン n before every sound (kanpai, shinbun); apostrophe tan'i; particles は/へ/を written wa/e/o; comparison table lists 1954 Table 2 wo, di, du "used in some proper names" |
| S4 | Wikipedia "Japanese phonology", rev 1390302499 (secondary) | /r/ prototypically an apical tap [ɾ], [l] a common variant; moraic nasal assimilates to the next sound; ふ is [ɸ] (sometimes weak, near [h]); [ts] only before u natively; し/ち [ɕi]/[tɕi]; じ/ぢ and ず/づ merged in Tokyo speech; /u/ unrounded or compressed, rounding contested (Nogita & Yamane 2019); devoicing of i/u; historical *p > h |
| S5 | Wikipedia "Help:IPA/Japanese", rev 1388942619 (secondary) | English approximations: [ɾ] ≈ American "atom", [ɸ] ≈ "phew", [ts] ≈ "cats", [ɕ] ≈ "sheep", [tɕ] ≈ "cheese", [ç] ≈ "hue" |
| S6 | Wikipedia "Yotsugana" rev 1365610134, "Wo (kana)" rev 1385918754, "So (kana)" rev 1385617453, "Sa (kana)" rev 1389491370, "Ki (kana)" rev 1375752929, "He (kana)" rev 1375752904, "Katakana" rev 1390228788 (secondary) | を pronounced [o] by almost all modern speakers; そ has a common two-part handwritten form; さ/き written with or without the lower stroke joined; シ ツ ソ ン similar except slant and stroke shape; へ/ヘ nearly identical |
| S7 | KanjiVG `kanji/030b7.svg` (シ), `030c4` (ツ), `030bd` (ソ), `030f3` (ン), `03055` (さ), `0304d` (き), `03075` (ふ), `030a6` (ウ), `030ef` (ワ), master, fetched 2026-12-10; the app's tracing data is converted from KanjiVG (app README) | Stroke counts and directions: シ/ン last stroke rises from lower left; ツ/ソ last stroke falls from top right; シ's dots stacked on the left, ツ's side by side on top; さ 3 strokes, き 4, ふ 4 |
| S8 | Rendering in Yu Gothic, Yu Mincho and UD Digi Kyokasho (textbook style) on Windows, 2026-12-10 (session artifact, not committed) | さ, き, り joined in Gothic/Mincho, separate in the textbook face; そ one stroke in Gothic and textbook, split top in Mincho; ふ shape differs between faces |
| S9 | Unicode confusables.txt 18.0.0 (2026-08-06) | ヘ→へ, ロ→口, ニ→二, カ→力, エ→工, タ→夕, ハ→八, ト→卜 listed as confusable; ー grouped with 一 and dashes |
| S10 | App catalog `KanaCatalog.kt` at `0f1ddcd` | Practice set (46 + 25 + 33 per script), typed romaji: を wo, ぢ di (also ji), づ du (also zu), no alternate for を |

Not inspected (paywalled or unavailable): Okada 1991/1999 (JIPA Illustration), Vance 2008, Labrune 2012. Claims that
would need them beyond S4/S5 are UNVERIFIED below.

## Selection list

Columns: kana mapped (one note per kana), reason (B = blind-guess risk, C = confusion, P = pronunciation,
R = special reading, W = writing variant), sources, what the note may claim. All listed notes are **keep** unless
marked skip. Total: **23 notes**, 6 pilot + 17 in three batches. They map 159 of the 208 practice cards (86 of them through the two combination and ば/ぱ notes); 49 cards get no note. The mapping columns were checked mechanically for catalog membership and overlaps.

### Pilot (6)

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-particles-ha-he-wo` | は へ を ヲ | R, B | S1, S3, S6, S10 | Particles are written は/へ/を and read wa/e/o; elsewhere は = ha, へ = he; を is used almost only for the particle and sounds like お; ヲ is rare (all-katakana text); the app types を/ヲ as wo, the 1954 Table 2 spelling, while the 2025 standard writes o; こんにちは keeps は. Link `japanese-nouns-and-basic-particles.md`, `wa-ga-mo-topic-and-inclusion.md`. History: only "a spelling custom kept by the modern rules" (S1 heading). |
| `kana-n` | ん | P, B | S2, S3, S4, S5 | Its own beat; sound adapts to the next sound (m-like before m/b/p, ng-like before k/g, nasal vowel-like before vowels and s/h/y/w); romanized n everywhere in the 2025 standard (kanpai, shinbun), so "Shimbashi" style is an older field spelling; apostrophe in tan'i. ン is mapped to the katakana look-alike note, which links here. |
| `kana-r-row` | ら り る れ ろ ラ リ ル レ ロ | P, C, W | S4, S5, S8 | A quick tap of the tongue tip, close to the t in American "atom"; an l-like variant is common, especially at the start; not the English r. Also: る/ろ differ by the loop; れ versus わ/ね; り is printed joined but written as two strokes; ロ vs 口 (S9). Combinations りゃ etc. belong to `kana-small-ya-yu-yo`. |
| `kana-fu` | ふ フ | P, W | S3, S4, S5, S7, S8 | Lips, not teeth: a soft blow like "phew"; some speakers weaken it toward h; Hepburn fu, Kunrei hu; ふ has 4 strokes and its shape differs between fonts. Pointer to `katakana-for-loanwords` for ファ etc. |
| `kana-shi-tsu-so-n-katakana` | シ ツ ソ ン | C, B | S6, S7 | シ and ン end with a stroke rising from the lower left; ツ and ソ with a stroke falling from the top; シ's two dots sit on the left one above the other, ツ's side by side on top. Sound: links `kana-shi-chi-tsu` and `kana-n`. Mnemonic only if labelled. |
| `kana-sa-ki-handwriting` | さ き | W | S6, S7, S8 | Many printed fonts join the lower stroke; handwriting and textbook fonts separate it; same letter either way; stroke counts 3 and 4. Mention ち as the mirror look-alike of さ only in `kana-shi-chi-tsu`. |

### Batch A: sounds and readings (6)

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-shi-chi-tsu` | し ち つ チ | P | S3, S4, S5 | shi ≈ "sheep" with the tongue flatter, not "see"; chi ≈ "cheese"; tsu ≈ the ts of "cats" at the start of a beat; Hepburn shi/chi/tsu versus Kunrei si/ti/tu (S3 comparison table). Shape line: さ/ち mirror. シ, ツ use the katakana look-alike note. |
| `kana-ji-zu-di-du` | じ ず ぢ づ ジ ズ ヂ ヅ | R, B | S1, S3, S4, S6, S10 | ぢ/づ sound the same as じ/ず in standard Japanese; written ぢ/づ only in repeated-sound words (ちぢむ, つづく) and compounds (はなぢ, みかづき), otherwise じ/ず; standard romaji ji/zu; the app also accepts di/du, the regular-table spelling. |
| `kana-vowels` | あ い う え お イ オ | P, C | S4, S5 | Five short, steady vowels; う is closer to "shoot" than "food" with less lip rounding (rounding described differently by sources); long vowels are written with an extra kana (pointer to article 3). Shape lines: あ/お, い/り. ア, ウ and エ use their katakana shape notes. |
| `kana-hi` | ひ ヒ | P | S4, S5 | The h of ひ is closer to the start of "hue" than "he". Low priority; drop in pilot review if it adds little. |
| `kana-small-ya-yu-yo` | 33 combinations × 2 scripts (66) | B, P | S2, S3 | A small ゃ/ゅ/ょ joins the kana before it into one beat: きゃ is kya, not ki-ya; compare large や; romaji from S3 (sha, cha, ja). Includes りゃ, しゃ, ちゃ, じゃ. |
| `kana-ba-pa` | ば び ぶ べ ぼ ぱ ぴ ぷ ぺ ぽ and katakana (20) | B | S2, S3, S4 | The は row takes ゛ for b and ゜ (only here) for p; ぶ is bu, not "voiced fu". Optional history line: an old p sound became h (S4, secondary; mark as history, not a rule). |

### Batch B: hiragana shapes (4)

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-nu-me` | ぬ め | C | S8 | ぬ ends in a loop, め does not |
| `kana-wa-ne` | わ ね | C | S7, S8 | Same left part as れ; the right part curves in (わ) or ends in a loop (ね); れ, which kicks out, is described in `kana-r-row` |
| `kana-so` | そ | W | S6, S8 | One-stroke printed form and a common two-part handwritten form; both are そ |
| `kana-ya-yu-yo` | や ゆ よ ヤ ヨ | B | S2 | Large や/ゆ/よ are their own beat; small ones join (link `kana-small-ya-yu-yo`); ユ uses `kana-ko-yu` |

### Batch C: katakana shapes (7)

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-ku-ta` | ク タ | C | S7, S8, S9 | ク 2 strokes, タ 3 (the extra inner stroke); タ resembles the kanji 夕 |
| `kana-u-wa` | ウ ワ | C | S7, S8 | ウ has the top tick (3 strokes), ワ does not (2); フ is one stroke (link `kana-fu`) |
| `kana-ko-yu` | コ ユ | C | S7, S8 | Both 2 strokes; ユ's bottom line extends left beyond the vertical, コ's turns a closed corner; ロ is closed on all sides (link `kana-r-row`) |
| `kana-nu-su` | ヌ ス | C | S7, S8 | Both 2 strokes; ヌ's short stroke crosses the long one, ス's sits below it on the right |
| `kana-a-ma` | ア マ | C | S7, S8 | Both 2 strokes; ア's second stroke is a long sweep down from under the top, マ's a short tick inside the lower part |
| `kana-katakana-or-kanji` | ニ エ ト ハ カ | C | S6, S9 | These look like kanji 二 工 卜 八 力; context decides; ハ derives from 八 (S6 Ha page). Other origins UNVERIFIED |
| `kana-katakana-like-hiragana` | ヘ キ モ セ | C (positive transfer) | S6, S8, S9 | ヘ is nearly identical to へ (Unicode confusable); キ モ セ resemble き も せ; ヤ/や is mentioned in `kana-ya-yu-yo` |

Shape claims are visual descriptions checked against S7 and S8; writers re-check each against the app's KanjiVG
tracing data and include no claim about frequency of confusion.

### Skipped

| Candidate | Why skipped |
|---|---|
| は/ほ look-alike | は already belongs to the particle note; low value |
| ら/ru/ro separate notes, あ/お, い/り, さ/ち | Merged into `kana-r-row`, `kana-vowels`, `kana-shi-chi-tsu` (one note per kana) |
| が-row nasal [ŋ] | Declining and variable (S4); not needed to read or type |
| Devoicing (です, した) | A word-level effect, not a kana property; article 2 of #82 |
| ざ-row [dz]/[z], わ, general ゛ | No blind-guess risk beyond `kana-ba-pa` and `kana-ji-zu-di-du`; article 3 |
| ー versus 一, small っ/ッ, standalone small kana, small vowels, ゎ, ヴ | Outside the practice catalog; articles 3 and 4 of #82 |
| ら handwriting, け, ほ/ま | Rendered differences are minor (S8) or unverified as a learner problem |
| Kana origins beyond は/ハ and 八 | Not inspected per kana; minimal origin only where sourced and labelled |

### UNVERIFIED (excluded until checked by the writer)

- English vowel diphthong comparisons ("say", "go") for え/お: no English-phonology source inspected.
- Origins of ニ エ ト カ タ ロ from specific kanji: S9 lists visual confusables only, not derivation.
- Whether learners commonly confuse each shape pair: no corpus or teaching source inspected; notes describe the visible
  difference only.
- That the app's typed answer for ん is exactly `n` in every context (for example before a vowel): check the app's
  typed-answer rules before stating it.

## Writing and review rules for the notes

- English only; examples have kana readings and translations; romaji is never presented as the sound.
- Pilot six are written, reviewed (three model families, facets per `.github/copilot-instructions.md`) and accepted
  before batches A to C; the pilot review may drop `kana-hi` or merge batch B/C notes.
- Every note passes `python tools/validate.py` (mapping, size, links, no HTML/images); the manifest is regenerated.
- A Russian-edition follow-up is filed in `stop-cran/learning-japanese-ru` only after the EN pilot is accepted.
