# B229 Delta Recheck (r1 → r3): Comprehensibility & Scoped Coverage

- **Candidate commit:** `89718c03a79c2083b1b569361037fc9b25427e84` (prior reviewed r1 `4e75145966a4a3779297e32056ac1b620929431f`, base `d0578da5b22b5387a2b0cbfe1aa1b02d4adc8fe2`, manifest sha256 `9df9fd6bb0f99d7e3f6647db1359e2717b78292714504128ec000d2f245b91b5`, contentVersion `fbdf851adc9bc9dc`)
- **Reviewer model:** Gemini 4 Neon (`gemini-4-neon`)

## Disposition of r1 Optional Suggestions

1. **Unused "Rows marked source-only…" sentence (`kanji/芙.md`, `kanji/芹.md`, `kanji/蓉.md`):** **resolved.** Removed from `芙`, `芹`, and `蓉`, and kept on `kanji/苑.md` (which has the `う.つ` `source-only` row). Verified in `08-article-delta.diff`, `02-articles-01.txt`, `02-articles-02.txt`, and desktop/mobile renders (`desktop-01/02/04.png`, `mobile-01/02/04.png`).
2. **`鹿苑 ろくおん` gloss (`kanji/苑.md`):** **resolved.** The `オン` row now explains `鹿苑 ろくおん, another name for 鹿野苑 (ろくやおん), the Deer Park at present-day Sarnath, near Varanasi, where the Buddha first preached.` and `Metadata` adds Digital Daijisen links for `鹿苑` and `鹿野苑` plus JMdict entry `1917050`. Verified against `revision-sources.json` (Digital Daijisen cross-reference `鹿苑 ⇒ 鹿野苑`) and `jmdict-entries.xml` (`1917050`).
3. **Reading for `蓉城` (`kanji/蓉.md`):** **withdrawn.** `revision-sources.json` documents that neither Kotobank search nor the pinned JMdict gives a reading for `蓉城`; leaving it without an unsourced reading is the right choice.
4. **`庭園 (ていえん)` (`words/外苑.md`):** **resolved.** Added `(ていえん)` in *Distinctive meaning*. Verified in `08-article-delta.diff`, `jmdict-entries.xml` (`1436140`), and `desktop-05.png` / `mobile-05.png`.
- *(Note on r1 Limits item: katakana `フヨウ` for `words/芙蓉.md` is now probed in `b229-89718c03a79c-type-r3\installed-stdout.tsv` and grades `KanaOnly`.)*

## Comprehensibility of Changed Passages

- **`kanji/苑.md` (`オン` row & Metadata):** Clear and well-anchored for an English-speaking learner—identifying Sarnath, near Varanasi, and "where the Buddha first preached" makes the proper-noun reference immediately understandable rather than ambiguous. On mobile (`mobile-03.png` and `mobile-03-table-00.png`, 390px viewport), the `Typical words` cell wraps cleanly to 7 lines (desktop: 4 lines) with no clipping, no text crowding, and no extra horizontal expansion (`scrollWidth: 609`, `maxScroll: 251`, matching `芙`, `芹`, and `蓉`). The length is appropriate and scannable alongside the `その` (5 lines) and `う.つ` (4 lines) rows.
- **`kanji/芹.md` (`キン` row):** Explaining that `芹菜 キンサイ` is *"a loanword from Chinese (qíncài), which is why JMdict writes its reading in katakana"* (backed by JMdict `2854372` `<lsource xml:lang="chi">qíncài</lsource>`) directly clarifies the katakana reading for learners and wraps cleanly to 6 lines on mobile (`mobile-02-table-00.png`).
- **`kanji/芙.md` and `kanji/蓉.md`:** Removing the unused `source-only` lead-in makes the Readings section cleaner; the inline note (*"Recognition example, not a reading question on this card."*) remains completely clear.
- **`words/外苑.md`:** `庭園 (ていえん)` matches the reading-support style used throughout the card.
- **`kanji/外.md` (retained):** The added Metadata line (`Additional word pair: JMdict, continuation snapshot 2026-12-01, entry 1613950.`) cleanly documents the `外苑` addition without disturbing the retained N5 card.

## Regressions

None observed. `09-revision-bindings.json` confirms `words/芙蓉.md` and `words/芹.md` are unchanged from r1; `04-declarations.json` confirms declarations, selected readings, exclusions, and distractors are unchanged; rendered layouts and Type outputs show no regressions.

## Per-Path Verdicts

| Path | Scope | Comprehensibility | Scoped Coverage |
| --- | --- | --- | --- |
| `kanji/芙.md` | Changed (new article) | **CLEAN** | **CLEAN** |
| `kanji/芹.md` | Changed (new article) | **CLEAN** | **CLEAN** |
| `kanji/苑.md` | Changed (new article) | **CLEAN** | **CLEAN** |
| `kanji/蓉.md` | Changed (new article) | **CLEAN** | **CLEAN** |
| `words/外苑.md` | Changed (new article) | **CLEAN** | **CLEAN** |
| `words/芙蓉.md` | Unchanged from r1 (verified binding) | **CLEAN** | **CLEAN** |
| `words/芹.md` | Unchanged from r1 (verified binding) | **CLEAN** | **CLEAN** |
| `kanji/外.md` | Retained (changed passages & direct interactions) | **CLEAN** | **CLEAN** |

## Exact Files & Images Inspected

All files below were read in full (entire line range) under `<writer-files>\`:

- **`b229-89718c03a79c-blind\` (12 files, in order):**
  - `shared-read-list.json`
  - `01-snapshot.json`
  - `02-articles-01.txt`
  - `02-articles-02.txt`
  - `02-articles-03.txt`
  - `03-retained.diff`
  - `04-declarations.json`
  - `05-relevant-families-01.xml`
  - `05-relevant-families-02.xml`
  - `06-publisher-evidence.json`
  - `08-article-delta.diff`
  - `09-revision-bindings.json`
- **`b229-89718c03a79c-delta-evidence\` (2 files):**
  - `revision-sources.json`
  - `jmdict-entries.xml`
- **`b229-89718c03a79c-type-r3\` (1 file):**
  - `installed-stdout.tsv`
- **`b229-89718c03a79c-render\` (1 metadata file + 17 PNGs):**
  - `results.json`
  - Desktop (6): `desktop-00.png` (`外`), `desktop-01.png` (`芙`), `desktop-02.png` (`芹`), `desktop-03.png` (`苑`), `desktop-04.png` (`蓉`), `desktop-05.png` (`外苑`)
  - Mobile (6): `mobile-00.png` (`外`), `mobile-01.png` (`芙`), `mobile-02.png` (`芹`), `mobile-03.png` (`苑`), `mobile-04.png` (`蓉`), `mobile-05.png` (`外苑`)
  - Mobile table right-edge (5): `mobile-00-table-00.png` (`外`), `mobile-01-table-00.png` (`芙`), `mobile-02-table-00.png` (`芹`), `mobile-03-table-00.png` (`苑`), `mobile-04-table-00.png` (`蓉`)

## Limits

- Read-only review of the r3 blind packet, delta-evidence excerpts, local Playwright/Edge browser captures, and Type harness TSV; no native Android device rendering, Git commands, or external web fetching performed.
- `words/芙蓉.md` (`desktop-06.png`, `mobile-06.png`) and `words/芹.md` (`desktop-07.png`, `mobile-07.png`) were confirmed unchanged by `09-revision-bindings.json` and `01-snapshot.json` and were not re-inspected visually in r3.