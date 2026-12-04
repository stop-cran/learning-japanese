# B197 Comprehensibility Confirmation Report

## Snapshot
- **Corrected local signed snapshot:** `0b179ddb4f7031845972d83c7326d1be561b1b88` (unpublished)
- **Parent / blind snapshot:** `76d44067bd16201e0c3f82b95dd9c040790925aa`
- **Published base:** `0b071ffdd2aba7170dcf147d99d1d7ecdf17d482`
- **contentVersion:** `457ee0351e52080b`

## Scope
- **Reviewer / facet:** Independent original-reviewer confirmation — Comprehensibility for an English-speaking learner, with a separate Scoped Coverage verdict. Read-only, strictly serial (one tool call per turn), blind to other facets' reports and author scorecards.
- **Model observable:** Runtime prompt metadata declares `Gemini 4 Neon` (`gemini-4-neon`); reported as observable runtime metadata, not an independent certification of the launch label.
- **Text / JSON reads (all read in full under `b197-confirm-0b179ddb4f70\`):** `overview.txt`, `original-comprehensibility.txt`, `learner.diff` (294 lines / 19,934 bytes), `articles-01.txt` (`kanji/酷.md`, `kanji/醸.md`, `kanji/采.md`, `kanji/鋳.md`, `kanji/鋼.md`), `articles-02.txt` (`kanji/錠.md`, `kanji/錦.md`, `kanji/錬.md`, `kanji/錯.md`, `words/感銘.md`, `words/精錬.md`), `articles-03.txt` (`words/醸し出す.md`, `words/醸造.md`, `words/錯誤.md`), `selector-binding.json`, `evidence-summary.txt`, and `render-binding.json`.
- **Render inspections (22 PNGs inspected serially):**
  - `b197-review-prose-render-proposed\desktop-00.png`..`desktop-06.png` and `mobile-00.png`..`mobile-06.png` (14 full-page desktop/mobile off-path draft captures for `kanji/采.md`, `kanji/鋳.md`, `kanji/錠.md`, `kanji/錦.md`, `kanji/錬.md`, `kanji/錯.md`, `words/精錬.md`).
  - `b197-sakugo-render-f1\desktop-00.png` and `mobile-00.png` (2 full-page desktop/mobile off-path draft captures for `words/錯誤.md`, bound to committed bytes after 31-line CRLF normalization per `render-binding.json`).
  - `b197-review-prose-scroll\mobile-00-right.png`..`mobile-05-right.png` (6 narrow-screen right-edge scroll captures for the reading tables in `采`, `鋳`, `錠`, `錦`, `錬`, `錯`).
  - Body-unchanged header-only edits (`kanji/酷.md`, `kanji/醸.md`, `kanji/鋼.md`, `words/感銘.md`, `words/醸し出す.md`, `words/醸造.md`) remain bound to their initial blind-review renders (`unchangedBodySha256` in `render-binding.json`).

## Verdicts
- **Comprehensibility:** **CLEAN**
- **Scoped coverage:** **CLEAN**

## Reconciliation of Original Findings (F1–F4)

- **F1 (Minor, Comprehensibility — directional "below" mismatch in `kanji/采.md` and `kanji/錦.md`): `resolved`**
  - **Evidence:** `kanji/采.md` Notes now reads *"The other readings in the table above are for dictionary recognition."* `kanji/錦.md` Notes now reads *"This card practices にしき. The Readings table above illustrates キン with 錦秋 (きんしゅう) for recognition."* Verified in `learner.diff`, `articles-01.txt`, `articles-02.txt`, and desktop/mobile draft renders (`desktop-00/03`, `mobile-00/03`).

- **F2 (Minor, Comprehensibility — internal curation jargon in learner-facing prose across `kanji/采.md`, `kanji/鋳.md`, `kanji/錠.md`, `kanji/錦.md`, `kanji/錬.md`, `kanji/錯.md`): `resolved`**
  - **Evidence:** Internal terms (`quiz target`, `quiz pool`, `non-quiz`, `selected quiz reading(s)`, `priority-marked JMdict`, etc.) were replaced with plain learner-facing scope explanations (`for recognition, not quiz practice`, `for dictionary recognition`, `not practiced here`, `this card practices ...`). Recognition-only wording does not invent rarity from a missing priority tag (`kanji/錬.md`'s mention of `錬る` as a rare spelling of `練る` reflects JMdict's explicit rare-spelling classification on that entry, not a missing priority tag). Verified in `learner.diff`, `articles-01.txt`, `articles-02.txt`, and all desktop/mobile/right-edge draft captures (`desktop-00..05`, `mobile-00..05`, `mobile-00-right..mobile-05-right`).

- **F3 (Minor, Comprehensibility — missing kana readings for `製錬` and `精煉` and internal phrasing in `words/精錬.md`): `resolved`**
  - **Evidence:** `words/精錬.md` `## Distinctive meaning` now explicitly reads `製錬 (せいれん)` and `精煉 (せいれん)` and replaces *"The shared dictionary family"* with *"Being listed together in a dictionary does not make the spellings interchangeable in every context."* Verified in `learner.diff`, `articles-02.txt`, and `desktop-06.png`/`mobile-06.png`.

- **F4 (Minor, Comprehensibility — mis-romanization `Jitsu` for `字通` in `kanji/錠.md`): `resolved`**
  - **Evidence:** `kanji/錠.md` Notes now reads `字通 (Jitsū)` with the macron. Verified in `learner.diff`, `articles-02.txt`, and `desktop-02.png`/`mobile-02.png`.

## Regression Check on All Changed Passages
- **`words/錯誤.md` (body change):** New example `私は錯誤を犯した。 (わたしはさくごをおかした。) — I made an error.` provides complete kana, a natural English gloss, and fits the general error sense taught by the card. `## Distinctive meaning` (*"錯誤 sounds more formal than 間違い. It also has specialized legal meanings; this card teaches the general error sense, not a legal definition. The word alone does not establish a legal conclusion."*) is clear, learner-accessible, and avoids unexplained legal prerequisites. Desktop and mobile draft renders (`b197-sakugo-render-f1\desktop-00.png`, `mobile-00.png`) wrap cleanly with no formatting defects.
- **Six header-only `quiz_exclusions` edits (`kanji/酷.md`, `kanji/醸.md`, `kanji/鋼.md`, `words/感銘.md`, `words/醸し出す.md`, `words/醸造.md`) and `kanji/錯.md` header addition:** Confirmed body-unchanged in `learner.diff` and `selector-binding.json`; no learner-visible comprehensibility regressions.
- **Narrow-screen table readability:** All six right-edge scroll captures (`mobile-00-right.png` through `mobile-05-right.png`) show the full "Typical words" column reachable and legible without right-edge clipping in the local HTML preview.

## Optional
- **Original optional suggestions (`optional`):** Non-blocking; none requires mandatory action and none affects the CLEAN verdicts.

## Limits
- **Bounded scope:** Confirmation covered the 14 changed articles in `0b179ddb4f7031845972d83c7326d1be561b1b88`; unchanged articles from the initial 41-article roster were not reread.
- **Facet boundary & disclosed raw diagnostics:** This review does not certify factual/dictionary accuracy or quiz safety. Disclosed raw red `lint` diagnostics (25 errors / 49 warnings), raw red `reading_options` (`錯`/`おく` conservative candidate-superset analysis), and the five nonfatal `quiz_safety` Notes warnings (`酷–残`, `醸–致`, `鋼–刀`, `鋼–剣`, `錯–非`) from `evidence-summary.txt` remain outside this facet and are not relabeled as passes.
- **Render evidence qualification:** All 22 inspected PNGs are off-path draft renders (GitHub Markdown API + local HTML layout, retaining their off-path/base-version `ce849ba1b68e069f` banners) bound to committed bytes via `render-binding.json` (with explicit 31-line CRLF normalization for `words/錯誤.md`). They are not fresh committed-page renders and do not establish native Android WebView/device layout or touch-scroll discoverability.