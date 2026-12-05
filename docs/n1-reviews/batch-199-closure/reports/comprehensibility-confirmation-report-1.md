# Original-Reviewer B199 Comprehensibility & Scoped-Coverage Confirmation

## Snapshot
- **Corrected candidate:** signed local UNPUBLISHED `f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7`
- **Initial candidate:** `a889f372d60b56792c7d8e768c6448e7d799aaf5`
- **Accepted base:** `8be6fc0e22dc1a0eea45ad2467f9b73316adb79b`
- **contentVersion:** `863bba5d5ea68add`
- **Render provenance:** All 19 confirmation captures (`b199-render-corrected` and `b199-review-scroll`) are fresh corrected-body captures rendered via GitHub Markdown API (`mode=gfm`) + local responsive CSS in Playwright headless Microsoft Edge (`1280x900` desktop, `390x844` mobile), byte-bound to `f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7` (`render-binding.json`). Not Android, physical phone, native-font, or touch acceptance.

## Scope & Inspected Artifacts
- **Observable model identity:** Declared runtime model in system metadata is `Gemini 4 Neon` (`gemini-4-neon`); self-reported/declared only, not independent telemetry proof.
- **Packet files read (serially, 1 tool call per turn, in `b199-confirm-f5fc27a3df6f`):** `overview.txt`, `inventory.json`, `learner.diff` (complete), `articles-01.txt` (complete: `kanji/器.md`, `kanji/審.md`, `kanji/御.md`), `articles-02.txt` (complete: `kanji/雅.md`, `kanji/霊.md`, `words/陳列.md`, `words/陶器.md`), `selector-binding.json`, `evidence-summary.txt`, `correction-hypotheses.txt`, `original-comprehensibility.txt`, `render-binding.json`, `readability-reconciliation.json`. No peer facet reports were read.
- **Fresh corrected-body PNGs actually viewed (19 total, serially 1 per turn):**
  - `kanji/器.md`: `b199-render-corrected\desktop-03.png`, `mobile-03.png`, `b199-review-scroll\mobile-03-right.png`
  - `kanji/審.md`: `b199-render-corrected\desktop-06.png`, `mobile-06.png`, `b199-review-scroll\mobile-06-right.png`
  - `kanji/御.md`: `b199-render-corrected\desktop-08.png`, `mobile-08.png`, `b199-review-scroll\mobile-08-right.png`
  - `kanji/雅.md`: `b199-render-corrected\desktop-20.png`, `mobile-20.png`, `b199-review-scroll\mobile-20-right.png`
  - `kanji/霊.md`: `b199-render-corrected\desktop-22.png`, `mobile-22.png`, `b199-review-scroll\mobile-22-right.png`
  - `words/陳列.md`: `b199-render-corrected\desktop-31.png`, `mobile-31.png`
  - `words/陶器.md`: `b199-render-corrected\desktop-33.png`, `mobile-33.png`
- **Unchanged 31 bodies** (8 new kanji, 13 new words, 10 retained kanji) were not re-rendered and retain the original review's coverage and limits.

## Reconciliation of Original Findings & Optional Notes
- **F1 (`kanji/御.md:33-42`, Minor — Comprehensibility & Scoped coverage): RESOLVED.**
  - `## Readings` now includes `| み- | kun prefix | [御霊](../words/御霊.md) みたま — revered spirit; 御 supplies み and 霊 supplies たま |`, and the summary line below the table now reads `Metadata also preserves ギョ.` (no longer treating `み-` as unillustrated). Legacy curation (`quizOnyomi`/`quizKunyomi`) is unchanged.
  - Visually verified in `desktop-08.png`, `mobile-08.png`, and `mobile-08-right.png`: clean row alignment and full narrow-screen horizontal reachability of the `み-` row.
- **F2 (`kanji/審.md:49-54`, Minor — Comprehensibility): RESOLVED.**
  - `## Notes` bullet 1 now reads: `- The other kanji in the common words are [判](判.md), "judge; seal," in 審判 and [陪](陪.md), "accompany; assist," in 陪審.`
  - Visually verified in `desktop-06.png`, `mobile-06.png`, and `mobile-06-right.png`.
