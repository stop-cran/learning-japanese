# B226 Issue #60 Checkpoint Draft — Comprehensibility & Wording Review

- **Receipt:** `0b76449a8dfd9ad80734e374b85cefd512e53c5f` (content commit `db00fae7d7107a94eb4b97724b335101daec6ff9`)
- **Verdict:** **NEEDS FIX** (two small, surgical wording fixes before posting; accounting, delivery links, review summary, status, and evidence limits are otherwise clear and accurate)
- **Model:** Gemini 4 Neon (`gemini-4-neon`)

---

## Actionable Findings

### 1. Surface contradiction on `リン` between paragraph 2 and paragraph 6 (`01-draft.md`, line 13)
- **Severity:** Low (clarity / internal consistency)
- **Location:** `01-draft.md`, line 13 (`**Checks and limits:** ... Neither new card supplies リン, and the same eight two-card donor combinations showed the collision on both versions.`), interacting with line 5 (`綾 has リン in the fabric name 綾子 (りんず). Neither of those readings is quizzed.`).
- **Issue:** Stating `"Neither new card supplies リン"` reads as a direct contradiction of line 5 (`綾 has リン`), since `綾` *does* carry `リン` in its metadata and recognition table (`onyomi: [リン]`), and only excludes it from quiz selection (`quizOnyomi: []`).
- **Remedy:** Align with `04-scope.json` limit 9 by qualifying the quiz role: e.g., `"Neither new card supplies a リン quiz donor"` (or `"Neither new card supplies リン to the quiz"`).
- **Evidence:** `01-draft.md` lines 5 and 13; `04-scope.json` `readingDispositions` (`綾` `リン`, `selected: false`, `sourceOnly: true`) and `limits[8]` (`"Neither 綺 nor 綾 supplies a new リン donor."`).

### 2. Asymmetric spelling-grade reporting on `綾織` and `あや織り` (`01-draft.md`, line 7)
- **Severity:** Low (spelling-grade completeness)
- **Location:** `01-draft.md`, line 7 (`**Spelling practice:** ... 綾織り earns Exact, あやおり is recognized as the primary kana reading (KanaOnly), and the dictionary spellings 綾織 and あや織り are not accepted as that requested form.`).
- **Issue:** The paragraph names the exact grader tokens `Wrong` (for `綺麗`/`奇麗`), `Exact` (for `綾織り`), and `KanaOnly` (for `あやおり`), but omits `Wrong` for `綾織` and `あや織り`, leaving a reader unsure whether alternate kanji spellings receive `Wrong` or a separate grade.
- **Remedy:** State the grade explicitly, matching `04-scope.json` limit 4: e.g., `"and the dictionary spellings 綾織 and あや織り are marked Wrong rather than accepted as that requested form."`
- **Evidence:** `01-draft.md` line 7; `04-scope.json` `limits[3]` (`"綾織り is Exact, あやおり is KanaOnly, and 綾織 and あや織り are Wrong in that exercise."`).

---

## Optional Wording Suggestions (Non-Blocking)

1. **Line 5 (`All four mapped kanji–word pairs link both ways`):** Only two pairs (`綺`–`きれい`, `綾`–`綾織り`) are named in that paragraph; optionally add `"(including the retained 麗 and 織 links)"` so `"four"` is immediately self-explanatory.
2. **Line 13 (`竜` collision & single-card deck sentence):**
   - Optionally clarify that `リン` is a valid reading of `竜` (so readers unfamiliar with `竜` immediately see why `リン` against `りゅう` is a collision).
   - `"A single-card deck that cannot generate a question is not a successful answer"` could read more smoothly as `"Sparse decks that cannot generate a question are not counted as passes."`
3. **Line 15 (`Browser previews and JVM trials...`):** Optionally mention that the Type check verifies the parsed `typing_hint` and grader verdict rather than native Android UI rendering (per `04-scope.json` limits 3 and 8).

---

## Checks Passed (No Issues Found)

- **Accounting (line 3):** `1,146 / 1,228`, `82` remaining name-use kanji, `1,140` N1 + `6` retained N2, and `4` pre-existing source members + `妖` exception counted separately all match `03-accounting.json` exactly and are easy to follow.
- **Delivery (line 9):** All four GitHub commit/CI URLs, `stop-cran` signature verification, `11,580` runtime hashes at `16dc537d98cf7060`, and unauthenticated index + 4-package verification match `02-delivery.json`.
- **Review summary (line 11):** Accurately states the 3-new-full / 3-retained-scoped split, both R1 findings, the R2 fixes (`without changing the grades`), and clean R2 recheck.
- **Status & limits (lines 13–15):** Clearly reports the inherited `竜` collision counts, bounded-observation disclaimer, current validator (`0` errors, `528` tests), older linter (`4` errors, `2` warnings), older quiz-safety check (`0` errors, `18` warnings), local/JVM vs Android limits, and that the N1 project remains open.

---

## Exact Coverage & Limitations

- **Directly inspected in full (serial direct `view`, one tool per response):**
  - `b226-checkpoint-review-0b76449a8dfd/01-draft.md` (15 lines)
  - `b226-checkpoint-review-0b76449a8dfd/02-delivery.json` (42 lines)
  - `b226-checkpoint-review-0b76449a8dfd/03-accounting.json` (11 lines)
  - `b226-checkpoint-review-0b76449a8dfd/04-scope.json` (449 lines)
- **Limitations:** Wording and comprehensibility review of the checkpoint draft against the four provided packet files only; no live GitHub/CI URL fetches, no Git/primary checkout access, no edits or posting, and no inspection of other reviewers' reports.