Completed the blind initial COMPREHENSIBILITY and SCOPED COVERAGE review for N1 batch 206 (`stop-cran/learning-japanese`) and sent the complete report to coordinating writer session `6dd1a118-a06c-4937-9d2f-e1a66c7271cb`.

---

**Snapshot:** `27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e` (local unpublished signed candidate; accepted base `12d2748770667f2a39a975d090d441b1b11e4733`; selectionBase `20e595c19eafc868c33585278e17019ec2756234`; contentVersion `f908699273b0b8a7`).

**Scope:**
- **Assigned facets:** blind initial COMPREHENSIBILITY and separate SCOPED COVERAGE (`kanji-comprehension-reviewer` remit). Correctness and Consistency/Quiz Safety are unassigned (not implicitly CLEAN).
- **Reviewer / actual model:** single active reviewer, Gemini 4 Neon (`gemini-4-neon`).
- **Complete text reads (serial):** `snapshot.txt`, `review-contract-01.txt`, `rubric-01.txt`, `format-01.txt`, `common-01.txt`, `common-02.txt`, `reused-01.txt`, `changed-01.txt`, `kanji-孟.md`, `scope-readingDispositions-01.txt`, `primary-01.txt`, `source-characterEntries-01.txt`, `source-publisherObservations-01.txt`, `dictionary-index-01.txt`, and `b206-mechanical-27f0c05ca057/render-captures-01.txt`.
- **Unread packet files:** the 84 non-primary dictionary families (`families-01..04.txt`), the 121 comparison articles (`comparison-01..21.txt`), projected catalogs (`catalog-kanji-*`, `catalog-words-*`), and mechanical proof artifacts outside `render-captures-01.txt`.
- **Visual inspection (serial, one plate per call):** all 12 plates `article-00.png` through `article-11.png` were directly exposed and visually inspected at the time of each call (the runtime evicted `article-00.png`–`article-04.png` from later-turn context after hitting its rolling image limit, after pixel inspection was completed). Combined with `render-captures-01.txt`:
  - All 12 articles render cleanly at 1280px desktop (`documentWidth: 1280`, all tables `maxScroll: 0`) and 390px mobile (`documentWidth: 390`, prose wraps without horizontal overflow, blue links and headings match Markdown).
  - All 7 kanji `Readings` tables (`article-00.png`–`article-06.png`) measure `width: 358, scrollWidth: 609, maxScroll: 251` on 390px mobile, clipping the right side of `Typical words` at initial scroll 0; each plate's `same mobile table: fully right` crop (`mobile-00..06-table-00.png`) exposes the complete `Typical words` column with matching row/label/gloss correspondence.
  - All 5 word articles (`article-07.png`–`article-11.png`) have no tables and fit cleanly in both desktop and mobile viewports.
  - In `article-04.png` (`kanji/宏.md`), `厷` (U+53B7) renders as a visible glyph (not tofu) in the Edge capture.
- **Source basis:** carried packet evidence (`primary-01.txt`, `source-characterEntries-01.txt`, `source-publisherObservations-01.txt`, capture date 2026-12-06); no fresh external retrieval was performed.

**Verdicts (Comprehensibility | Scoped coverage; Correctness & Consistency unassigned):**
- `kanji/奎.md` (new): CLEAN | CLEAN
- `kanji/嬉.md` (new): CLEAN | CLEAN
- `kanji/孟.md` (new): NEEDS FIX | CLEAN
- `kanji/宏.md` (new): CLEAN | CLEAN
- `kanji/宥.md` (new): CLEAN | CLEAN
- `words/奎.md` (new): CLEAN | CLEAN
- `words/孟春.md` (new): CLEAN | CLEAN
- `words/宏壮.md` (new): CLEAN | CLEAN
- `words/宥める.md` (new): CLEAN | CLEAN
- `kanji/壮.md` (retained delta): CLEAN | CLEAN
- `kanji/春.md` (retained delta): NEEDS FIX | CLEAN
- `words/うれしい.md` (retained delta): CLEAN | CLEAN

