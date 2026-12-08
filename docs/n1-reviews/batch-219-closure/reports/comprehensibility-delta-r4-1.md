B219 confirmation review — comprehensibility and scoped coverage for signed correction `f744f8514800e43615198a60ba6d4e2976a204ba` (parent `4705540a243de734e8d9d0314383179717321a09`, `contentVersion: 7b711a15b095b92c`, manifest `f75d96ccc6abc086221b47c3ec454a582b52bb9d86767bb8a4b95fdda2f74e85`), for an English-speaking learner.

### 15-Row Verdict Table

| path | comprehensibility | scoped coverage |
| --- | --- | --- |
| `kanji/燎.md` | CLEAN | CLEAN |
| `kanji/燦.md` | CLEAN | CLEAN |
| `kanji/爾.md` | CLEAN | CLEAN |
| `kanji/玖.md` | CLEAN | CLEAN |
| `kanji/九.md` | CLEAN | CLEAN |
| `kanji/原.md` | CLEAN | CLEAN |
| `kanji/来.md` | CLEAN | CLEAN |
| `kanji/火.md` | CLEAN | CLEAN |
| `kanji/然.md` | CLEAN | CLEAN |
| `words/燎原の火.md` | CLEAN | CLEAN |
| `words/燦然.md` | CLEAN | CLEAN |
| `words/爾来.md` | CLEAN | CLEAN |
| `words/九.md` | CLEAN | CLEAN |
| `words/以後.md` | CLEAN | CLEAN |
| `words/以降.md` | CLEAN | CLEAN |

### Targeted Assessment

1. **`以後` / `以降` / `爾来` Type-acceptance paragraphs & contrasts:** Clear and accurate.
   - `words/以後.md` names the exact Type prompt (“after; from then on”), states that it accepts `[爾来](爾来.md) (じらい)` as a formal adverb for “since then” after an already-mentioned event, explicitly notes the one-way rule (“The reverse does not apply: 爾来's own prompt asks for that spelling”), and cleanly contrasts `以後`'s forward-from-now use (`以後、気をつけます`, already read and translated in `## Meaning` above) against `爾来` counting from an earlier event.
   - `words/以降.md` names its exact Type prompt (“from a point onward; since”), explains `爾来` as close to `それ以降` (also defined above in `## Meaning`), states the same one-way boundary, and cleanly contrasts `以降`'s direct attachment to a time point including a future one (`来週以降の予定`, also read and glossed in `## Meaning`) against `爾来` standing on its own as an adverb.
   - `words/爾来.md` links `[以後](以後.md)` and `[以降](以降.md)` with readings and exact prompt glosses, explains that those prompts accept `爾来` for their “since then” sense while `爾来`'s own cue requires the spelling `爾来`, and explicitly states “This does not make the three words interchangeable.”
   - All three paragraphs match the installed Type-grading matrix in `08-type-installed.tsv` and `23-reverse-type-context.json` (`以後` + `爾来` → `Alternative`, `以降` + `爾来` → `Alternative`, `爾来` + `以後`/`以降`/`以来` → `Wrong`).

2. **`kanji/爾.md` Notes paragraph on `伊` and `之`:** Understandable and accurate.
   - Adding `伊` and `之` to `quiz_exclusions` is paired with a concise, learner-friendly explanation: “Older writing also uses [伊](伊.md) for ‘that one’ and [之](之.md) for ‘this.’ In 爾来, the ‘that’ points back to a **time**; neither 伊 nor 之 replaces 爾 in this word.” Both local links are valid and the temporal boundary is clear without jargon.

3. **`"sense 1 / compare entries"` Dictionary lines:** Clear.
   - `words/燎原の火.md` (`entry 2836264, sense 1 (燎原の火); compare entries 1179110 and 1495740`), `words/燦然.md` (`entry 1303690, sense 1 (燦然); compare entries 1003570, 1265080 and 1589890`), and `words/爾来.md` (`entry 1316910, sense 1 (爾来); compare entries 1316900, 1155210 and 1006980`) now cleanly distinguish the card's primary JMdict entry and sense from comparative entries.

4. **Regression check (these changes + PR #79 integration merge):** No regressions in the 15 paths.
   - `24-upstream-integration.diff` only edits body text on `words/こちら.md`, `words/こっち.md`, `words/そちら.md`, and `words/そっち.md` (outside scope, no direct links or interactions with B219 paths), plus regenerated `manifest.json` and base-commit metadata in `batch-219-membership.json` and `batch-219-progress.json`.
   - `19-reciprocity.json` reports `directionsFailed: []` and `requiredAbsent: []`; `15-links.json` reports 103 local links checked and all 25 external URLs HTTP 200.

### Reconciliation of Prior Optional Suggestions

Both optional non-blocking suggestions from `b219-review-runs/comprehensibility/initial/report-1.md` remain unchanged in `f744f851`, as expected for non-blocking polish items:
1. `words/燦然.md` (`## Synonyms and antonyms`): “Neither comparison means that 燦然 requires flickering” — still accurate; unchanged, non-blocking.
2. `words/爾来.md` (`typing_hint: Two kanji; 爻 in first, 来 last.`): still accurate and aligned with `kanji/爾.md`'s radical label; unchanged, non-blocking.

### New Findings

None.

### Sources Actually Read

- Frozen packet `b219-f744f8514800-blind`: `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json` (lines 1–250, 251–500, 501–end), `05-selected-families.xml`, `17-since-initial-review.diff`, `24-upstream-integration.diff`, `25-since-r3i.diff`, `23-reverse-type-context.json`, `08-type-installed.tsv`, `15-links.json`, `19-reciprocity.json`, `11-render-index.json`.
- Prior report: `b219-review-runs/comprehensibility/initial/report-1.md`.

### Visually Observed vs. Accepted as Recorded

- **Visually inspected (direct image view in `b219-f744f8514800-render`):** `desktop-07.png` and `mobile-07.png` (`kanji/爾.md`), `desktop-10.png` and `mobile-10.png` (`words/以後.md`), `desktop-11.png` and `mobile-11.png` (`words/以降.md`), and `desktop-14.png` and `mobile-14.png` (`words/爾来.md`). All 8 captures show clean typography, legible links, proper wrapping of the new Notes and `Synonyms and antonyms` paragraphs, and no clipped text.
- **Accepted as recorded (not re-executed):** Installed Type-grading trials (`08-type-installed.tsv`, `23-reverse-type-context.json`), HTTP-200 external link reachability and local link count (`15-links.json`), reciprocity check (`19-reciprocity.json`), and render manifest hashes (`11-render-index.json`).

### Optional Suggestions

None beyond the two carried-over non-blocking polish notes reconciled above.

### Limits

- Render captures are headless Edge HTML/CSS previews (`Python-Markdown`), not native Android handset rendering or live spaced-repetition session tests.
- External dictionary URLs and stock Android source (`WordQuizScreen.kt`) were not freshly fetched; status and source-line references were accepted as recorded in `15-links.json` and `23-reverse-type-context.json`.
- Strictly read-only; no other reviewers' reports, session histories, or author rationale were consulted; every tool call was issued singly and serially.