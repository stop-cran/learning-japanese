Snapshot: 2b25bc17b11d565c6683d2bce9ae79d79c09f74b (contentVersion b4e676e19df1aa28; base 409bf86e6db7e641f5fdf9eb4b2676a6e6c57e1b; original blind ff8843d33e3df69a78b28bdb05475bc7ea859cfd)

Scope:
- Confirmation packet read in full: b195-confirm-2b25bc17b11d/overview.txt (1-250, EOF); b195-confirm-2b25bc17b11d/learner.diff (1-260, 261-506/EOF — all 506 diff lines delivered and read); b195-confirm-2b25bc17b11d/reconciliation.md (1-250, EOF); b195-review-runs/comprehensibility-report-1.md (1-250, EOF).
- Fresh final rendered evidence inspected: b195-render-confirmation-final/results.json (all 76 captures across 38 articles parsed; contentVersion b4e676e19df1aa28; zero documentWidth > width overflows) and b195-scroll-confirmation-final/results.json (all 23 kanji tables parsed; contentVersion b4e676e19df1aa28; all 23 reached max scroll with every last-column cell fitting and returnedToStart=true).
- Actual final PNG captures visually inspected (6 of 76): b195-render-confirmation-final/mobile-12.png (kanji/迭.md), mobile-13.png (kanji/逐.md), mobile-20.png (kanji/遵.md), mobile-21.png (kanji/遷.md), desktop-21.png (kanji/遷.md), and desktop-14.png (kanji/逓.md).
- Reviewer model: Gemini 4 Neon (gemini-4-neon).

Verdicts:
- Comprehensibility: CLEAN (all 10 new kanji cards, 14 new word articles, and 14 reused articles).
- Scoped coverage: CLEAN (all 10 new kanji cards, 14 new word articles, and 14 reused articles).

Original finding dispositions:
- F1 (Moderate, comprehensibility — silent 辵→辶 switch on all 10 new kanji cards): RESOLVED. All 10 cards now display `**Key (radical):** 辵 (as 辶, no. 162)` and state `The indexing radical 辵 appears in its wrapping form 辶.` in `## Meaning and origin` (verified in learner.diff and rendered in mobile-12/13/20/21.png, desktop-14/21.png).
- F2 (Minor, comprehensibility — unclear "The source" in 逓.md/遷.md and internal jargon "in the pinned snapshot" in 遷.md): RESOLVED. `kanji/逓.md` now names `KANJIDIC2 and Kanjipedia` for `かわ.る` and `たがいに`; `kanji/遷.md` now reads `KANJIDIC2 lists みやこがえ, moving the capital; Kanjipedia does not. JMdict lists no word with this reading; the usual word is 遷都 (せんと).` (verified in learner.diff and rendered in desktop-14.png, desktop-21.png).

Regression check on learner-facing revisions:
- 逐 ジク / 遵 シュン Notes: both now name only Kanjipedia and explain cleanly why the card practices チク / ジュン (verified in learner.diff and mobile-13.png, mobile-20.png). No regression.
- 逝 / 逝去 / 遍 register qualifications: removing unsupported "literary" labels and noting `亡くなる` as the usual polite everyday choice and `あまねく` as usually written in kana improves beginner clarity. No regression.
- 逓減 ("gradual decrease") & 遭難 ("got into serious trouble", "used mainly for life-threatening situations like these"): natural, clear, and contrasts well with synonyms. No regression.
- Applied optional polish: `ひどい目に遭わせる` English gloss ("put someone through a terrible experience"), `隅 (すみ)` kana, and `遂, accomplish` gloss all improve beginner readability.
- Added meaning-comparison bullets (迭: 番/逓; 逓: 継/番/順/迭; 遭: 被/禍/厄; 遮: 隔/絶/封/覆; 遮断: 防止 ぼうし): concise, clear distinctions with kana where needed. No regression.
- Retained optional items (proportionality assessment): retaining `"as the stroke-order diagram shows"` (target app supplies diagrams; stroke counts remain self-contained in prose), `kanji/待.md` Metadata line formatting (footer attribution only), and narrow-screen scroll-cue renderer behavior (all 23 tables verified scrollable to final column in browser CSS) introduces no blocking learner-comprehensibility defect.

Findings:
- None (0 must-fix defects, 0 regressions).

Optional:
- Nonblocking raw-Markdown whitespace: `kanji/逓.md` Notes (`gradual progress,     [伝]`) and `kanji/逝.md` Notes (`is leaving,     and [滅]`) contain 5 consecutive spaces in raw Markdown; GFM collapses them to a single space in rendered output (confirmed in desktop-14.png), so learner-visible rendering is unaffected.

Limits:
- Bounded confirmation only: did not re-read unchanged shared-sample files outside `learner.diff`, did not consult other reviewers' reports, did not re-review the separate issue #71 repair (`integration.diff`), and did not re-run mechanical quiz/lint/manifest proofs.
- Visually inspected 6 of 76 final PNG captures (and parsed all 76 render + 23 scroll JSON records). Browser captures use GitHub GFM + local responsive CSS in headless Edge, not native Android or a physical phone; horizontal scroll discoverability on touch devices remains unverified.