Snapshot: cba1db225e096303244e221f6410727a71c06159
Model: Gemini 4 Neon (gemini-4-neon)

# B239 R8 Delta Recheck — Comprehensibility & Scoped Coverage

## Disposition of R4 Optional Suggestions
- **Accepted:** I accept the author's decision to decline both R4 optional suggestions (glossing 炫耀 on `kanji/耀.md` and 聡哲 on `kanji/聡.md`). Neither is a headword in the pinned JMdict snapshot and no captured source glosses either word; omitting an English gloss avoids introducing unsourced claims while keeping the cited dictionary examples accurate.

## Verdicts (All 14 Scopes)

| Path | Comprehensibility | Scoped Coverage | Basis |
| --- | --- | --- | --- |
| `kanji/綜.md` | CLEAN | CLEAN | Re-checked R4→R8 delta (Notes `綜麻` gloss) |
| `kanji/綸.md` | CLEAN | CLEAN | Byte-identical to R4; carried forward |
| `kanji/耀.md` | CLEAN | CLEAN | Byte-identical to R4; carried forward |
| `kanji/聡.md` | CLEAN | CLEAN | Byte-identical to R4; carried forward |
| `words/錯綜.md` | CLEAN | CLEAN | Re-checked R4→R8 delta (`typing_alternatives`, `錯雑` link/contrast, Typing quiz note) |
| `words/聡明.md` | CLEAN | CLEAN | Re-checked R4→R8 delta (`typing_hint`, Distinctive meaning note) |
| `words/経綸.md` | CLEAN | CLEAN | Byte-identical to R4; carried forward |
| `words/栄耀.md` | CLEAN | CLEAN | Re-checked R4→R8 delta (`typing_hint`, `栄華` contrast, Kanjipedia kana note, Typing quiz note) |
| `words/錯雑.md` | CLEAN | CLEAN | Full review of new near-synonym repair article |
| `kanji/明.md` | CLEAN | CLEAN | Byte-identical to R4; carried forward |
| `kanji/栄.md` | CLEAN | CLEAN | Byte-identical to R4 (R7 `栄華` reverted at R8); carried forward |
| `kanji/経.md` | CLEAN | CLEAN | Byte-identical to R4; carried forward |
| `kanji/錯.md` | CLEAN | CLEAN | Re-checked R4→R8 delta (`錯雑` in `サク` row, Common words, Metadata) |
| `kanji/雑.md` | CLEAN | CLEAN | Re-checked R4→R8 delta (`錯雑` in Common words, Metadata) |

## Review of New & Changed Content

1. **`words/錯雑.md` (new):** Clear, well-structured, and appropriate for an English-speaking N1 learner on a phone. Meaning, noun/する usage, Digital Daijisen example (`錯雑した国際情勢`) with full reading and gloss for `国際情勢`, constituent breakdown (`錯` + `雑`, `字通`, `白居易`), synonym contrasts (`錯綜`, `複雑`, `混乱`), and historical note (`古文真宝桂林抄`, ca. 1485) all carry readings for unfamiliar kanji words. The **Typing quiz:** paragraph clearly explains reciprocal acceptance with `錯綜`, limits that equivalence to the typing exercise, notes JMdict frequency (`news2` on `錯綜`, none on `錯雑`), and contrasts the dictionaries' example domains.
2. **Typing quiz paragraphs (`words/錯綜.md`, `words/錯雑.md`, `words/栄耀.md`):** All three are plain, direct, and visually distinct under `Synonyms and antonyms`. `錯綜` and `錯雑` clearly state that reciprocal acceptance is only for the typing exercise. `栄耀` candidly explains that its clue also fits `栄華`, that `栄華` is uncarded and therefore not accepted, that this is not a judgment on `栄華`, and that the spelling hint naming `光` asks for `栄耀`.
3. **Standalone Type-prompt spelling hints:**
   - `words/聡明.md` — `first kanji in 14-stroke form` (shown after "Spelling hint" with clue "wise and quick to understand"): Effective. A learner choosing between modern `聡明` (14-stroke `聡`) and older `聰明` (17-stroke `聰`) is guided directly to the modern spelling without leaking the character or reading, matching `kanji/聡.md` and `words/聡明.md`'s Distinctive meaning note.
   - `words/栄耀.md` — `Second kanji has 光 on the left.` (shown after "Spelling hint" with clue "prosperity and splendor; extravagance"): Effective. `耀` unmistakably has `光` on the left whereas `栄華` (`華`), `贅沢` (`沢`), and `繁栄` (`栄`) do not, steering the learner cleanly to `栄耀`.
