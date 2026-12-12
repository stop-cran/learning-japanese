Snapshot: b3e156ff425b4ffb8d23397e0407db3a94e5ef93
Model: Gemini 4 Neon (gemini-4-neon)
Review type: Independent read-only B237 r5 delta recheck (comprehensibility and scoped coverage)
Base: 86a3ef21951c9f328b0e12f0c709a650251b3510 | Tree: f181239cbb1d7ba7f69c6dd91444c6140acc5b3b | Prior reviewed snapshot: r3 2cd5ba6373e4eeb83ff27cb14a1cd77578eaa492

## Overall Verdict
All 3 R3 actionable findings (F1–F3) and 3 applied R3 optional suggestions are cleanly resolved with no comprehension regressions. All 16 paths are **CLEAN** for both comprehensibility and scoped coverage.

## Disposition of R3 Items & Changed-Passage Check

1. **`words/麿.md` (R3 F1 — fixed)**
   - Front matter `typing_hint` is now `One kanji joining 麻 and 呂`, and the body sentence in *How the kanji combine* now reads: `This card uses 麿; its typing hint asks for one kanji joining 麻 and 呂.`
   - Comprehension & spelling-task check: The hint no longer prints the answer `麿` on the Type prompt, clearly distinguishes the one-kanji target `麿` from the two-kanji variant `麻呂`, and matches published repo precedents (`森`, `柳`). `b237-r5-revision-comparison.json` confirms all 8 `麿` Type rows show the new hint with 0 grade changes across 55 shared cases. Renders cleanly on `mobile-15.png`.

2. **`kanji/駿.md` (R3 F2 + `すぐ.れる` prefix — fixed)**
   - `スン` row now reads: `駿豆 すんず — Suruga and Izu, two old provinces; JMdict marks it as a historical term. Digital Daijisen also gives 駿州 (すんしゅう), another name for Suruga, and 駿府 (すんぷ), the seat of its provincial government, now Shizuoka City. Recognition examples, not a reading question on this card.`
   - `すぐ.れる` row now begins `source-only: KANJIDIC2 lists すぐ.れる, and Kanjipedia and 字通 give すぐれる, "excel,"...`. Metadata adds Weblio links for `駿州` and `駿府`.
   - Comprehension & phone-render check: Both `駿州 (すんしゅう)` and `駿府 (すんぷ)` now carry readings and accurate glosses matching Digital Daijisen. In `mobile-07-table-00.png` and `mobile-07.png`, the `スン` row wraps cleanly in 7 readable lines with no clipping or horizontal page overflow (`documentWidth == 390`, table `scrollWidth == 609`).

3. **`words/颯爽.md` (R3 F3 — fixed)**
   - `Distinctive meaning` now reads: `字通 (じつう) glosses the word as 勇壮で快い (ゆうそうでこころよい), "brave and pleasing," and cites the Tang poet 杜甫 (とほ).`
   - Comprehension & render check: The previously unglossed-for-reading N1-level phrase now carries its exact kana reading (`ゆうそうでこころよい`). Renders cleanly on `mobile-12.png`.

4. **`kanji/颯.md` (R3 Optional 1 — applied)**
   - `Meaning and origin` now glosses `颯然 (さつぜん)` via Kanjipedia (`which Kanjipedia equates with 颯颯`), with the Kanjipedia `颯然` page linked in Metadata. Clear and readable on `mobile-03.png` and `mobile-03-table-00.png`.

5. **`kanji/馨.md` (R3 Optional 2 — applied)**
   - `Meaning and origin` now glosses `芳馨 (ほうけい), which 字通 (じつう) glosses as 芳香 (ほうこう), "fragrance."` The repeated `(じつう)` on the second mention of `字通` was cleanly removed; Metadata adds Kotobank `Jitsū, 芳馨` and JMdict entry `1517760` (`芳香`). Clear and readable on `mobile-06.png` and `mobile-06-table-00.png`.

6. **`words/馨香.md` (R3 Optional 3 — applied)**
   - `Meaning` now states `...and gives 芳香 (ほうこう) and the other reading けいきょう; this card's reading and typing exercises use けいこう.` The metalinguistic second example (`馨香は「けいきょう」とも読む。`) is removed, and the following note is tightened to `The example is Digital Daijisen's...`. Clear and readable on `mobile-14.png`.

7. **`kanji/魁.md` (`かしら` source-only prefix — verified)**
   - `かしら` row now begins `source-only: KANJIDIC2 lists かしら, and Kanjipedia has a word page for 魁 read かしら, "the leader of a group," also written 頭, but no checked JMdict entry has the spelling 魁 read かしら.` Parallel with `駿`'s `すぐ.れる` row and clear on `mobile-08.png` and `mobile-08-table-00.png`.

8. **Author's declined R3 Optional 4 (`kanji/香.md` `キョウ` row)**
   - **Accepted.** `kanji/香.md` is byte-identical to R3, and its `コウ` row already names `[馨香](../words/馨香.md) けいこう` and explicitly notes `(also read けいきょう, with 香 read キョウ)`. Leaving the `キョウ` row unchanged avoids repetition and causes no comprehension gap.

9. **Unchanged scopes (9 of 16)**
   - `kanji/麿.md`, `words/優駿.md`, `words/首魁.md`, and the 6 retained kanji (`kanji/優.md`, `kanji/呂.md`, `kanji/爽.md`, `kanji/首.md`, `kanji/香.md`, `kanji/麻.md`) are confirmed byte-identical to R3 via `09-revision-bindings.json` and `08-article-delta.diff`, with no interactions broken by the r5 edits.