**Findings:**
1. **Minor | Comprehensibility | `kanji/春.md:28,37`**
   - **Claim and learning impact:** The retained delta adds `[孟春](../words/孟春.md) もうしゅん` to `## Readings` (`シュン` row, line 28) and `## Common words` (line 37) of an **N4** (`grade-2`) card with no register or recognition-only qualification, alongside everyday words (`春`, `春休み`, `青春`, `春分`). `words/孟春.md` explicitly tells learners to *"recognize it in seasonal or historical writing... rather than recommending it for casual conversation"*, and JMdict 1912300 carries no priority tag. Without a brief cue on `kanji/春.md`, an N4 learner can mistake `孟春` for ordinary everyday vocabulary. Compare `kanji/壮.md` (same batch), which explicitly qualifies `宏壮` as `(formal or literary)` in both sections.
   - **Remedy:** Add a concise parenthetical qualifier in `kanji/春.md:28` and `kanji/春.md:37`, e.g., `(beginning of spring; seasonal or historical writing)` / `— beginning of spring (seasonal or historical writing)`.
   - **Evidence:** `changed-01.txt` (`kanji/春.md` lines 28, 37 vs `kanji/壮.md` lines 31, 37); `common-02.txt` (`words/孟春.md:15`); `primary-01.txt` (JMdict 1912300); `article-06.png`.
   - **Confidence:** High.

2. **Minor | Comprehensibility | `kanji/孟.md:33,40`**
   - **Claim and learning impact:** `kanji/孟.md` lists `[孟春](../words/孟春.md) もうしゅん — beginning of spring` in `## Readings` (line 33) and `## Common words` (line 40) without any register or usefulness qualification. Every other new N1 kanji card in this batch qualifies its linked word in `## Common words` (`kanji/奎.md`: `specialist recognition vocabulary`; `kanji/宏.md`: `formal or literary`; `kanji/宥.md`: `usually written in kana`). A learner reviewing `kanji/孟.md` as a standalone card gets no signal that `孟春` is seasonal/historical recognition vocabulary rather than casual speech.
   - **Remedy:** Add a concise qualifier on `kanji/孟.md:40` (and optionally line 33), e.g., `- [孟春](../words/孟春.md) もうしゅん — beginning of spring; seasonal or historical writing`.
   - **Evidence:** `common-01.txt` (`kanji/孟.md` vs `kanji/奎.md`, `kanji/宏.md`, `kanji/宥.md`); `kanji-孟.md:33,40`; `common-02.txt` (`words/孟春.md:15`); `article-03.png`.
   - **Confidence:** High.

**Optional:**
- `words/孟春.md:32`: `modern Gregorian [January](一月.md) (いちがつ)` places a Japanese reading immediately after an English link label without showing `一月`. Writing `modern Gregorian January ([一月](一月.md), いちがつ)` makes the kanji-to-kana pairing explicit and matches the rest of the batch's link style.

**Limits:**
- Correctness and Consistency/Quiz Safety facets were unassigned and remain unreviewed.
- Retained articles (`kanji/壮.md`, `kanji/春.md`, `words/うれしい.md`) were reviewed only for their changed passages (`changed-01.txt`) and interaction with batch 206 cards, not wholesale re-certification of unchanged prose.
- Dictionary and publisher sources (`primary-01.txt`, `source-characterEntries-01.txt`, `source-publisherObservations-01.txt`) are carried packet evidence; no fresh external dictionary retrieval was performed, and the remaining 84 non-primary families and 121 comparison articles were not read.
- Visual review establishes only what the static Playwright headless Edge captures (`article-00.png`–`article-11.png`) and recorded scroll measurements (`render-captures-01.txt`) show under the GitHub Markdown API + local responsive CSS; it does not verify live interactive scrolling, native Android rendering, physical phone behavior, accessibility, or Android system font support for rare components such as `厷` (U+53B7) in `kanji/宏.md`.