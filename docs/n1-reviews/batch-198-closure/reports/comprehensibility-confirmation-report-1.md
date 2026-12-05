B198 Original-Reviewer Confirmation Report — Comprehensibility & Scoped Coverage

Snapshot:
- Corrected: 1130763336f5cbbfbf25dd0e549e160672cb5e23 (signed local UNPUBLISHED), contentVersion 3bcb3157f425efb6
- Initial: 181eda62b441b4be3b8df5c191a7a81acfed2cc5 (contentVersion 73bb8acb2faaeaa9)
- Base: 3011533ca283f8ee0205272ed98da8b37610b61b

Scope:
- Review type: Original-reviewer confirmation (read-only), assigned strictly to Comprehensibility (for an English-speaking learner) and Scoped coverage separately. Linguistic/dictionary correctness, quiz safety, and consistency/manifest integration were NOT reviewed or certified.
- Text extents read completely (9 files, serially one tool call per turn, from b198-confirm-1130763336f5\):
  - overview.txt (10 lines)
  - inventory.json (272 lines)
  - original-comprehensibility.txt (79 lines)
  - learner.diff (108 lines)
  - articles-01.txt (230 lines — all 5 changed articles: kanji/鍛.md, kanji/鎌.md, kanji/鎮.md, words/閲覧.md, words/闘争.md)
  - selector-binding.json (136 lines)
  - evidence-summary.txt (9 lines)
  - correction-hypotheses.txt (6 lines)
  - render-binding.json (75 lines)
  - Other reviewers' reports and the author's scorecard were NOT read.
- Rendered images inspected individually at full resolution (9 PNGs, serially one tool call per turn, all listed in render-binding.json):
  - b198-render-review-fixes\desktop-00.png, mobile-00.png (kanji/鍛.md)
  - b198-render-review-fixes\desktop-01.png, mobile-01.png (kanji/鎌.md)
  - b198-render-review-fixes\desktop-02.png, mobile-02.png (kanji/鎮.md)
  - b198-scroll-review-fixes\mobile-10-right.png (kanji/鍛.md reading table right edge)
  - b198-scroll-review-fixes\mobile-11-right.png (kanji/鎌.md reading table right edge)
  - b198-scroll-review-fixes\mobile-12-right.png (kanji/鎮.md reading table right edge)
  - Unchanged word bodies: words/閲覧.md and words/闘争.md had header-only quiz_exclusions edits; render-binding.json preserves their unchanged body SHA-256 hashes from Round 1 (where both were visually verified at desktop and mobile widths).
- Reviewer / model actually observable: Original third reviewer; runtime self-identification in prompt metadata is Gemini 4 Neon (model ID: gemini-4-neon). Authoritative response-model and tool-seriality verification rests with the coordinating writer's audit.

Verdicts (separate):
- Comprehensibility: CLEAN (bounded to inspected B198 confirmation scope + Round 1 unchanged articles; both original minor defects resolved, no regressions introduced)
- Scoped coverage: CLEAN (bounded; no regressions in changed passages)
- Per-changed-article verdicts (Comprehensibility | Scoped coverage):
  - kanji/鍛.md: CLEAN | CLEAN
  - kanji/鎌.md: CLEAN | CLEAN
  - kanji/鎮.md: CLEAN | CLEAN
  - words/閲覧.md (header-only edit, unchanged body): CLEAN | CLEAN
  - words/闘争.md (header-only edit, unchanged body): CLEAN | CLEAN
(CLEAN means no actionable defect established within the inspected bounded scope, not exhaustive correctness, and does not certify any unassigned facet.)

Reconciliation of Original Findings:
1. Original Finding 1 — kanji/鍛.md:28 (Minor, Comprehensibility): RESOLVED
   - Change: Replaced "Picture metal beside 金 being worked again and again..." with "Picture the metal radical 金 beside 段. Imagine the metal being worked again and again, like an ability improved through repeated practice."
   - Verification: Eliminates the self-contradiction ("metal beside 金"), accurately identifies left-hand 金 and right-hand 段 matching line 26, and stands alone clearly. Visually verified in desktop-00.png, mobile-00.png, and mobile-10-right.png (contentVersion 3bcb3157f425efb6).

2. Original Finding 2 — kanji/鎌.md:24 (Minor, Comprehensibility): RESOLVED
   - Change: Added concise inline English gloss to the idiom mention: `Learn its idiomatic use in かまをかける ("ask a leading question") separately from the farming tool.` (Metadata line 50 also adds JMdict entry 1852260.)
   - Verification: kanji/鎌.md now stands alone for an English-speaking learner without requiring navigation to words/鎌.md to understand かまをかける. Visually verified in desktop-01.png, mobile-01.png, and mobile-11-right.png.

Regression Check on Other Changed Passages:
- kanji/鎮.md:48 (Notes bullet 1): Changed from comparing 詰/決/縮 alone to `The right side resembles [真](真.md). [銅](銅.md) shares 金 on the left but means copper. Also compare the compact right-hand shapes in [詰](詰.md), [決](決.md) and [縮](縮.md); their left sides differ.` Stands alone clearly, accurately distinguishes shared left radical 金 (銅, copper) from differing left sides (詰/決/縮), and introduces no comprehensibility or scoped-coverage regression. Visually verified in desktop-02.png, mobile-02.png, and mobile-12-right.png. (The frontmatter distractors/quiz_exclusions changes are outside this facet.)
- words/閲覧.md and words/闘争.md: Confirmed via learner.diff, articles-01.txt, selector-binding.json, and render-binding.json that edits are strictly frontmatter quiz_exclusions additions (視聴 and 紛糾 respectively) with byte-unchanged learner-facing bodies. No comprehensibility or scoped-coverage regression. (Quiz-safety/correctness validity of these guards is outside this facet.)

Remaining Actionable Findings:
- None within the inspected Comprehensibility and Scoped coverage scope.

Optional (unchanged from Round 1, remain nonblocking):
- Reused word alternate-spelling links in words/戦い.md:25, words/戦う.md:24, and words/静まる.md:28 wrap the full word while pointing to single-kanji cards.
- Pre-existing hard line breaks inside paragraphs in words/静まる.md.
- Missing trailing period in Typical words cells for しず.まる (kanji/鎮.md, still visible in desktop-02.png / mobile-12-right.png) and たたか.う (kanji/闘.md).

Limits:
- Unassigned facets (linguistic/dictionary correctness, etymology accuracy, quiz safety/distractors/exclusions, and repository consistency/manifest integration) were NOT reviewed and are NOT certified. A clean confirmation on Comprehensibility and Scoped coverage does not close or certify any other facet.
- Raw legacy lint remains red (42 errors / 40 warnings) and is not relabeled as passing.
- Rendered captures are supplied GitHub Markdown API (mode=gfm) + local responsive CSS renders in Playwright headless Microsoft Edge (1280x900 desktop, 390x844 mobile); they demonstrate visual readability and horizontal table reachability in the local browser preview only, NOT native Android app rendering, physical phone layout, native fonts, or touch discoverability.
- All packet evidence was supplied rather than independently retrieved from external sources.