Snapshot: 33777f56e2f77983d3b1c277a488184cd6183013
Model: Gemini 4 Neon (gemini-4-neon)
Review: B230 r2i delta recheck — comprehensibility & scoped coverage (prior r1: 295c43bb6b69ec2d906e9cdbc71de3750c582078)

### Actionable findings
None. No regressions were introduced in the changed passages.

### R1 optional suggestions — disposition & evidence
1. **`words/茅.md` `typing_hint` should mention `萱`** — **resolved**.
   - `typing_hint` is now `矛 under 艹; not 萱 or 蚊帳` (`08-article-delta.diff`, `02-articles-02.txt`), and Distinctive meaning now ends with: `In the spelling exercise, write the grass word as 茅, with 矛 under 艹: 萱 is a correct spelling elsewhere, but the exercise does not accept it.`
   - Verified in `b230-33777f56e2f7-type-r2i\installed-stdout.tsv` and `b230-r2i-revision-comparison.json`: all 10 `茅` Type cases display the new hint (`萱` and `蚊帳` both remain `Wrong`), and 0 of the 71 shared Type cases changed grade.
2. **`kanji/菫.md` reading annotations (`墨壺` reading and `菫花色` hiragana)** — **resolved**.
   - Meaning and origin now reads `墨入れ (すみいれ) or 墨壺 (すみつぼ), an ink holder.` (`08-article-delta.diff`, `02-articles-02.txt`).
   - The `キン` row in Readings now reads `Kanjipedia also has 菫花色 きんかしょく, a deep violet-blue.` (`08-article-delta.diff`, `02-articles-02.txt`).
3. **`words/莞爾.md` "taru adjective" label** — **optional** (unchanged).
   - `words/莞爾.md` is unchanged in `09-revision-bindings.json`; as noted in R1, the sentence already explains the usage in plain English (`used with として or と before the verb`).

### Comprehensibility & visual review of new/changed passages
- **`words/茅.md` — new example 2 & translation:** `川原には茅が高く茂っている。 (かわらにはかやがたかくしげっている。) — Thatching grass grows tall and thick on the riverbank.` Natural, clear for an English-speaking learner, full hiragana reading matches the kanji accurately, and the translation accurately reflects `高く茂っている` without the questionable seasonal claim from r1. Displays cleanly in `desktop-08.png` and `mobile-08.png`.
- **`words/茅.md` — new `typing_hint` & exercise sentence:** `矛 under 艹; not 萱 or 蚊帳` is concise and immediately useful on an IME prompt (combining a component cue with both rejected spellings). The paired Distinctive meaning sentence clearly separates valid real-world spelling (`萱`) from the strict exercise requirement (`茅`). Prose renders cleanly in `desktop-08.png` and `mobile-08.png`; `typing_hint` is verified in the Type TSV.
- **`kanji/菫.md` — `墨入れ` / `墨壺` wording:** `which looks like a 墨入れ (すみいれ) or 墨壺 (すみつぼ), an ink holder.` Reads more smoothly than the r1 nested parenthetical and gives readings for both compounds. Renders cleanly in `desktop-06.png` and `mobile-06.png`.
- **`kanji/菫.md` — `菫花色 きんかしょく` hiragana gloss:** Matches the hiragana reading style used for `菫青石 きんせいせき` in the same cell and across the batch. Verified in `desktop-06.png` and `mobile-06-table-00.png` (clean line wrapping, no clipping in the scrolled mobile table).
- **`kanji/菫.md` — `勤` / `謹` look-alike cue:** `…contain the same sound element as 菫, without 艹: 勤 adds 力 on the right and 謹 adds 言 on the left.` Concrete, accurate structural distinction that directly helps learners separate the three characters. Links and wrapping render cleanly in `desktop-06.png` and `mobile-06.png`.
- **`kanji/菖.md` and `kanji/菫.md` — Metadata additions:** Added JMdict entry numbers (`2138430`, `1349340` on `菖`; `2835779`, `1521660` on `菫`) wrap cleanly in `desktop-05.png`, `mobile-05.png`, `desktop-06.png`, and `mobile-06.png` with no layout or readability issues.

### Per-path verdicts (all 12 scopes)
Changed in r2i (re-verified):
- `kanji/菖.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN**
- `kanji/菫.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN**
- `words/茅.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN**

Unchanged from r1 (`295c43bb6b69ec2d906e9cdbc71de3750c582078`, carried forward):
- `kanji/茅.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `kanji/茜.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `kanji/莞.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `words/茜.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `words/莞爾.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `words/石菖.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `words/菫.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `kanji/爾.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)
- `kanji/石.md` — Comprehensibility: **CLEAN** | Scoped coverage: **CLEAN** (unchanged)

### Exact read & visual coverage (r2i)
All under `<writer-files>\`:
- `b230-33777f56e2f7-blind\shared-read-list.json` (complete)
- `b230-33777f56e2f7-blind\01-snapshot.json` (complete)
- `b230-33777f56e2f7-blind\02-articles-01.txt` (complete)
- `b230-33777f56e2f7-blind\02-articles-02.txt` (complete)
- `b230-33777f56e2f7-blind\02-articles-03.txt` (complete)
- `b230-33777f56e2f7-blind\02-articles-04.txt` (complete)
- `b230-33777f56e2f7-blind\03-retained.diff` (complete)
- `b230-33777f56e2f7-blind\04-declarations.json` (complete)
- `b230-33777f56e2f7-blind\05-relevant-families-01.xml` (complete)
- `b230-33777f56e2f7-blind\05-relevant-families-02.xml` (complete)
- `b230-33777f56e2f7-blind\06-publisher-evidence.json` (complete: lines 1–200, 201–450, 451–EOF)
- `b230-33777f56e2f7-blind\06c-integration.json` (complete)
- `b230-33777f56e2f7-blind\08-article-delta.diff` (complete)
- `b230-33777f56e2f7-blind\09-revision-bindings.json` (complete)
- `b230-33777f56e2f7-delta-evidence\revision-sources.json` (complete)
- `b230-33777f56e2f7-type-r2i\installed-stdout.tsv` (complete)
- `b230-r2i-revision-comparison.json` (complete)
- `b230-33777f56e2f7-render\results.json` (complete)
- Rendered captures inspected directly (all 7 changed-article captures):
  - `b230-33777f56e2f7-render\desktop-05.png`, `mobile-05.png` (`kanji/菖.md`)
  - `b230-33777f56e2f7-render\desktop-06.png`, `mobile-06.png`, `mobile-06-table-00.png` (`kanji/菫.md`)
  - `b230-33777f56e2f7-render\desktop-08.png`, `mobile-08.png` (`words/茅.md`)

Limits: Render captures are local Playwright/Edge browser layouts, not native Android rendering; r2i visual inspection covered the 3 changed articles (the 9 unchanged articles carry forward from R1 visual inspection).