Snapshot: b844f9b66ce9a01855f5dd07a466ca3d22f22e1e (base/selection base 48921d4f1b586fd53e14c2e9c91a31f3487a2a3f; contentVersion a2108c4cfdb10a72; no uncommitted changes added by this read-only review).

Scope:
- Facets assigned: Comprehensibility (primary) and Scoped coverage (separate). Correctness and Consistency/quiz safety: UNASSIGNED.
- Texts read in full: all 10 new learner articles (`kanji/恕.md`, `kanji/惇.md`, `kanji/惟.md`, `kanji/惣.md`, `kanji/慧.md`, `words/忠恕.md`, `words/思惟.md`, `words/惇厚.md`, `words/惣菜.md`, `words/慧眼.md` via `common-01.txt`, `common-02.txt`, plus `kanji-惣.md` for line verification) and all 7 retained articles plus diffs (`kanji/厚.md`, `kanji/忠.md`, `kanji/思.md`, `kanji/眼.md`, `kanji/総.md`, `kanji/菜.md`, `words/おかず.md` via `reused-01.txt`, `reused-02.txt`, `changed-01.txt`). Retained verdicts cover changed passages and direct interactions only.
- Source/mechanical files read: both `snapshot.txt` files, `rubric-01.txt`, `comprehension-agent-01.txt`, `format-01.txt`, `n1-contract-01.txt`, `primary-01.txt`, `source-publisherObservations-01.txt`, `native-type-report-01.txt`, `android-TypedAnswer-01.txt`, `validator-valid_word_typing_hint-01.txt`, `native-kanji-meaning-01.txt`, `native-words-meaning-01.txt`, `canonical-and-readability-01.txt`, `render-locations-01.txt`, `render-locations-02.txt`.
- Visual/pixel inspection (21 of 45 captures in `b209-author-v2-render`, GFM + local responsive CSS in headless Edge; all carry historical header `e9f820e791a54c52`, bodies hash-bound to `a2108c4cfdb10a72`):
  - Mobile full-page (12): `mobile-03.png` (恕), `mobile-05.png` (惇), `mobile-06.png` (惟), `mobile-07.png` (惣), `mobile-08.png` (慧), `mobile-13.png` (忠恕), `mobile-14.png` (思惟), `mobile-16.png` (惇厚), `mobile-17.png` (惣菜), `mobile-18.png` (慧眼), `mobile-10.png` (総), `mobile-12.png` (おかず).
  - Mobile reading-table right-edge (7): `mobile-03-table-00.png` (恕), `mobile-05-table-00.png` (惇), `mobile-06-table-00.png` (惟), `mobile-07-table-00.png` (惣), `mobile-08-table-00.png` (慧), `mobile-09-table-00.png` (眼), `mobile-10-table-00.png` (総).
  - Desktop full-page (2): `desktop-07.png` (惣), `desktop-17.png` (惣菜).
  - No unreadable or clipped regions observed in any inspected capture. Remaining 24 captures (15 desktop full-page, 5 retained mobile full-page for 厚/忠/思/眼/菜, 4 retained mobile table-edge for 厚/忠/思/菜) were not visually inspected.
- Reviewer model: runtime-disclosed response model `gemini-4-neon` (Gemini 4 Neon); launch label not separately exposed to this child session.

Verdicts:
- `kanji/恕.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/惇.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/惟.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/惣.md`: Comprehensibility NEEDS FIX | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/慧.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/忠恕.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/思惟.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/惇厚.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/惣菜.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/慧眼.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/厚.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/忠.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/思.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/眼.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/総.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/菜.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/おかず.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED

Findings:
1. [minor | Comprehensibility] `kanji/惣.md:30-35`
   - Claim & learning impact: The `## Readings` table labels the `すべ.て` row `source-only: 惣て すべて — all; everything; a rare spelling in the same family as [全て](../words/全て.md).` (matching `quizKunyomi: []`), but omits the explanatory lead-in sentence that defines `source-only` for the learner. Unlike all four sibling new kanji cards (`kanji/恕.md`, `kanji/惇.md`, `kanji/惟.md`, `kanji/慧.md`), a learner reading `kanji/惣.md` standalone is not told that `source-only` means a reference reading excluded from quiz practice.
   - Remedy: Add `Rows marked **source-only** are reference readings, not selected for practice.` between `## Readings` and the table in `kanji/惣.md`, matching `恕`/`惇`/`惟`/`慧`.
   - Evidence: `kanji-惣.md` lines 31-36 (source lines 30-35), `common-01.txt` (all four sibling cards carry the lead-in), and visual confirmation in `desktop-07.png` and `mobile-07.png`.
   - Confidence: High.

Optional:
- Internal workflow terminology in learner prose (`kanji/恕.md`, `kanji/惇.md`, `kanji/惟.md`, `kanji/慧.md`): phrases such as "outside the frozen reading list", "outside the frozen kun list", "not the frozen シュン", "The frozen label さとい", and "The pinned JMdict families" reflect repository-authoring terminology. They are understandable in context, so not blocking, but replacing "frozen … list" / "pinned JMdict families" with learner-facing phrasing (e.g., "this card's reading list" / "the reference dictionary snapshot") would read more naturally for an English-speaking learner.
- `words/おかず.md:38-41` (visual note from `mobile-12.png`): the newly added `**Typing quiz (updated apps):**` paragraph is hard-wrapped at ~65 columns to match the inherited file's Markdown style, which causes ragged line breaks in GFM-rendered mobile preview (`mobile-12.png`). Nonblocking and consistent with surrounding inherited paragraphs; unwrapping into a single line would render more smoothly in GFM.
- `kanji/惟.md` Notes: adding `(おもう)` after `惟う` (`JMdict keeps standalone 惟う (おもう) as a search-only spelling`) would make the reading immediately visible without scanning back to the start of the paragraph.

Limits:
- Visual inspection covered 21 of 45 screenshots (all 10 new articles on mobile, all 5 new kanji mobile table right edges, 4 key retained mobile/table captures, and 2 desktop full-page captures); the remaining 24 captures were not visually inspected.
- Rendered previews are GFM + local responsive CSS in Playwright headless Edge on Windows (`1280x900` / `390x844`), not the Android reader, physical phone hardware, or Android font coverage. In particular, Windows rendering of inherited U+2EAF (`⺯`) in `kanji/総.md` (`mobile-10.png`) does not clear Android font coverage.
- Publisher dictionary observations are carried author evidence, not fresh live retrieval by this reviewer.
- Native choice and Type evidence (`native-kanji-meaning-01.txt`, `native-words-meaning-01.txt`, `native-type-report-01.txt`) covers finite JVM runs and selected inputs; actual Android UI feedback wording, hint display formatting, importer/database/scheduler behavior, and arbitrary quiz pools remain unverified.
- Retained articles were reviewed only for their changed passages and direct interactions, not re-certified in full. Correctness and Consistency/quiz safety were not assigned.