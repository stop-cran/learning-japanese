Snapshot: 905d3f665706fcb7c2172ce1d04af9e6022f32f0 (contentVersion 0e65ad074e7a7033; manifest SHA256 5a6d169c3f767266ba06e9ac526ee6b15e4c699d2dad1401945afa704cfafc5b). Additive confirmation packet: b208-confirmation-905d3f665706 (inventory SHA256 28fdb0e5a485e1d32196cdb8e80f1930e489e89bfabf1912a4f0ad88381a774f). Read-only, strictly serial confirmation; no edits, no nested reviewers.

Scope:
- Reviewer model (exposed execution/response model): Gemini 4 Neon (gemini-4-neon).
- Assigned facets: COMPREHENSIBILITY (primary) and SCOPED COVERAGE (assessed separately). Correctness and consistency/quiz safety remain UNASSIGNED (actual quiz-engine/grading effects are not verified here).
- Fresh text reads (all 14 packet files read in place serially, full extents, no failures/truncations/denials): `snapshot.txt`, `inventory.json`, `article-bindings.json`, `changed-articles-01.txt`, `changed-articles-02.txt`, `changed-articles-03.txt`, `learner-diff-01.txt`, `learner-diff-02.txt`, `scope-and-source-delta.json`, `prior-comprehensibility-report1-01.txt`, `prior-comprehensibility-report2-01.txt`, `glyph-correction.json`, `official-pdf-source.json`, `glyph-probe.json`, `glyph-image-index.json`, `render-scope.json`, `changed-render-index-01.txt`. Other facet reports were not consulted.
- Fresh pixel inspections (23 images inspected serially; no clipped/unreachable table cells or layout regressions observed):
  - 3 source/probe images (`b208-glyph-adjudication`): `joyo-p140-match01.png`, `notes-default.png`, `notes-enlarged-same-font.png`.
  - 13 changed-article mobile full captures: 2 fresh at CV `0e65ad074e7a7033` (`b208-glyph-render\mobile-02.png` [包], `mobile-05.png` [巴]) and 11 at CV `8e254a4d5713b13a` in the preview header for byte-identical bodies (`b208-review-v5-render\mobile-05.png` [巽], `mobile-07.png` [庄], `mobile-08.png` [弘], `mobile-09.png` [彦], `mobile-10.png` [彬], `mobile-13.png` [俊彦], `mobile-14.png` [俊足], `mobile-16.png` [巽位], `mobile-17.png` [広報], `mobile-18.png` [庄屋], `mobile-19.png` [文質彬彬]).
  - 7 changed-article mobile table-right-edge captures: 2 fresh (`b208-glyph-render\mobile-02-table-00.png` [包], `mobile-05-table-00.png` [巴]) and 5 at older preview CV (`b208-review-v5-render\mobile-05-table-00.png` [巽], `mobile-07-table-00.png` [庄], `mobile-08-table-00.png` [弘], `mobile-09-table-00.png` [彦], `mobile-10-table-00.png` [彬]).
- Omitted captures (explicitly disclosed; not claiming all 56 captures were checked): all 13 desktop full captures for changed articles (`b208-glyph-render\desktop-02,05.png` and `b208-review-v5-render\desktop-05,07,08,09,10,13,14,16,17,18,19.png`) and all 23 captures for the 8 unchanged article bodies (which carry prior initial-review verdicts).

Reconciliation of Initial Findings:
- **F1 (was Medium, `kanji/巴.md:44`) — WITHDRAWN (original report preserved; stronger evidence overturns original glyph claim):**
  - Direct pixel inspection of `joyo-p140-match01.png` (2010 Joyo Kanji Table PDF p. 140, `IPAexJyouyouMincho01`) unambiguously shows `包` with an **open upper-left** inner shape (left inner vertical stroke begins at the middle horizontal bar, not the top horizontal).
  - Direct pixel inspection of `notes-default.png` (16px Yu Gothic) and `notes-enlarged-same-font.png` (64px Yu Gothic) confirms the same open upper-left interior in `包`, matching standalone `己` and the `己` inside `起`, and clearly distinct from closed-loop `巳`.
  - My initial F1 misread the small 16px preview pixels while relying on the pre-existing inaccurate `kanji/包.md:22` mnemonic ("巳-like inner block"). I agree with withdrawing original C3-F1 rather than claiming a closed-loop edit fixed it.
  - The final prose in both `kanji/巴.md:44` ("whose usual modern Japanese form has a 己-like interior rather than 巴. 起 also contains 己 beside 走.") and coupled retained `kanji/包.md:22` ("In the usual modern Japanese form, picture the outer 勹 shape curling around the 己-like inner strokes...") plus the 2010 Joyo p. 140 citations cleanly resolves the cross-article contradiction and appropriately qualifies regional/font variation ("usual modern Japanese form").
