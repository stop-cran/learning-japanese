Snapshot:
- Signed learner correction: `f58b959706e0b96ab087a58c9a4fdfcde6e56e03` (`contentVersion: dd8ea675258e6a6f`)
- Prior initial candidate: `b844f9b66ce9a01855f5dd07a466ca3d22f22e1e` (`contentVersion: a2108c4cfdb10a72`)
- Base/selection base: `48921d4f1b586fd53e14c2e9c91a31f3487a2a3f`
- Read-only confirmation of immutable `f58b959706e0` learner content only; no edits, commits, pushes, or assertions about separate audit-code/integration status.

Scope:
- Assigned facets: Comprehensibility (primary) and Scoped coverage (separate). Correctness and Consistency/quiz safety: UNASSIGNED.
- Texts read in full (all 17 active learner articles from `b209-confirmation-f58b959706e0`): `common-01.txt`, `common-02.txt`, `reused-01.txt`, `reused-02.txt`, plus `snapshot.txt`, `article-delta-01.txt`, `prior-comprehensibility-01.txt`, `native-type-report-01.txt`, `new-comparisons-01.txt`, and `render-locations-01.txt`.
- Changed articles re-verified in full (8): `kanji/厚.md` (retained delta), `kanji/恕.md`, `kanji/惇.md`, `kanji/惣.md`, `kanji/慧.md`, `words/忠恕.md`, `words/惇厚.md`, `words/惣菜.md`.
- Byte-unchanged articles re-read in full from current bundles with prior verdicts confirmed carried (9): `kanji/惟.md`, `words/思惟.md`, `words/慧眼.md`; retained deltas `kanji/忠.md`, `kanji/思.md`, `kanji/眼.md`, `kanji/総.md`, `kanji/菜.md`, `words/おかず.md`.
- Visual/pixel inspection (21 of 45 current captures in `b209-review-corrected-v1-render`; all 21 visually confirmed to carry `Content version dd8ea675258e6a6f` header; GFM + local responsive CSS in Playwright headless Edge on Windows):
  - Desktop full-page (8): `desktop-00.png` (厚), `desktop-03.png` (恕), `desktop-04.png` (惇), `desktop-06.png` (惣), `desktop-07.png` (慧), `desktop-12.png` (忠恕), `desktop-14.png` (惇厚), `desktop-15.png` (惣菜).
  - Mobile full-page (8): `mobile-00.png` (厚), `mobile-03.png` (恕), `mobile-04.png` (惇), `mobile-06.png` (惣), `mobile-07.png` (慧), `mobile-12.png` (忠恕), `mobile-14.png` (惇厚), `mobile-15.png` (惣菜).
  - Mobile reading-table right-edge (5): `mobile-00-table-00.png` (厚), `mobile-03-table-00.png` (恕), `mobile-04-table-00.png` (惇), `mobile-06-table-00.png` (惣), `mobile-07-table-00.png` (慧).
  - Omitted (24 of 45 captures, all for the 9 byte-unchanged articles): `desktop-01/02/05/08/09/10/11/13/16.png`, `mobile-01/02/05/08/09/10/11/13/16.png`, `mobile-01/02/05/08/09/10-table-00.png`.
  - No unreadable, clipped, or misformatted regions observed in any of the 21 inspected captures.
- Exposed response model: `gemini-4-neon` (Gemini 4 Neon); launch label not separately exposed to this child session.

Verdicts (17/17 CLEAN on assigned facets):
- `kanji/恕.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/惇.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/惟.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged from `b844f9b66ce9`)
- `kanji/惣.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (previously NEEDS FIX on Comprehensibility; resolved)
- `kanji/慧.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/忠恕.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/思惟.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged from `b844f9b66ce9`)
- `words/惇厚.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/惣菜.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `words/慧眼.md`: Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged from `b844f9b66ce9`)
- `kanji/厚.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED
- `kanji/忠.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged)
- `kanji/思.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged)
- `kanji/眼.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged)
- `kanji/総.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged)
- `kanji/菜.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged)
- `words/おかず.md` (retained delta): Comprehensibility CLEAN | Scoped coverage CLEAN | Correctness UNASSIGNED | Consistency UNASSIGNED (unchanged)

