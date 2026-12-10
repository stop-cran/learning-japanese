# B228 R2i Delta Recheck Report — Comprehensibility & Scoped Coverage

- **Candidate:** `faa310468199832517e3ebea93b96c1a352ad23b` (parents: R2 `a1faa6e11b9027f8d2f01d5b36f9ed3d68bc5ac8`, upstream main `ad4ae404ddd9b88b685ae57af60cf456c383ad72`)
- **Prior reviewed revision:** `70bf8e161a9f0e37cb444b3ff32950fefe55e9bd` (R1)
- **Selection base:** `7db53a24dc9c4f243af9ab7f7a32b38c02bfcff4`
- **Model:** Gemini 4 Neon (`gemini-4-neon`)

## 1. Verdict Table (All 13 Scoped Paths)

| Path | Scope | R1→R2i Status | Comprehensibility | Scoped Coverage |
|---|---|---|---|---|
| `kanji/肇.md` | Full new | Unchanged | CLEAN | CLEAN |
| `kanji/胤.md` | Full new | Changed | CLEAN | CLEAN |
| `kanji/脩.md` | Full new | Changed | CLEAN | CLEAN |
| `kanji/脹.md` | Full new | Unchanged | CLEAN | CLEAN |
| `words/肇国.md` | Full new | Unchanged | CLEAN | CLEAN |
| `words/落胤.md` | Full new | Changed | CLEAN | CLEAN |
| `words/束脩.md` | Full new | Unchanged | CLEAN | CLEAN |
| `words/膨張.md` | Full new | Unchanged | CLEAN | CLEAN |
| `kanji/国.md` | Retained (changed passages) | Unchanged | CLEAN | CLEAN |
| `kanji/張.md` | Retained (changed passages) | Changed | CLEAN | CLEAN |
| `kanji/束.md` | Retained (changed passages) | Unchanged | CLEAN | CLEAN |
| `kanji/膨.md` | Retained (changed passages) | Unchanged | CLEAN | CLEAN |
| `kanji/落.md` | Retained (changed passages) | Unchanged | CLEAN | CLEAN |

All 13 paths are **CLEAN** for both comprehensibility and scoped coverage.

## 2. Disposition of R1 Items

1. **R1 Medium finding — `kanji/胤.md` Notes (`"a single 幺 beside 月"`)**: **resolved**.
   - Updated to `"In 胤, look for a single 幺 above 月, framed by a stroke on each side."`
   - Verified in `02-articles-02.txt`, `08-article-delta.diff`, `desktop-04.png`, and `mobile-04.png` against the rendered glyph `胤`. Accurately describes the visual structure without misleading learners.
2. **R1 Optional 1 — `kanji/脩.md` Notes (`修理` unglossed)**: **resolved (optional)**.
   - Updated to `"Type 修 for 修める and 修理 (しゅうり, \"repair\"), and 脩 for 束脩."`
   - Verified in `02-articles-03.txt`, `08-article-delta.diff`, `desktop-05.png`, and `mobile-05.png`.
3. **R1 Optional 2 — Japanese Kanjipedia quotes in `words/落胤.md` Meaning and `words/肇国.md` Metadata**: **optional (accepted as not applied)**.
   - Kept unchanged. I accept this disposition: both quotes sit immediately next to an English paraphrase, so an English-speaking learner is not blocked from understanding either card.
4. **R1 Optional 3 — `膨` omitted from `kanji/張.md` Notes bullet 1**: **resolved (optional)**.
   - Updated to `"...and [膨](膨.md), \"swell; expand; inflate,\" is the other kanji in 膨張."`
   - Verified in `02-articles-01.txt`, `03-retained.diff`, `08-article-delta.diff`, `desktop-01.png`, and `mobile-01.png`.

## 3. Assessment of Other R2 Changes & Upstream Merge

- **`kanji/胤.md` & `words/落胤.md` Meaning (`"with a woman other than his lawful wife"`)**: Clear, natural English, consistent across both cards, and faithful to Kanjipedia's `正妻以外の女性`.
- **`words/落胤.md` Synonyms (`"the heir to a house, or a legitimate child"`)**: Clear and concise, aligning with JMdict entry `1422910` (`嫡子`: sense 1 "heir", sense 2 "legitimate child").
- **`kanji/脩.md` Metadata (`1429750 (長い), 1979510 (干し肉) and 1332400 (修理)`)**: Cleanly documents the comparison words referenced in the Readings table and Notes without hurting readability.
- **Upstream merge (`ad4ae404ddd9b88b685ae57af60cf456c383ad72`)**: Verified via `06c-integration.json` and `09-revision-bindings.json` to introduce no changes to any of the 13 scoped paths beyond the 4 R2-changed files.

## 4. New Findings

None.

## 5. Exact Files and Images Read

### Blind packet (`<writer-files>\b228-faa310468199-blind\`)
1. `shared-read-list.json`
2. `01-snapshot.json`
3. `02-articles-01.txt`
4. `02-articles-02.txt`
5. `02-articles-03.txt`
6. `02-articles-04.txt`
7. `02-articles-05.txt`
8. `03-retained.diff`
9. `04-declarations.json`
10. `05-relevant-families-01.xml`
11. `05-relevant-families-02.xml`
12. `06-publisher-evidence.json`
13. `06c-integration.json`
14. `08-article-delta.diff`
15. `09-revision-bindings.json`

### Rendered captures (`<writer-files>\b228-faa310468199-render\`)
- `desktop-01.png`, `mobile-01.png` (`kanji/張.md`)
- `desktop-04.png`, `mobile-04.png` (`kanji/胤.md`)
- `desktop-05.png`, `mobile-05.png` (`kanji/脩.md`)
- `desktop-12.png`, `mobile-12.png` (`words/落胤.md`)

## 6. Limits

- Rendered images are local browser captures (`Python-Markdown tables/toc; local layout, not Android`), not live Android device rendering.
- Only the 4 changed pages' desktop and mobile renders were re-inspected in R2i; the other 9 paths were verified byte-unchanged from R1 via `09-revision-bindings.json` (all 35 R1 captures were inspected in R1).
- R2i Type outputs (`b228-faa310468199-type-r2i\*.tsv`) were not re-read because no frontmatter, readings, or declarations changed (`08-article-delta.diff`) and R1 Type outputs were already inspected in R1.
- Strictly read-only review; no external links fetched, no Git commands run, no app execution.