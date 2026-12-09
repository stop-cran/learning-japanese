B222 blind comprehensibility and scoped-coverage review — candidate `a123edea489cca5eab052c24509e7952289e4a9b` (parent `6b216f6467b5a6922f0a040dabd8bd0c36be4ef2`)

Reviewer model: Gemini 4 Neon (`gemini-4-neon`)

### 14-path verdict table

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/皓.md` | Full (new) | CLEAN | CLEAN |
| `kanji/眸.md` | Full (new) | CLEAN | CLEAN |
| `kanji/碧.md` | Full (new) | CLEAN | CLEAN |
| `kanji/碩.md` | Full (new) | CLEAN | CLEAN |
| `words/明眸皓歯.md` | Full (new) | CLEAN | CLEAN |
| `words/碧玉.md` | Full (new) | CLEAN | CLEAN |
| `words/碩学.md` | Full (new) | CLEAN | CLEAN |
| `words/紺碧.md` | Full (new) | CLEAN | CLEAN |
| `kanji/学.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/明.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/歯.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/玉.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/紺.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `words/紺.md` | Changed passages & direct interactions | CLEAN | CLEAN |

### Actionable issues

None. All 14 paths are CLEAN for both learner comprehensibility and scoped coverage:
- **Readings & sound changes:** Every practiced reading (`コウ`, `ボウ`, `ヘキ`, `セキ`) has an exact, linked word card (`明眸皓歯`, `碧玉`, `碩学`), and source-only readings are explicitly marked as recognition-only with everyday spelling guidance (`白い`, `光る`, `瞳`, `青`/`青い`, `大きい`). `kanji/碧.md` keeps sound-changed `紺碧` off the `ヘキ` reading row while explaining `ヘキ → ペキ` after `ン` in `Meaning and origin`, mirrored in `words/紺碧.md`'s `How the kanji combine`.
- **Translations, examples & boundaries:** All 4 new word articles have accurate kana readings, natural English translations (including `words/碩学.md`'s updated "Great scholars"), and clear register/usage boundaries (`明眸皓歯` vs `美人`/`きれい`; `碧玉` mineral colors vs `宝石`/`瑠璃`; `碩学` high praise vs `学者`; `紺碧` sky/sea vs `紺` clothes and `真っ青` pale-face sense). Reciprocal `typing_alternatives` between `words/紺碧.md` and `words/紺.md` are clearly explained in both articles and match the installed typing trial.
- **Retained-card interactions & navigability:** All 6 retained-card edits (`kanji/学.md`, `kanji/明.md`, `kanji/歯.md`, `kanji/玉.md`, `kanji/紺.md`, `words/紺.md`) integrate cleanly into their existing punctuation, reading rows, and notes without creating contradictions or broken links.

### Optional suggestions (non-blocking)

- `words/碩学.md` (`## Meaning`): Both bullet examples illustrate the person sense ("great scholar"), while the abstract sense ("profound learning") is covered in prose via `博学`. This matches JMdict's glosses and is fully clear as written, so no change is required, though an abstract-sense collocation or example would be an optional future polish.

### Evidence basis (directly observed vs. recorded)

- **Directly read in full (serial single calls):** `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json` (lines 1–200, 201–400, 401–600, 601–825), `05-selected-families.xml`, `17-since-initial-review.diff` (lines 1–250, 251–500, 501–649), `17b-since-prior-candidate.diff`, `23-citation-declarations.json`, `23-heading-live-recheck.txt`.
- **Directly inspected rendered PNGs (`b222-a123edea489c-render`):** `desktop-06.png` (`kanji/碧.md`), `mobile-06.png` & `mobile-06-table-00.png` (`kanji/碧.md`), `mobile-04.png` & `mobile-04-table-00.png` (`kanji/皓.md`), `mobile-05-table-00.png` (`kanji/眸.md`), `mobile-07-table-00.png` (`kanji/碩.md`), `mobile-03-table-00.png` (`kanji/玉.md`), `desktop-10.png` (`words/碧玉.md`), `mobile-09.png` (`words/明眸皓歯.md`), `mobile-11.png` (`words/碩学.md`), `mobile-12.png` (`words/紺.md`), `mobile-13.png` (`words/紺碧.md`). All inspected renders are clean, legible, and free of table clipping or overlap.
- **Measured/recorded evidence read and accepted as recorded:** `11-render-index.json`, `15-links.json` (112 local links checked, all external URLs HTTP 200), `19-reciprocity.json` (0 failed directions / 0 required absent), `21-word-examples.json` (0 exact matches against linked Daijisen pages), `08-type-installed.tsv` (`紺 ↔ 紺碧` reciprocal `Alternative`), `10-gates.json`, `16-canonical-validator.txt` (`0 error(s)`), `22-rare-glyphs.json` (no new rare code points; `U+2E8D` in `kanji/学.md` inherited).

### Limits

- Desktop/mobile captures for the unchanged-layout retained kanji cards (`kanji/学.md`, `kanji/明.md`, `kanji/歯.md`, `kanji/紺.md`) were verified via `03-retained.diff`, `11-render-index.json`, and `15-links.json` rather than opening every PNG individually.
- Local Python-Markdown renders and writer-run trials do not constitute Android handset, font, or scheduling acceptance.
- No live external web fetches were run; Kotobank/Kanjipedia heading and citation alignment were accepted from `04-declarations.json`, `23-citation-declarations.json`, and `23-heading-live-recheck.txt`.