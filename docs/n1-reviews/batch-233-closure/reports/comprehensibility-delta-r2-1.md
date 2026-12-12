Snapshot: ae359f9bc8ed6960258ee97b8a45def858122e6e
Model: Gemini 4 Neon (gemini-4-neon)

## 1. Reconciliation of R1 Optional Suggestions
1. **`kanji/誼.md` — inline reading for `情誼`**: **resolved**. Meaning and origin now gives `情誼 (じょうぎ)`, Common words adds `情誼 (じょうぎ) — friendly feelings; fellowship`, and Metadata adds JMdict `1750420` (confirmed in `jmdict-entries.xml`).
2. **`kanji/友.md` — `"entries 1605650"` → `"entry 1605650"`**: **optional (decline accepted)**. Keeping the fixed `entries <id>` template matches 156 published Metadata lines and avoids single-card inconsistency. `kanji/友.md` is byte-identical to R1.
3. **`words/大袈裟.md` — note on `大げさ` near Meaning**: **withdrawn**. The `words/大袈裟.md` card was withdrawn and `kanji/大.md` was restored byte-for-byte to base; `kanji/袈.md` and `kanji/裟.md` now carry the kana-spelling note (`also written 大げさ, with げさ in kana`) in Common words.

## 2. Assessment of R2 Changes, Hints, Withdrawal Impact, and Renders
- **Withdrawal of `words/大袈裟.md` and effect on `袈` / `裟`**: Removing `words/大袈裟.md` and restoring `kanji/大.md` to base cleanly eliminates the bare-kanji reading ambiguity (`おおけさ`). On `kanji/袈.md` and `kanji/裟.md`, unlinking `大袈裟` in the Readings table and Common words avoids dead links while keeping the learner aware of the high-frequency derivative `大袈裟 (おおげさ)` and its common kana spelling `大げさ`. Both kanji still practise their single selected reading (`ケ` / `サ`) clearly through `words/袈裟.md`, and the added `装` exclusion/note (`"attire; outfit; pretend"`) is clear and well motivated.
- **`kanji/誼.md`**: The `情誼 (じょうぎ)` additions and the new `仲` (`"relations between people"`) and `縁` (`"edge; connection; fate"`) exclusions/notes fit naturally; updating the rationale to `"friendship, closeness or ties between people"` accurately covers all excluded titles.
- **`words/友誼.md` (`typing_hint` + Distinctive meaning)**: `typing_hint: second kanji has 言 on the left` is short, concrete, and directly disambiguates `友誼` from the JMdict alternate `友宜`. The paired prose in Distinctive meaning clearly explains that `宜` is the phonetic element of `誼` and tells the learner to write `友誼` in the spelling exercise.
- **`words/諮詢.md` (`typing_hint` + Distinctive meaning)**: `typing_hint: both kanji have 言 on the left` and the updated Distinctive meaning sentence (`In the spelling exercise, write 諮詢, in which both kanji have 言 on the left, rather than 咨詢.`) are crisp and immediately actionable against the JMdict alternate `咨詢`.
- **`words/袈裟.md`**: Adding JMdict's second sense (`short for 袈裟懸け`, draping a garment over one shoulder like a kesa) right after Digital Daijisen's second sense (diagonal sword cut) clarifies the difference between the two dictionaries without adding clutter.
- **Unchanged scopes (`kanji/詢.md`, `kanji/友.md`, `kanji/諮.md`)**: Verified byte-identical to R1 in `09-revision-bindings.json`; no comprehensibility or scoped-coverage regressions.
- **Renders**: All 14 requested R2 captures render cleanly with no overflow (`documentWidth === width` on 1280px desktop and 390px mobile), `大袈裟` renders as plain text in both `袈` and `裟` mobile readings tables (`mobile-01-table-00.png`, `mobile-02-table-00.png`), and front-matter `typing_hint` values do not leak into rendered page bodies.

## 3. Per-Path Verdicts (9 Remaining Paths)
| Path | Comprehensibility | Scoped coverage |
|---|---|---|
| `kanji/袈.md` | CLEAN | CLEAN |
| `kanji/裟.md` | CLEAN | CLEAN |
| `kanji/詢.md` | CLEAN | CLEAN |
| `kanji/誼.md` | CLEAN | CLEAN |
| `words/袈裟.md` | CLEAN | CLEAN |
| `words/友誼.md` | CLEAN | CLEAN |
| `words/諮詢.md` | CLEAN | CLEAN |
| `kanji/友.md` (retained) | CLEAN | CLEAN |
| `kanji/諮.md` (retained) | CLEAN | CLEAN |

## 4. New Actionable Findings
None.

## 5. Optional Suggestions
None.

## 6. Exact Material Read and Limits
Base prefix `F` = `<writer-files>\`.
- **Blind packet (`F\b233-ae359f9bc8ed-blind\`)**: `shared-read-list.json` (full), `01-snapshot.json` (full), `02-articles-01.txt` (full), `02-articles-02.txt` (full), `02-articles-03.txt` (full), `03-retained.diff` (full), `04-declarations.json` (full), `05-relevant-families-01.xml` (full), `06-publisher-evidence.json` (lines 1–300, 301–EOF), `08-article-delta.diff` (full), `09-revision-bindings.json` (full).
- **Delta evidence (`F\b233-ae359f9bc8ed-delta-evidence\`)**: `revision-sources.json` (full), `jmdict-entries.xml` (full), `withdrawn.diff` (full).
- **R2 renders (`F\b233-ae359f9bc8ed-render\`)**: `results.json` (full); directly viewed all 14 requested PNGs: `desktop-01.png`, `mobile-01.png`, `desktop-02.png`, `mobile-02.png`, `desktop-04.png`, `mobile-04.png`, `desktop-06.png`, `mobile-06.png`, `desktop-07.png`, `mobile-07.png`, `desktop-08.png`, `mobile-08.png`, `mobile-01-table-00.png`, `mobile-02-table-00.png`.
- **Limits**: Renders are local Playwright headless Microsoft Edge captures, not native Android UI; `typing_hint` front matter is verified in source/declarations only (not rendered in page captures); unchanged scopes (`kanji/詢.md`, `kanji/友.md`, `kanji/諮.md`) were not re-screenshotted individually since `09-revision-bindings.json` confirms byte-identity to R1.