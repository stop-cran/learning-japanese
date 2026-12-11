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
  Every app source revision therefore imports a note as a normal article and ignores `kana`. This is source-level
  evidence: the app has no tagged releases, and no APK was run against a note fixture (to be covered by #193's
  old-content tests and before the pilot is published; #193 has since run a fixture of the same shape, see
  [kana-notes-pilot.md](kana-notes-pilot.md#not-included-or-limited)).
- Unknown keys never reject an article; a header line without `:` only makes the whole file plain text (the validator
  already enforces the flat subset through `check_android_front_matter`, now including `kana`). The first reader ended
  the header at the first line starting with `---`; the current one skips such a line if text follows. Notes therefore
  require a standalone closing `---`, so both readers agree.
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

Consequences for the app (#193): validate the raw `FrontMatter.entries` before the last-wins `fields` map (a single
unindented `kana` key, a strict `parseStringList` list, nonempty, at most 80 items, duplicates in a list dropped),
report a malformed mapping once per article and still import the article; store the mapping per source with the
articles in the same transaction; and add an article parser epoch to the core refresh gate in `ContentSync` (there is
none today; compare `WORD_PARSER_EPOCH`) so a revision already imported without the mapping is re-parsed. Expose
notes only from the accepted branch and revision, like other documents. Lookup rules are in the format reference.
Optional for #193: the combination and ば/ぱ notes are shared by 86 cards; consider showing a shared note in full only
at its first card and collapsed afterwards.

Rule chosen for overlaps: **one note per kana.** The app shows at most one note, so a kana that has a sound topic and a
shape topic gets one note covering both, or a short link to the other note. This merged several candidates below.

Info-only kana: **none.** Small っ/ッ, standalone small ゃゅょ/ャュョ, small vowels, ゎ, ー and ヴ are not practice cards,
so no app surface would show a note for them. They are covered by the writing-system articles 3 and 4 of
[#82](https://github.com/stop-cran/learning-japanese/issues/82) (`dakuten-handakuten-and-small-kana`,
`katakana-for-loanwords`). `KANA_INFO_ONLY` stays empty until an app surface needs it. Notes link those articles
only once they are published; until then the validator rejects the broken link. Articles 3 and 4 are published.

## Sources inspected

Primary or normative unless marked secondary. Wikipedia revisions are pinned; they are secondary summaries of the cited
phonetics literature (Vance 2008, Okada 1999, Labrune 2012) and are used only for conservative claims.

| ID | Source | Used for |
|---|---|---|
| S1 | 現代仮名遣い (1986 Cabinet notice), [第2: 表記の慣習による特例](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gendaikana/honbun_dai2.html), inspected 2026-12-10 | Particles は/へ/を written so (1-3, examples こんにちは, 故郷へ帰る, 本を読む); ぢ/づ for 同音の連呼 (ちぢむ, つづく) and 二語の連合 (はなぢ, みかづき); words hard to split in modern awareness take じ/ず by default (せかいじゅう, いなずま) with ぢ/づ allowed (せかいぢゅう, いなづま); original on'yomi voicing keeps じ/ず (じめん, ずが) |
| S2 | 現代仮名遣い [第1](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gendaikana/honbun_dai1.html) | ん as 撥音, small っ, small ゃゅょ ("なるべく小書き"), long-vowel spellings (pointer only) |
| S3 | ローマ字のつづり方 (2025-12-22 Cabinet notice No. 4, [PDF](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/pdf/94303201_01.pdf)), replacing the 1954 notice | Main table: シ shi, チ chi, ツ tsu, フ fu, ヲ o, ヂ ji, ヅ zu (marked as pronounced like ジ/ズ); ン n before every sound (kanpai, shinbun), while field spellings such as Shimbashi may be retained (添え書き8); apostrophe separates n from a following vowel or y when needed (tan'i, ton'ya); particles は/へ/を written wa/e/o; comparison table lists 1954 Table 2 wo, di, du "used in some proper names" |
| S4 | Wikipedia "Japanese phonology", rev 1390302499 (secondary) | /r/ prototypically an apical tap [ɾ], [l] a common variant (especially utterance-initially and before i, y); moraic nasal assimilates to the next sound; ふ is [ɸ]; "some descriptions" report weak or no lip friction, near [h]; [ts] only before u in standard core vocabulary (marginal exceptions); し/ち [ɕi]/[tɕi]; じ/ぢ and ず/づ merged in Tokyo speech; /u/ unrounded or compressed, rounding contested (Nogita & Yamane 2019); devoicing of i/u; historical *p > h |
| S5 | Wikipedia "Help:IPA/Japanese", rev 1388942619 (secondary) | English approximations: [ɾ] ≈ American "atom", [ɸ] ≈ "phew", [ts] ≈ "cats", [ɕ] ≈ "sheep", [tɕ] ≈ "cheese", [ç] ≈ "hue" |
| S6 | Wikipedia "Yotsugana" rev 1365610134, "Ha (kana)" rev 1375752898, "Wo (kana)" rev 1385918754, "So (kana)" rev 1385617453, "Sa (kana)" rev 1389491370, "Ki (kana)" rev 1375752929, "He (kana)" rev 1375752904, "Katakana" rev 1390228788 (secondary) | を pronounced [o] by almost all modern speakers; そ has a common two-part handwritten form; さ/き written with or without the lower stroke joined; シ ツ ソ ン similar except slant and stroke shape; へ/ヘ nearly identical; は from 波 and ハ from 八 (Ha page, unreferenced there: label as origin only with a better source, else as a mnemonic) |
| S7 | KanjiVG `kanji/030b7.svg` (シ), `030c4` (ツ), `030bd` (ソ), `030f3` (ン), `03055` (さ), `0304d` (き), `03075` (ふ), `030a6` (ウ), `030ef` (ワ), `030a2` (ア), `030de` (マ), `030cc` (ヌ), `030b9` (ス), `030af` (ク), `030bf` (タ), `030b3` (コ), `030e6` (ユ), `0306c` (ぬ), `03081` (め), `0308f` (わ), `0308c` (れ), `0306d` (ね), `0308b` (る), `0308d` (ろ), master, fetched 2026-12-10; the app's tracing data is converted from KanjiVG (app README) | Stroke counts and directions: シ/ン last stroke rises from lower left; ツ/ソ last stroke falls from top right; シ's dots stacked on the left, ツ's side by side on top; さ 3 strokes, き 4, ふ 4; stroke counts for the shape pairs below |
| S8 | Rendering in Yu Gothic, Yu Mincho and UD Digi Kyokasho (textbook style) on Windows, 2026-12-10 (session artifact, not committed) | さ, き, り joined in Gothic/Mincho, separate in the textbook face; そ one stroke in Gothic and textbook, split top in Mincho (original hypothesis, **not reproduced**: the Batch B check drew the top connected to the rest in all ten faces, including the Mincho faces; see [the Batch B and C record](kana-notes-batch-bc.md)); ふ shape differs between faces |
| S9 | Unicode confusables.txt 18.0.0 (2026-08-06) | ヘ→へ, ロ→口, ニ→二, カ→力, エ→工, タ→夕, ハ→八, ト→卜 listed as visual confusables (not evidence of origin); ー grouped with 一 and dashes |
| S10 | App catalog `KanaCatalog.kt` at `0f1ddcd` | Practice set (46 + 25 + 33 per script); app romaji: を/ヲ wo with no alternate, ぢ primary di with alternate ji, づ primary du with alternate zu |

Not inspected (paywalled or unavailable): Okada 1991/1999 (JIPA Illustration), Vance 2008, Labrune 2012. Claims that
would need them beyond S4/S5 are UNVERIFIED below.

## Selection list

Columns: kana mapped (one note per kana), reason (B = blind-guess risk, C = confusion, P = pronunciation,
R = special reading, W = writing variant), sources, what the note may claim. All listed notes are **keep** unless
marked skip. Total: **23 notes**, 6 pilot + 17 in three batches. They map 159 of the 208 practice cards (86 of them through the two combination and ば/ぱ notes); 49 cards get no note. The mapping columns were checked mechanically for catalog membership and overlaps.

### Pilot (6)

Status: the six notes are written (`articles/kana-*.md`); sources, claim-by-claim reconciliation and the review record
are in [kana-notes-pilot.md](kana-notes-pilot.md). The table below is the original plan; the review changed some
claims (for example the r-row l-variant and the ふ "phew" comparison were dropped), and the pilot record states what
the notes actually claim.

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-particles-ha-he-wo` | は へ を ヲ | R, B | S1, S3, S6, S10 | Particles are written は/へ/を and read wa/e/o; elsewhere は = ha, へ = he; を is used almost only for the particle and, in standard modern Japanese, sounds like お; ヲ is rare (all-katakana text); the app types を/ヲ as wo, the 1954 Table 2 spelling, while the 2025 standard writes o; こんにちは keeps は. Link `japanese-nouns-and-basic-particles.md`, `wa-ga-mo-topic-and-inclusion.md`. History: only "a spelling custom kept by the modern rules" (S1 heading). |
| `kana-n` | ん | P, B | S2, S3, S4, S5 | Its own beat; its sound varies with the next sound (roughly m-like before m/b/p, ng-like before k/g, a nasal vowel-like sound before vowels and s/h/y/w; descriptions vary); romanized n everywhere in the 2025 standard (kanpai, shinbun), while spellings like Shimbashi remain in established use; the apostrophe separates n from a following vowel or y (tan'i). ン is mapped to the katakana look-alike note, which links here. |
| `kana-r-row` | ら り る れ ろ ラ リ ル レ ロ | P, C, W | S4, S5, S8 | A quick tap of the tongue tip, approximately like the t in American "atom"; an l-like variant is common, especially at the start of an utterance; not the English r. Also: る/ろ differ by the loop; れ ends with an outward kick, unlike わ (curves in) and ね (loop), linking `kana-wa-ne`; り is written as two separate strokes, which some fonts join; ロ vs 口 (S9). Combinations りゃ etc. belong to `kana-small-ya-yu-yo`. |
| `kana-fu` | ふ フ | P, W | S3, S4, S5, S7, S8 | Made with the lips, not lip and teeth: the lips come close as when blowing out (the gesture of "phew"), so it is not an English f; some descriptions note it can be weak, close to h (hedged); Hepburn fu, Kunrei hu; ふ has 4 strokes and its shape differs between fonts. Pointer to `katakana-for-loanwords` for ファ etc. |
| `kana-shi-tsu-so-n-katakana` | シ ツ ソ ン | C, B | S6, S7 | シ and ン end with a stroke rising from the lower left; ツ and ソ with a stroke falling from the top; シ's two dots sit on the left one above the other, ツ's side by side on top. Sound: links `kana-shi-chi-tsu` and `kana-n`. Mnemonic only if labelled. |
| `kana-sa-ki-handwriting` | さ き | W | S6, S7, S8 | Separate lower strokes are a standard writing form; some fonts join them; same letter either way; stroke counts 3 and 4. ち, roughly a mirror image of さ, is mentioned only in `kana-shi-chi-tsu`. |

### Batch A: sounds and readings (6)

The six notes are written. [Batch A's source and review record](kana-notes-batch-a.md) covers the 107 new
practice cards (including all 66 two-kana combinations), the approved shape cues and the links to the series.
With the pilot this is 12 notes for 130 distinct cards. Batches B and C account for the remaining 11 planned
notes and 29 cards, which completes the 23 notes for 159 cards; the other 49 of the 208 practice cards are
intentionally outside the selection.
The table below is the original scope, not a transcription of the articles. The batch record gives the examples,
claims and qualifications actually used.

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-shi-chi-tsu` | し ち つ チ | P | S3, S4, S5 | English approximations, not rules: shi ≈ "sheep" (not "see"); chi ≈ "cheese"; tsu ≈ the ts of "cats", here at the start of a beat; Hepburn shi/chi/tsu versus Kunrei si/ti/tu (S3 comparison table). Shape line: ち is roughly a mirror image of さ. シ, ツ use the katakana look-alike note. |
| `kana-ji-zu-di-du` | じ ず ぢ づ ジ ズ ヂ ヅ | R, B | S1, S3, S4, S6, S10 | In standard (Tokyo-based) Japanese ぢ/づ sound the same as じ/ず; ぢ/づ are written mainly in repeated-sound words (ちぢむ, つづく) and compounds (はなぢ, みかづき), otherwise じ/ず, with some words allowing both (default せかいじゅう, also せかいぢゅう); the 2025 standard romanizes them ji/zu; the app's primary labels are di/du (1954 Table 2 spellings) and it also accepts ji/zu when typing romaji in response to kana. |
| `kana-vowels` | あ い う え お イ オ | P, C | S4, S5 | Five short, steady vowels that do not glide; う is often described with little lip rounding, though sources differ (no English-word comparison); in hiragana a long vowel is often written with an added vowel kana, while katakana usually uses ー (pointer to article 3). Shape lines: あ/お, い/り. ア, ウ and エ use their katakana shape notes. |
| `kana-hi` | ひ ヒ | P | S4, S5 | The h of ひ is approximately the sound at the start of "hue", not of "he". Low priority; drop in pilot review if it adds little. |
| `kana-small-ya-yu-yo` | 33 combinations × 2 scripts (66) | B, P | S2, S3 | A small ゃ/ゅ/ょ joins the kana before it into one beat: きゃ is kya, not ki-ya; compare large や; romaji from S3 (sha, cha, ja). Includes りゃ, しゃ, ちゃ, じゃ. |
| `kana-ba-pa` | ば び ぶ べ ぼ ぱ ぴ ぷ ぺ ぽ and katakana (20) | B | S2, S3, S4 | The は row takes ゛ for b and ゜ (only here) for p; ぶ is bu, not "voiced fu". Optional history line: an old p sound became h (S4, secondary; mark as history, not a rule). |

### Batch B: hiragana shapes (4)

The four notes are written. [The Batch B and C record](kana-notes-batch-bc.md) gives the sources, the claim-by-claim
reconciliation and the review. The table below is the original scope. Two of its claims changed: the "split top"
そ is described for **handwriting only** (every typeface rendered for S8, including the Mincho faces, draws the top
connected to the rest, so the S8 wording above is not supported), and the shape cues rest on the app's stroke data (S7).

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-nu-me` | ぬ め | C | S8 | ぬ ends in a loop, め does not |
| `kana-wa-ne` | わ ね | C | S7, S8 | Same left part as れ; the right part curves in (わ) or ends in a loop (ね); れ, which kicks out, is described in `kana-r-row` |
| `kana-so` | そ | W | S6, S8 | Both a one-stroke form and a form with a split top occur in handwriting and in fonts; both are そ |
| `kana-ya-yu-yo` | や ゆ よ ヤ ヨ | B | S2 | Large や/ゆ/よ are their own beat; small ones join (link `kana-small-ya-yu-yo`); ユ uses `kana-ko-yu` |

### Batch C: katakana shapes (7)

The seven notes are written; see [the Batch B and C record](kana-notes-batch-bc.md). With Batch B, the selection
is complete: 23 notes for 159 distinct cards, and 49 cards intentionally without a note. No per-kana origin is
stated (S6, S9 are not sources for origins) and no statement is made about how often a pair is confused.

| Note | Kana | Reason | Sources | May claim |
|---|---|---|---|---|
| `kana-ku-ta` | ク タ | C | S7, S8, S9 | ク 2 strokes, タ 3 (the extra inner stroke); タ resembles the kanji 夕 |
| `kana-u-wa` | ウ ワ | C | S7, S8 | ウ has the top tick (3 strokes), ワ does not (2); フ is one stroke (link `kana-fu`) |
| `kana-ko-yu` | コ ユ | C | S7, S8 | Both 2 strokes; in コ the bottom line stops at the right-hand upright, in ユ it crosses under and extends past it; ロ is closed on all sides (link `kana-r-row`) |
| `kana-nu-su` | ヌ ス | C | S7, S8 | Both 2 strokes; in ヌ the last stroke crosses the first, in ス it starts at or near the first stroke |
| `kana-a-ma` | ア マ | C | S7, S8 | Both 2 strokes; ア's second stroke is a long sweep down from under the top, マ's a short tick inside the lower part |
| `kana-katakana-or-kanji` | ニ エ ト ハ カ | C | S6, S9 | These look like kanji 二 工 卜 八 力; context decides; Origins (ハ from 八 and others) only with a better source than S6, else omitted |
| `kana-katakana-like-hiragana` | ヘ キ モ セ | C (positive transfer) | S6, S8, S9 | ヘ is nearly identical to へ (Unicode confusable); キ モ セ resemble き も せ; ヤ/や is mentioned in `kana-ya-yu-yo` |

Shape claims are visual descriptions checked against S7 and S8; writers re-check each against the app's KanjiVG
tracing data and include no claim about frequency of confusion.

### Skipped

| Candidate | Why skipped |
|---|---|
| は/ほ look-alike | Low value: ほ's extra top stroke is a clear cue, and the particle note for は should stay short |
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
- ~~That the app's typed answer for ん is exactly `n` in every context~~ Checked at `0f1ddcd`: `KanaCatalog` labels ん
  `n` with no alternate and the typed answer matches the label (ignoring case) or an alternate, so it is exactly `n`
  whatever follows. The kana study view (#193) is delivered (kanji-cards-android PR #196, `main` `9420e4c`); a typed
  `o` for を/ヲ (kanji-cards-android#195) has not shipped; notes state labels and do not depend on accepted spellings.

## Writing and review rules for the notes

- English only; examples have kana readings and translations; romaji is never presented as the sound.
- Pilot six are written, reviewed (three model families, facets per `.github/copilot-instructions.md`) and accepted
  before batches A to C; the pilot review may drop `kana-hi` or merge batch B/C notes.
- Every note passes `python tools/validate.py` (mapping, size, links, no HTML/images); the manifest is regenerated.
- A Russian-edition follow-up is filed in `stop-cran/learning-japanese-ru` only after the EN pilot is accepted.

## Design review

One independent reviewer, GPT-6.2 Sol (`gpt-6.2-sol`, a different model family from the author), reviewed commit
`67a136d` read-only for claims, compatibility and validator logic. Reconciliation:

| Finding | Status |
|---|---|
| Major: a note closed by `---junk` or with no closing marker passed; the current reader would import it without a mapping | Resolved after re-review: the first and current readers' header ends are compared and any `kana` declaration where they differ is rejected; a `kana` line among the leading header-like lines without a closing marker is rejected, ordinary Markdown after a thematic break is not; tests added |
| Minor: YAML-escaped duplicate `kana` key and non-string unknown keys | Resolved: composed-key count; keys stringified for the message |
| Minor: reference, nested-label, percent-encoded, titled, backslash and wrong-case links; autolinks/code flagged as HTML | Resolved after re-review: notes accept only literal inline links to exactly named existing pages or `https://`; the stricter `<` and `][` rules are documented |
| Major: ぢ/づ "only" overstated 現代仮名遣い §2.5; app input order | Resolved: defaults and allowed variants stated; app di/du primary, ji/zu alternates |
| Minor: hedging (Tokyo scope, approximations, Shimbashi, apostrophe, utterance-initial /r/, "shoot/food", long vowels in hiragana, handwriting splits) | Resolved in the selection list |
| Minor: ふ weakening toward h unsupported | Withdrawn in part: S4 ("Voiceless bilabial fricative") reports it as "some descriptions"; kept hedged |
| Minor: S7 missing SVGs, ハ source, コ/ユ and ヌ/ス wording, れ/わ/ね links, は/ほ rationale, #82 link gating | Resolved |
| Minor: "every released reader" is source evidence only; runtime validation and parser epoch for #193 | Resolved in wording and contract; a run of the real importer on a note fixture remained for #193 and before the pilot is published. #193 has since run a fixture of the same shape through the old JVM importer and the new archive-to-Room path (compatibility evidence, not a test of the real notes) |
| Optional: 86 cards share two generic notes | Recorded as an optional #193 consideration |