4. **Other changed passages (`kanji/綜.md`, `kanji/錯.md`, `kanji/雑.md`):**
   - `kanji/綜.md` Notes cleanly attributes JMdict's "bobbin; reel" and Kanjipedia's "a coil of spun thread" for `綜麻` (`へそ`), removing the earlier "for the loom."
   - `kanji/錯.md` adds `錯雑` consistently to the `サク` Readings row, Common words, and Metadata (`1298430`).
   - `kanji/雑.md` adds `錯雑` to Common words and Metadata (`1298430`), preserving its compact selective Readings table.
5. **Phone readability:** Verified directly in local browser renders (`mobile-13.png`, `mobile-09.png`, `mobile-12.png`, `mobile-11.png`, `mobile-07-table-00.png`, `mobile-08-table-00.png`, and all four contact sheets). Paragraphs, links, bold **Typing quiz:** labels, and scrollable reading tables (`錯` and `雑`) wrap cleanly with no overflow or clipping (`documentWidth: 390` on all mobile captures).

## Actionable Findings
None.

## Optional Suggestions (Non-blocking)
- **Hint capitalization/punctuation consistency:** `words/聡明.md` uses lowercase without a period (`first kanji in 14-stroke form`) whereas `words/栄耀.md` uses sentence case with a period (`Second kanji has 光 on the left.`). Both are completely clear; aligning their style is purely cosmetic.

## Read & Visual Coverage and Limits
- **Blind packet (`F\b239-cba1db225e09-blind\`):** Read in full, in order, one file per call: `shared-read-list.json`, `01-snapshot.json`, `02-articles-01.txt` through `02-articles-07.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json` (lines 1–500, 501–1000, 1001–1433, 1434–EOF), `08-article-delta.diff`, `09-revision-bindings.json`.
- **Delta & Type/selector evidence:** Read in full: `F\b239-cba1db225e09-delta-evidence\revision-sources.json` (lines 1–218, 219–EOF), `F\b239-cba1db225e09-delta-evidence\r4-r8.diff`, `F\b239-r8-from-r4-revision-comparison.json` (lines 1–350, 351–EOF), `F\b239-r8-from-r4-revision-allowed.json`.
- **Render metadata & images (`F\b239-cba1db225e09-render\`):** Read `results.json` (lines 1–350, 351–EOF). Directly inspected 10 images (at the runtime's 10-image retention cap): `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`, `mobile-07-table-00.png`, `mobile-08-table-00.png`, `mobile-13.png`, `mobile-09.png`, `mobile-12.png`, `mobile-11.png`. Individual full-page captures `desktop-03/07/08/09/11/12/13.png` and `mobile-03/07/08.png` were inspected via the contact sheets and table right-edge captures rather than separate full-page image calls due to the 10-image cap.
- **Supplied evidence vs. own checks & limits:** Dictionary clauses, Type-prompt grades/hints, and selector diffs come from the supplied packet and JVM harness records (`revision-sources.json`, `b239-r8-from-r4-revision-comparison.json`, `06-publisher-evidence.json`), not live dictionary fetches or a native Android build. Visual checks are local Playwright/Edge renders, not an Android handset, and the article renders do not display the Words → Type "Spelling hint" UI screen.