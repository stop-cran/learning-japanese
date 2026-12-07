## Snapshot
- Corrected signed commit: `f25e5cbbf4d61761a391f33ba0ed352b0312e817` (unpublished, clean worktree)
- Initial signed commit: `832e38bf973109d7bbac23b803214bafc272ffe8`
- Content version: `3a812523c47529f3`
- Manifest SHA256: `f472ef0b45674d0e42a5dabfa2f0bb63fc8f97701a44aaf6630221b9ea786a37`
- Execution/response model exposed: `Gemini 4 Neon` (`gemini-4-neon`)

## Scope
- Assigned facets: **COMPREHENSIBILITY** and **SCOPED COVERAGE** (separate). Correctness and quiz safety remain unassigned.
- Fresh text reads (in full, from `b207-confirmation-f25e5cbbf4d6`): `snapshot.txt`, `corrected-articles.txt` (complete `kanji/嵩.md` and `words/巌壁.md`), `learner.diff`, `article-bindings.json`, and `render-locations.json`.
- Fresh visual inspection (5 of 5 captures in `b207-review-v1-render\`):
  - `desktop-00.png` (`kanji/嵩.md`, `1280x900`) — crisp, legible, full Readings table visible at once, dangling note removed cleanly.
  - `mobile-00.png` (`kanji/嵩.md`, `390x844`) — crisp, legible, dangling note removed cleanly; Readings table is horizontally scrollable (`Reading`/`Type` visible at scroll-left, `Typical words` clipped at right edge until scrolled).
  - `mobile-00-table-00.png` (`kanji/嵩.md`, mobile table right edge) — all 5 `Typical words` rows crisp, wrapped cleanly, row boundaries aligned with `mobile-00.png` and reachable at right scroll (not simultaneously visible with `Reading`/`Type` at scroll-left).
  - `desktop-01.png` (`words/巌壁.md`, `1280x900`) — crisp, legible, updated `岸壁` comparison renders cleanly.
  - `mobile-01.png` (`words/巌壁.md`, `390x844`) — crisp, legible, no table, no clipping, updated `岸壁` comparison wraps cleanly.
- Carried scope (15 unchanged articles): Per `article-bindings.json`, all 15 other articles and all 17 front-matter blocks are byte-identical. Their initial verdicts are carried within their original scopes (9 remaining new articles full; 6 retained articles changed passages/interactions only), not newly reread or re-inspected.

## Finding Disposition
- **Initial Finding #1** (`Minor | COMPREHENSIBILITY | kanji/嵩.md:48`, dangling `"The source's 'grow worse' association"`): **Resolved.** Removing the inferred grow-worse/debt paragraph eliminates the ungrounded reference completely; `kanji/嵩.md` stays self-contained and coherent without adding new readings or examples.

## Verdicts (Changed Articles)
Correctness and quiz safety remain unassigned.

| Article | Scope | COMPREHENSIBILITY | SCOPED COVERAGE |
| --- | --- | --- | --- |
| `kanji/嵩.md` | Full corrected | CLEAN | CLEAN |
| `words/巌壁.md` | Full corrected | CLEAN | CLEAN |

- `words/巌壁.md` (`Synonyms and antonyms`): The revised `岸壁 (がんぺき)` note clearly distinguishes the quay/wharf sense from the overlapping shoreline/cliff-wall sense, highlights the differing first character, and directs learners to use spelling and context rather than sound alone, without jargon or an unsupported frequency claim.

## Regressions / Unresolved Claims
- Actionable regressions: **None.**
- Consequential unresolved claims: **None.**
- Optional suggestions from the initial report remain parked.

## Carried Verdicts (15 Unchanged Articles)
All 15 byte-identical articles (`kanji/尭.md`, `kanji/峻.md`, `kanji/嶺.md`, `kanji/巌.md`, `words/分水嶺.md`, `words/尭尭.md`, `words/峻別.md`, `words/嵩.md`, `words/嵩む.md` [full initial scope]; `kanji/分.md`, `kanji/別.md`, `kanji/壁.md`, `kanji/水.md`, `words/岩.md`, `words/峰.md` [retained-diff initial scope]) carry their prior **COMPREHENSIBILITY: CLEAN** and **SCOPED COVERAGE: CLEAN** verdicts without fresh rereading.

## Addendum: Initial Report Image-Omission Arithmetic Correction
Original report (`b207-review-runs\comprehensibility\initial\report-1.md`) is preserved unchanged. Clarifying its omission counts against the 17-article sample (9 kanji + 8 words; 44 total initial captures = 17 desktop full + 17 mobile full + 10 mobile table edges):
- **Actually inspected initially (14):** 8 mobile full captures (6 kanji: `尭`, `峻`, `嵩`, `嶺`, `巌`, `壁`; 2 words: `尭尭`, `岩`) + 6 mobile table-right-edge captures (for those 6 kanji).
- **Actually uninspected initially (30):** 17 desktop full captures + 9 mobile full captures (3 kanji: `分`, `別`, `水`; 6 words: `分水嶺`, `峻別`, `嵩`, `嵩む`, `巌壁`, `峰`) + 4 mobile table-right-edge captures (`分` ×2, `別` ×1, `水` ×1).
- The initial prose phrases `"remaining 9 word articles"` and `"remaining 11 mobile captures"` were arithmetic slips; the corrected figures are **6 remaining word articles** and **13 remaining mobile captures** (9 full + 4 table edges).

## Limits
- Headless Edge + GitHub Markdown API captures (`b207-review-v1-render\`) remain distinct from Android reader rendering, physical-phone fonts, and accessibility acceptance.
- Unassigned facets (correctness, quiz safety, manifest/archive integrity) were not reviewed.