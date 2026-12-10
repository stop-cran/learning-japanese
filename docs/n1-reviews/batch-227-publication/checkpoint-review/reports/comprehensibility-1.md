B227 issue-checkpoint wording confirmation (round 2) — comprehensibility facet (wording review only; not authorization to post)

Draft reviewed: `01-draft.md` (SHA-256 `eb4050ac98c4e86377e10c4e533ec8de0360b6d473f77bcafb0bcb5e07183aa0`)
Model: Gemini 4 Neon (`gemini-4-neon`)
Publication-wording verdict: **CLEAN**

## Round-1 item reconciliation
- **Finding 1 (Medium — unanchored “sparse pool” sentence in Quiz limits):** **Resolved.** The revised paragraph gives the reader the replay scope (`750 test arms of 128 draws each`), explains the `31,744` unavailable draws (`30,208` from constructed 1- and 2-card test pools + `1,536` asking for kun readings on `緋`, `翔`, or `翠`, none of which has a quiz-selected kun reading), clarifies that unavailable draws are not counted as passes, and immediately confirms that `ヒ`, `ショウ`, and `スイ` formed questions in `128/128` draws in the larger pools (`119` to `2,139` cards) and had four distinct options in `64/64` draws in both the N1-only and N1-and-easier decks. Every figure matches `04-scope.json` and `05-replay-unavailable.json` (`30,208 + 1,536 = 31,744`; `unavailableFromAnyOtherArm: 0`), and the pacing is readable without feeling overly dense.
- **Finding 2 (Low — ambiguous “not the grades” in Review):** **Resolved.** Reworded to `"The revised cue changed only the prompt shown to the learner, not how answers are graded."`, removing any kanji-grade ambiguity.
- **Optional note (reading for `鳥が飛翔する`):** **Resolved.** Now reads `鳥が飛翔する (とりがひしょうする), “a bird soars”`.

## Check for regressions and new ambiguities
- **Actionable findings:** None.
- The recognition-only revision (`"The other six frozen readings, all kun, are explained on the cards for recognition only; they are not quiz targets."`) is clear and also sets up the `Quiz limits` kun-reading explanation cleanly.
- No new ambiguities, Japanese/reading issues, count mismatches, or overclaiming (whole-project completion or native Android/device acceptance remain clearly disclaimed).

## Optional non-blocking notes
- None.

## Exact read extent and denials
- Folder: `<writer-files>\b227-checkpoint-v2-review-ac603c8ff928\`
  - `inventory.json`: read in full (single `view`).
  - `01-draft.md`: read in full (single `view`).
  - `02-delivery.json`: read in full (single `view`).
  - `03-accounting.json`: read in full (single `view`).
  - `04-scope.json`: read in full across three `view_range` chunks: lines `1–250`, `251–500`, and `501–665` (`[501, -1]`).
  - `05-replay-unavailable.json`: read in full (single `view`).
- Diff: `<writer-files>\b227-checkpoint-v2-draft.diff`: read in full (single `view`).
- Denials: None.