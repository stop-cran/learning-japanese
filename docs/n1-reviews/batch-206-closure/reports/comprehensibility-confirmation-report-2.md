Completed the bounded follow-up COMPREHENSIBILITY and SCOPED COVERAGE confirmation for N1 batch 206 (`stop-cran/learning-japanese`) and sent the complete report to coordinating writer session `6dd1a118-a06c-4937-9d2f-e1a66c7271cb`.

---

### B206 Bounded Follow-up Confirmation — COMPREHENSIBILITY & SCOPED COVERAGE

**Snapshots:**
- Initial reviewed snapshot: `27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e` (`contentVersion: f908699273b0b8a7`)
- Corrected signed learner snapshot: `b53d172f397de43874395f39146358922d5bb5d0` (`contentVersion: 6a780488f52bc7e8`)
- Docs-only successor (HEAD): `426eef6f49fae0aafc96bca9f917b791cf03119d` (`docs/n1-sources/batch-206-progress.json` only; `manifestSha256: b382db381a6ca4d4f9488244a20e8820fea78c80b8ccdc73dd7a49c57bd51ca2`, byte-identical to `b53d172f397de43874395f39146358922d5bb5d0`; ledger review is outside assigned facet)
- Accepted base: `12d2748770667f2a39a975d090d441b1b11e4733`; selectionBase: `20e595c19eafc868c33585278e17019ec2756234`; unpublished (1055/1228 delivered, 173 absent).

**Reviewer / actual model:** Gemini 4 Neon (`gemini-4-neon`).

**Scope — Fresh vs Carried Evidence:**
- **Freshly inspected text (serial):** `b206-confirm-b53d172f397d/snapshot.txt`, `learner.diff`, `articles-01.txt`, `revision-bindings.json`, `fresh-render-captures.json`, `render-binding.json`, and `b206-ledger-confirm-426eef6f49fa/snapshot.json`.
- **Freshly inspected images (serial, all 6 directly exposed and visually inspected, CV `6a780488f52bc7e8`):**
  - `b206-review-v1-render/desktop-03.png`, `mobile-03.png`, `mobile-03-table-00.png` (`kanji/孟.md`)
  - `b206-review-v1-render/desktop-06.png`, `mobile-06.png`, `mobile-06-table-00.png` (`kanji/春.md`)
- **Carried evidence:** initial blind review of `27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e` preserved unchanged; the other 10 GFM bodies (`kanji/壮.md`, `kanji/奎.md`, `kanji/嬉.md`, `kanji/宏.md`, `kanji/宥.md`, `words/うれしい.md`, `words/奎.md`, `words/孟春.md`, `words/宏壮.md`, `words/宥める.md`) are carried under exact normalized-body equality (`revision-bindings.json`, `render-binding.json`); dictionary/publisher sources from the initial packet remain carried.

**Fresh Visual & Prose Verification:**
- `kanji/孟.md` (`desktop-03.png`, `mobile-03.png`, `mobile-03-table-00.png`): `モウ` row (`L33`) and `Common words` bullet (`L40`) both render `孟春 もうしゅん — beginning of spring (seasonal or historical writing)`. Desktop (`1280px`, table `maxScroll: 0`) displays the row on a single line; mobile (`390px`) wraps the `Common words` bullet cleanly on two lines without overflow, and the right-scrolled table crop (`width: 358, scrollWidth: 609, maxScroll: 251`) exposes the complete `Typical words` cell aligned with the `モウ` row and all four rows intact.
- `kanji/春.md` (`desktop-06.png`, `mobile-06.png`, `mobile-06-table-00.png`): `シュン` row (`L28`) renders `青春 せいしゅん (youth), 春分 しゅんぶん (spring equinox); 孟春 もうしゅん (beginning of spring; seasonal or historical writing)`, and `Common words` (`L37`) renders `孟春 もうしゅん — beginning of spring (seasonal or historical writing)`. Both desktop (`1280px`, `maxScroll: 0`) and mobile (`390px` + `maxScroll: 251` right crop) display the full qualifier clearly paired with `孟春 もうしゅん` and visually distinct from the everyday words above it.
- None of the four cues introduces an obsolete-month claim or asserts exclusive usage; readings, links, identities, and levels are unchanged.
- `words/宏壮.md`: diff is front-matter-only (`quiz_exclusions` adds `莫大`); body is byte-equivalent (`normalizedBodyEqual: true`), with no comprehensibility or scoped-coverage change.

**Per-Changed-Article Verdicts (Comprehensibility | Scoped coverage; Correctness & Consistency unassigned):**
- `kanji/孟.md`: CLEAN | CLEAN
- `kanji/春.md` (retained delta): CLEAN | CLEAN
- `words/宏壮.md` (front-matter-only delta; body carried unchanged): CLEAN | CLEAN
- `words/孟春.md` (unchanged reference; carried): CLEAN | CLEAN

**Dispositions:**
- Finding 1 (Minor | Comprehensibility | `kanji/春.md:28,37` — unqualified `孟春` on retained N4 card): **resolved**.
- Finding 2 (Minor | Comprehensibility | `kanji/孟.md:33,40` — unqualified `孟春` on `孟` card): **resolved**.
- Optional (`words/孟春.md:32` — `[January](一月.md) (いちがつ)` link-label polish): **optional** (unapplied; remains non-blocking).

**Regressions:** None observed in the changed passages or fresh captures.

**Limits:**
- Correctness, Consistency/Quiz Safety (including `words/宏壮.md`'s added `莫大` exclusion), and ledger/selector checks are outside this assigned facet and remain unreviewed here.
- Retained articles (`kanji/春.md`, `kanji/壮.md`, `words/うれしい.md`) remain delta-only review, not wholesale re-certification.
- Ten unchanged article bodies and their initial visual reviews are carried rather than re-rendered; the initial review's later rolling-history evictions of `article-00.png`–`article-04.png` remain a separate initial-review limit.
- Fresh visual evidence establishes only static Playwright headless Edge captures under GitHub Markdown API + local responsive CSS (`1280px` desktop, `390px` mobile, and right-scrolled table crops) plus recorded scroll measurements; it does not verify live interactive scrolling, native Android rendering, physical phone behavior, system fonts, or accessibility.