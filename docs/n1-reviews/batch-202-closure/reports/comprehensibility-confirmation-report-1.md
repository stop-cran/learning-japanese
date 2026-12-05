Snapshot: 02e92033219e8703616b1aa7d8e0fde3e32565da (contentVersion d120cecf5f4d0fdc; integrated base 8c9644c276fef74938f5bfc3c056181ee19c94db; initial reviewed snapshot 92667b1f6e4b3459db0bc38f0417984b0c548886). Read-only original-reviewer confirmation; no edits or files created.

Scope:
- Facets reviewed: comprehensibility and scoped coverage (assessed separately). Correctness and quiz machinery remain unassigned and unreviewed.
- Newly inspected in `b202-confirm-02e92033219e` (inventory SHA `f3938ea127ad9c390cc5e95ce800d3d4fabc5dcd363d5f7575c02dc89b7b090d`):
  - Text/metadata files read: `inventory.json`, `overview.txt`, complete `learner.diff`, complete `revised-01.txt` (all 5 revised articles: `kanji/也.md`, `words/にわたって.md`, `words/一之宮.md`, `words/也.md`, `words/心頭を滅却すれば火も亦涼し.md`), `render-locations-01.txt`, `bindings-01.txt`.
  - Current rendered PNGs visually inspected (12 images): `desktop-02.png`, `mobile-02.png`, `desktop-17.png`, `mobile-17.png`, `desktop-19.png`, `mobile-19.png`, `desktop-20.png`, `mobile-20.png`, `desktop-22.png`, `mobile-22.png` in `b202-confirm-render-final`; `mobile-02-right.png` and `mobile-22-right.png` in `b202-confirm-scroll-final`.
- Carried forward from initial review (`92667b1f6e4b3459db0bc38f0417984b0c548886`, verified byte-unchanged in `bindings-01.txt`):
  - Full reads of the 5 unchanged new articles (`kanji/之.md`, `kanji/亘.md`, `kanji/亦.md`, `kanji/亨.md`, `words/亨通.md`), all 13 unchanged retained articles (`kanji/一,却,宮,布,心,涼,渡,滅,火,通,頭.md`, `words/これ,また.md`) and their B202 diffs, `rubric-01.txt`, `format-01.txt`, `external-01.txt`, and 34 initial desktop/mobile/right-edge/tile PNG captures.

Reconciliation of original finding and optional notes:
1. Finding 1 (minor, comprehensibility, `kanji/也.md:40`): **RESOLVED**.
   - The `なり` row now reads: `[也](../words/也.md) なり — a written amount-ending suffix; 金参万円也 (きんさんまんえんなり) means an exact sum of 30,000 yen. Here 参 is a formal way to write 三 (three).`
   - Verified in `learner.diff`, `revised-01.txt`, `desktop-02.png`, `mobile-02.png`, and `mobile-02-right.png`. The formula is now independently readable on the kanji card with no layout clipping or overflow.
2. Optional note 1 (`words/にわたって.md`, extra contrasting Japanese example for `ずっと` / countable occasions): **OPTIONAL** (unchanged; nonblocking).
3. Optional note 2 (`words/也.md`, explicit note on monetary-prefix `金` in `金参万円也`): **OPTIONAL** (unchanged; nonblocking).
4. Optional note 3 (`words/心頭を滅却すれば火も亦涼し.md`, optional `(よみます)` kana on `読みます` in example 2): **OPTIONAL** (unchanged; nonblocking).

Regression check on the five revised articles:
- `kanji/也.md`: Clean; inline kana reading and `参` explanation resolve Finding 1 with clean desktop/mobile/right-edge rendering.
- `words/にわたって.md`: Clean; tightening line 42 to "In that use, it need not describe one unbroken activity." scopes the claim clearly to the separate-occasions use with no regression (`desktop-17.png`, `mobile-17.png`).
- `words/一之宮.md`: Clean; both revised examples clearly demonstrate `一之宮` as a shrine title with full kana readings and translations, and the follow-up note clearly flags place-name survival (`desktop-19.png`, `mobile-19.png`).
- `words/也.md`: Clean; "marks the stated sum as complete: no further amount follows" is clearer and more direct for learners (`desktop-20.png`, `mobile-20.png`).
- `words/心頭を滅却すれば火も亦涼し.md`: Clean; revising the `滅却すれば` gloss to "if/when one clears away; すれば expresses a general condition here" and adding the Gakken `ば` reference improves clarity with clean desktop/mobile/right-edge table rendering (`desktop-22.png`, `mobile-22.png`, `mobile-22-right.png`).

Verdicts (correctness and quiz machinery: unreviewed for all):
- Revised articles (5 — `kanji/也.md`, `words/にわたって.md`, `words/一之宮.md`, `words/也.md`, `words/心頭を滅却すれば火も亦涼し.md`): scoped coverage **CLEAN** | comprehensibility **CLEAN**.
- Unchanged new articles (5 — `kanji/之.md`, `kanji/亘.md`, `kanji/亦.md`, `kanji/亨.md`, `words/亨通.md`, carried forward): scoped coverage **CLEAN** | comprehensibility **CLEAN**.
- Unchanged retained articles (13 — `kanji/一,却,宮,布,心,涼,渡,滅,火,通,頭.md`, `words/これ,また.md`, carried forward): scoped coverage **CLEAN** | comprehensibility **CLEAN**.

Findings: None remaining.

Limits:
- Unassigned facets (`correctness`, `consistency/quiz safety`, full quiz machinery, and linguistic accuracy beyond supplied packet evidence) were not reviewed.
- No fresh live external dictionary or web retrievals were performed; neither the 41 pinned JMdict families nor the 158 comparison articles were read.
- Visual checks are GitHub-Markdown/local-CSS renders in headless Edge at 1280px and 390px, not native Android app rendering, device CJK font verification, or physical-phone touch-scroll acceptance. The 18 unchanged articles rely on carried-forward initial reads/renders (including 8 retained mobile/tile captures; the remaining retained desktop/right-edge PNGs were not individually opened).
- Launch label is not independently verified actual-model evidence; parent will audit execution records.