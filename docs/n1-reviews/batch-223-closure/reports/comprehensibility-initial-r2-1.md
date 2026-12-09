Independent blind read-only comprehensibility and scoped-coverage review for B223 candidate `d2421c059cdd446b60b10824903adb032975384c` (parent `005a03536c425a2603edc32d7209a152f1af3c51`).

**Reviewer model:** Gemini 4 Neon (`gemini-4-neon`)

### 10-Row Verdict Table

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/磯.md` | Full new article | CLEAN | CLEAN |
| `kanji/祐.md` | Full new article | CLEAN | CLEAN |
| `kanji/禄.md` | Full new article | CLEAN | CLEAN |
| `kanji/秦.md` | Full new article | CLEAN | CLEAN |
| `words/磯.md` | Full new article | CLEAN | CLEAN |
| `words/貫禄.md` | Full new article | CLEAN | CLEAN |
| `words/先秦.md` | Full new article | CLEAN | CLEAN |
| `kanji/先.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/貫.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `words/天佑.md` | Changed passages & direct interactions | CLEAN | CLEAN |

### Actionable Findings

None. All 7 new articles and all changed passages and direct interactions on the 3 retained articles are clear, accurate for an English-speaking learner, internally consistent between frontmatter quiz declarations and body text, and cleanly navigable.

### Summary of Facet Verification

- **Readings, practice boundaries, and quiz alignment:** On all four new kanji cards (`kanji/磯.md`, `kanji/祐.md`, `kanji/禄.md`, `kanji/秦.md`), frontmatter `quizOnyomi`/`quizKunyomi` matches the Readings table's `source-only` markers and the explicit practice sentence (`The quiz on X practices **Y**.`). Source-only readings consistently redirect learners to the standard spelling where applicable (`助ける`, `幸い`, `扶持`) or explain recognition-only status (`秦` alone `しん`, `はた` clan/surname).
- **Translations, examples, and contrasts:** Each new word card (`words/磯.md`, `words/貫禄.md`, `words/先秦.md`) provides two natural, grammatical example sentences with matching full-hiragana readings and accurate English translations that clearly illustrate the target sense (`words/貫禄.md` explicitly separates its primary sense from the secondary euphemistic/corpulence sense; `words/先秦.md` glosses and provides readings for historical period names `周`, `春秋`, `戦国`, `始皇帝`, `漢`, `西晋`).
- **Visual/form boundaries and navigability:** Every frontmatter distractor across the 4 new kanji cards is explicitly contrasted in `Notes` (including the stroke-level distinction between `右` and `石` on `kanji/祐.md`, and the bottom-component breakdown `禾`/`天`/`氺`/`日` on `kanji/秦.md`). Cross-card navigation works cleanly, including the variant-spelling bridge between `kanji/祐.md` (`[天祐](../words/天佑.md)` with explicit note that the target article is headed `天佑`) and `words/天佑.md` (`The same word is also written 天祐, with [祐](../kanji/祐.md).`), and the r2 switch on `kanji/秦.md`, `kanji/先.md`, and `words/先秦.md`.
- **Retained-card interactions:** `kanji/先.md` appends `[先秦](../words/先秦.md) せんしん` at the end of the `セン` row without disrupting its N5 starter examples; `kanji/貫.md` adds `貫禄` to both the `カン` row and `Common words` in matching style; `words/天佑.md` adds the `[祐](../kanji/祐.md)` link and Kotobank citation without altering its headword, examples, `kanji: [天, 佑]`, or `typing_hint`.

### Optional Suggestions (Non-blocking)

- **`kanji/先.md` (Readings table, `セン` row):** Because the row omits English glosses on all entries, an N5 learner clicking through `先` may not immediately know `先秦` is an N1 historical term until they follow the link; acceptable as-is to preserve row style, though an inline gloss like `(pre-Qin)` could optionally aid scannability if the table format later expands.

### Evidence Basis: Directly Inspected vs. Recorded

- **Directly read in full:** `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `03-retained.diff`, `04-declarations.json` (lines 1–200, 201–400, 401–600, 601–786), `05-selected-families.xml`, `23-citation-declarations.json`, `24-ledger-limits.json`, `17-since-initial-review.diff` (lines 1–170, 171–341), `11-render-index.json`, `15-links.json`, `19-reciprocity.json`, `21-word-examples.json`, `22-rare-glyphs.json`, `10-gates.json`, `16-canonical-validator.txt`.
- **Directly inspected visually (renders in `b223-d2421c059cdd-render`):** `mobile-01.png`, `mobile-01-table-00.png` (`kanji/磯.md`); `mobile-02.png`, `mobile-02-table-00.png` (`kanji/祐.md`); `mobile-03.png`, `mobile-03-table-00.png` (`kanji/禄.md`); `mobile-04.png`, `mobile-04-table-00.png`, `desktop-04.png` (`kanji/秦.md`); `mobile-00-table-00.png`, `desktop-00.png` (`kanji/先.md`); `mobile-05-table-00.png` (`kanji/貫.md`); `mobile-06.png` (`words/先秦.md`); `mobile-07.png` (`words/天佑.md`); `mobile-08.png` (`words/磯.md`); `mobile-09.png` (`words/貫禄.md`). All inspected captures rendered cleanly with no text clipping, broken markdown, or missing glyphs (including `彔`, `舂`, `氺`).
- **Accepted as recorded (not freshly re-fetched or re-executed):** External Kotobank/Kanjipedia/JMdict live URLs (`15-links.json`, `23-citation-declarations.json`), example non-quotation screening (`21-word-examples.json`), reciprocity check (`19-reciprocity.json`), rare-glyph scan (`22-rare-glyphs.json`), canonical validator (`16-canonical-validator.txt`), and gate exit codes (`10-gates.json`).

### Limits

- Desktop captures `desktop-01.png`–`desktop-03.png`, `desktop-05.png`–`desktop-09.png` and full-page `mobile-00.png`/`mobile-05.png` were not individually opened because the corresponding mobile full-page and/or table far-edge captures (plus desktop renders for the r2-changed `kanji/秦.md` and `kanji/先.md`) were inspected directly.
- Local Python-Markdown browser captures do not certify Android WebView layout, device CJK font fallback, or handset quiz/scheduling behavior.
- Live external dictionary pages were not re-fetched; source alignment was checked against the pinned XML (`05-selected-families.xml`) and recorded publisher headings (`04-declarations.json`).