Reconciliation of original finding & check of all 8 changed scopes:
1. Original Finding #1 [minor | Comprehensibility] `kanji/惣.md:30-35` — **RESOLVED**. `Rows marked **source-only** are reference readings, not selected for practice.` now appears immediately under `## Readings` above the table, matching `恕`/`惇`/`惟`/`慧`, and renders cleanly in `desktop-06.png` and `mobile-06.png`.
2. Substantive edits across the other 7 changed scopes — **No comprehensibility or scoped-coverage regressions**:
   - `kanji/恕.md`: Moving `The upper part is 如, not the 奴 in [怒](怒.md), anger.` into `## Notes` alongside `急`/`忘` improves visual-comparison grouping and keeps `## Meaning and origin` focused.
   - `kanji/惇.md` & `kanji/厚.md`: Clear distinction between the app's model/teaching spelling `惇厚` and the Digital Daijisen / Nihon Kokugo Daijiten headword `敦厚`; new `衷`/`允` Notes paragraph in `惇` clearly explains sincerity overlap without overstating exclusivity.
   - `kanji/慧.md`: New `鋭`/`弁` Notes paragraph accurately reflects `kanji/鋭.md` (keen perception vs sharp edges) and `kanji/弁.md` (discerning sense among other meanings) from `new-comparisons-01.txt`, keeping English-association caveats clear.
   - `words/忠恕.md`: Narrowed `title`/H1 (`Confucian principle of sincerity and consideration`), removed `typing_alternatives: [惇厚]`, and updated `## Meaning` / `## Synonyms and antonyms` clearly explain the narrower practice clue while preserving the broader dictionary meaning and contrasting `惇厚`.
   - `words/惇厚.md`: Removed `typing_alternatives: [忠恕]`, clearer headword vs teaching-spelling prose in `## Meaning`, and updated `忠恕` comparison in `## Synonyms and antonyms` match observed `native-type-report-01.txt` verdicts (`惇厚` Exact, `とんこう` KanaOnly, `敦厚`/`忠恕`/`ちゅうじょ` Wrong, hint `Start with 惇`).
   - `words/惣菜.md`: Updated `typing_hint: Start with 惣 or お` and updated Typing quiz prose (`The cue allows 惣 for 惣菜 or お for おかず; it does not request the other spelling 総菜.`) are clear, symmetric with `words/おかず.md`, and match `native-type-report-01.txt` (`惣菜` Exact, `おかず` Alternative, `総菜` Wrong).

Findings:
- None.

Optional (carried unapplied, nonblocking):
- Prior optional notes (internal workflow terms like "frozen"/"pinned" in `恕`/`惇`/`惟`/`慧`, hard-wrapped paragraph in `words/おかず.md`, optional `(おもう)` gloss after `惟う` in `kanji/惟.md`) remain unapplied and remain nonblocking.

Limits:
- Visual inspection covered the 21 requested fresh captures for the 8 changed articles (`dd8ea675258e6a6f`); the 24 captures for the 9 byte-unchanged articles were not visually inspected in this pass.
- Rendered previews are GFM + local responsive CSS in Playwright headless Edge on Windows (`1280x900` / `390x844`), not native Android reader, physical phone hardware, or Android font coverage (inherited U+2EAF in `kanji/総.md` remains uncleared for Android).
- Native Type evidence (`native-type-report-01.txt`) covers finite JVM runs and selected inputs; Android UI feedback wording, hint formatting, importer/database/scheduler behavior, and the separate audit-code parser issue remain outside this review's scope and unverified.
- Retained articles were reviewed only for their changed passages and direct interactions, not re-certified in full. Correctness and Consistency/quiz safety are UNASSIGNED.