- **F3 (`kanji/器.md:49-54`, Minor — Comprehensibility): RESOLVED.**
  - `## Notes` bullet 1 now includes `and [陶](陶.md), "pottery; nurture."`
  - Visually verified in `desktop-03.png`, `mobile-03.png`, and `mobile-03-right.png`.
- **Optional notes (all 4 remain OPTIONAL, unimplemented as expected):**
  - `kanji/陳.md` (`ichidan`/`godan` inline gloss) — **OPTIONAL**
  - `kanji/陶.md` (`缶` inline gloss in mnemonic) — **OPTIONAL**
  - `kanji/奴.md` (linking `奴隷` in `## Readings` `ド` row) — **OPTIONAL**
  - `kanji/審.md` (pre-existing unchanged `"in order to"` filler in `## Meaning and origin`) — **OPTIONAL**

## Regression Check on All 7 Edited Bodies
- `kanji/器.md`, `kanji/審.md`, `kanji/御.md`: Fixes resolve F1–F3 cleanly with no comprehension, scoped-coverage, or visual-layout regressions.
- `kanji/雅.md`: `みや.び` row now notes `can function as a noun or a な-adjective` and Notes bullet 4 cleanly states `This card selects ガ through 優雅 for practice.` Recognition-only status is preserved; desktop, mobile, and right-edge table captures (`20`) are clean.
- `kanji/霊.md`: Notes bullet 4 now distinguishes `すだま for a mountain demon, archaic み for a spirit, and archaic standalone りょう or ろう for a vengeful spirit` from `The on-reading リョウ remains in current compounds such as 悪霊.` Improves clarity with no layout regression (`22`).
- `words/陳列.md`: Only `quiz_exclusions` (`展覧会`) and Dictionary related entry `1440660` changed; learner prose and captures (`31`) have no regression.
- `words/陶器.md`: `Distinctive meaning` now neutrally states `The separate historical word すえき, written 須恵器 or 陶器, names Sue ware; it is not a pronunciation to substitute freely for modern とうき.` Clear and regression-free (`33`).
- **Readability reconciliation (`readability-reconciliation.json`):** All 25 new articles and 37/38 whole touched articles pass. Whole-file `kanji/審.md` remains a failure (`FAIL filler: in order to`), reproduced at exact accepted base `8be6fc0e22dc1a0eea45ad2467f9b73316adb79b`; both newly changed passages in `kanji/審.md` pass separately (`11.0 words per sentence`, `filler: none`). Whole-article `kanji/審.md` is not claimed to pass that checker.

## Verdicts
*(CLEAN = no actionable defect established within inspected scope, not exhaustive correctness.)*

| Article / Group | Comprehensibility | Scoped Coverage |
|---|---|---|
| 7 edited bodies (`kanji/器.md`, `kanji/審.md`, `kanji/御.md`, `kanji/雅.md`, `kanji/霊.md`, `words/陳列.md`, `words/陶器.md`) | **CLEAN** | **CLEAN** |
| 31 unchanged bodies (8 new kanji, 13 new words, 10 retained kanji; retaining original review coverage) | **CLEAN** | **CLEAN** |

**Overall Confirmation Verdicts:**
- **Comprehensibility:** **CLEAN**
- **Scoped Coverage:** **CLEAN**

## Remaining Limitations
- Visual evidence is headless Microsoft Edge (`1280x900` / `390x844`) over GitHub Markdown API + local responsive CSS, not Android, physical phone, native fonts, or touch discoverability.
- The 31 unchanged bodies were not re-rendered for `f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7` and retain the original review's coverage and limits (including 10 retained kanji without desktop/mobile captures).
- Whole-file `kanji/審.md` still fails the mechanical readability filler check on unchanged baseline prose.
- Unassigned facets (linguistic/dictionary/etymological truth, quiz safety/mechanics, manifest/packaging, legacy lint, native/device execution, naturalness beyond static English comprehensibility) are not certified. This confirmation does not retroactively certify unreviewed original claims.