- **F2 (was Minor, `kanji/巽.md:46`) — RESOLVED:** Replaced internal jargon ("not safe meaning contrasts") with plain learner-facing overlap guidance and English glosses for all four linked kanji (`風`, "wind"; `譲`, "yield"; `恭`, "reverent"; `敬`, "respect").
- **F3 (was Minor, `kanji/彦.md:37`, `words/文質彬彬.md:40`) — RESOLVED:** Replaced undefined "Nikkoku" with "the dictionary Nihon Kokugo Daijiten" in both articles, matching the citation lines.

Assessment of Other Changed Learner-Facing Tasks and Explanations:
- `words/巽位.md`: Updated title "southeast (traditional on-reading compound)" and added "Both parts use on readings, the Sino-Japanese readings." — clear and self-contained for learners.
- `words/庄屋.md`: Updated title "historical village headman (especially Kansai)" — clear and consistent with body and `名主` (Kanto) contrast.
- `kanji/彬.md` & `words/文質彬彬.md`: Added "plain simplicity" interpretation alongside inner substance — clearly integrated across sections without clutter.
- `words/広報.md`: Narrowed title to "public-relations work", added `掲示` (けいじ) contrast, and kept public-relations work vs. bulletin distinction explicit.
- `words/俊彦.md` & retained `words/俊足.md`: Added clear, learner-facing one-way typing-quiz explanation ("(updated apps)") and `駿足` distinction. Actual grading/engine behavior remains unassigned (consistency facet).
- `kanji/庄.md` & `kanji/弘.md`: Frontmatter `quiz_exclusions` additions only; no learner-facing regressions.

Per-Article Verdicts (21 scopes; Correctness and Consistency/Quiz Safety UNASSIGNED; retained verdicts cover changed passages/interactions only):
Changed since initial review (13):
- `kanji/包.md` (retained mnemonic/source link): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/巴.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/巽.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/庄.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/弘.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/彦.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/彬.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/俊彦.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/俊足.md` (retained typing-quiz/source delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/巽位.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/広報.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/庄屋.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/文質彬彬.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN

Unchanged since initial review (8; carrying prior scoped verdicts):
- `words/巴.md`: COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)
- `kanji/位.md` (retained delta): COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)
- `kanji/俊.md` (retained delta): COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)
- `kanji/報.md` (retained delta): COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)
- `kanji/屋.md` (retained delta): COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)
- `kanji/広.md` (retained delta): COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)
- `kanji/文.md` (retained delta): COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)
- `kanji/質.md` (retained delta): COMPREHENSIBILITY = CLEAN (carried); SCOPED COVERAGE = CLEAN (carried)

Regressions / Consequential Uncertainty: None established in COMPREHENSIBILITY or SCOPED COVERAGE.

Optional (nonblocking polish):
- `words/俊足.md:34` (new): Adding `(しゅんげん)` after `[俊彦](俊彦.md)` would give learners its reading inline without clicking through.
- Prior nonblocking polish items remain optional (`kanji/彦.md:28` romanization for `字通`; `words/文質彬彬.md:20` "the dictionary's headword mark is expanded here"; repeating short register labels on retained `## Common words` bullets in `位`/`俊`/`文`/`質`; phrasing of "search form"/"database flag" in `kanji/弘.md:35` & `words/文質彬彬.md:40`).

Limits:
- Correctness and consistency/quiz safety (including actual app grading/selector behavior) remain unassigned.
- Desktop captures (13 changed) and unchanged-article captures (23) were omitted in this confirmation.
- Supplied renders are Playwright/Edge GitHub Markdown + local CSS previews (with Yu Gothic on Windows), not Android reader or physical-device font tests.
- Retained-article verdicts (`kanji/包.md`, `words/俊足.md`, and the 7 carried retained kanji) cover only the changed passages and their direct interactions.