## Verdicts by Path (All 16)

| Path | Scope | Comprehensibility | Scoped Coverage |
|---|---|---|---|
| `kanji/颯.md` | Full new (changed r3→r5) | CLEAN | CLEAN |
| `kanji/馨.md` | Full new (changed r3→r5) | CLEAN | CLEAN |
| `kanji/駿.md` | Full new (changed r3→r5) | CLEAN | CLEAN |
| `kanji/魁.md` | Full new (changed r3→r5) | CLEAN | CLEAN |
| `kanji/麿.md` | Full new (unchanged r3→r5) | CLEAN | CLEAN |
| `words/颯爽.md` | Full new (changed r3→r5) | CLEAN | CLEAN |
| `words/馨香.md` | Full new (changed r3→r5) | CLEAN | CLEAN |
| `words/優駿.md` | Full new (unchanged r3→r5) | CLEAN | CLEAN |
| `words/首魁.md` | Full new (unchanged r3→r5) | CLEAN | CLEAN |
| `words/麿.md` | Full new (changed r3→r5) | CLEAN | CLEAN |
| `kanji/優.md` | Retained (unchanged r3→r5) | CLEAN | CLEAN |
| `kanji/呂.md` | Retained (unchanged r3→r5) | CLEAN | CLEAN |
| `kanji/爽.md` | Retained (unchanged r3→r5) | CLEAN | CLEAN |
| `kanji/首.md` | Retained (unchanged r3→r5) | CLEAN | CLEAN |
| `kanji/香.md` | Retained (unchanged r3→r5) | CLEAN | CLEAN |
| `kanji/麻.md` | Retained (unchanged r3→r5) | CLEAN | CLEAN |

## New Actionable Findings
None.

## Optional Suggestions
None.

## Exact Read and Visual Coverage
All paths under `F = <writer-files>\`:

- **Direct text reads (full contents, one `view` per call):**
  - `F\b237-b3e156ff425b-blind\shared-read-list.json` (full)
  - `F\b237-b3e156ff425b-blind\01-snapshot.json` (full)
  - `F\b237-b3e156ff425b-blind\02-articles-01.txt` through `02-articles-07.txt` (full, all 7 files)
  - `F\b237-b3e156ff425b-blind\03-retained.diff` (full)
  - `F\b237-b3e156ff425b-blind\04-declarations.json` (full)
  - `F\b237-b3e156ff425b-blind\05-relevant-families-01.xml` through `05-relevant-families-03.xml` (full, all 3 files)
  - `F\b237-b3e156ff425b-blind\06-publisher-evidence.json` (full: lines 1–200, 201–450, 451–750, 751–EOF)
  - `F\b237-b3e156ff425b-blind\08-article-delta.diff` (full)
  - `F\b237-b3e156ff425b-blind\09-revision-bindings.json` (full)
  - `F\b237-b3e156ff425b-delta-evidence\revision-sources.json` (full: lines 1–250, 145–EOF)
  - `F\b237-r5-revision-comparison.json` (full: lines 1–160, 161–EOF)
  - `F\b237-b3e156ff425b-render\results.json` (full: lines 1–200, 201–550, 551–EOF)
- **Direct visual reads (`F\b237-b3e156ff425b-render\`, one `view` per call):**
  - Contact sheets (4): `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`
  - Mobile reading-table right-edge captures for the 4 changed kanji (4): `mobile-03-table-00.png` (`颯`), `mobile-06-table-00.png` (`馨`), `mobile-07-table-00.png` (`駿`), `mobile-08-table-00.png` (`魁`)
  - Full mobile page captures for all 7 changed scopes (7): `mobile-03.png` (`颯`), `mobile-06.png` (`馨`), `mobile-07.png` (`駿`), `mobile-08.png` (`魁`), `mobile-12.png` (`颯爽`), `mobile-14.png` (`馨香`), `mobile-15.png` (`麿`)
- **Live web pages fetched:** None (used supplied dictionary/publisher excerpts in `06-publisher-evidence.json` and `revision-sources.json`).

## Limits & Evidence Distinction
- **Direct checks:** Every changed line in `08-article-delta.diff` and the full text of all 16 r5 articles (`02-articles-01..07.txt`, `03-retained.diff`), `04-declarations.json`, `05-relevant-families-01..03.xml`, `06-publisher-evidence.json`, `revision-sources.json`, `results.json`, and the 15 rendered PNGs listed above were inspected directly.
- **Supplied evidence not re-executed:** Selector/Type trial diffs (`b237-r5-revision-comparison.json`), validator run against main, Git tree/commit hashes (`01-snapshot.json`, `09-revision-bindings.json`), and dictionary source excerpts (`revision-sources.json`, `06-publisher-evidence.json`) were accepted from the supplied packet per the read-only, no-commands rule.
- **Visual coverage limit:** Individual full-resolution desktop captures (`desktop-03/06/07/08/12/14/15.png`) were not opened individually; desktop layout was checked via `desktop-contact-1.png`, `desktop-contact-2.png`, and `results.json` (`documentWidth == 1280` on all 16 desktop pages). All renders are local headless Edge browser captures with Python-Markdown and local responsive CSS, not native Android WebView captures.