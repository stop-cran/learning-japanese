Snapshot: 8097368be793bcc5cae0c26b7385e04311cdb265 (local signed unpublished; contentVersion 53b2f55f4b9cc825; initial 39c357fdff8467546d66eb18c2460b8c25e2408a; accepted base 20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3; no uncommitted changes)

Scope:
- Bounded same-reviewer confirmation for assigned facets: comprehensibility (for an English-speaking learner) and scoped coverage (assessed separately). Correctness and consistency/quiz safety remain unassigned and unreviewed.
- Reviewer model (runtime-exposed): Gemini 4 Neon (`gemini-4-neon`).
- Revised files read in full (8 changed articles: 5 revised kanji bodies + 3 header-only word articles): `kanji/騰.md`, `kanji/髄.md`, `kanji/魂.md`, `kanji/麗.md`, `kanji/麻.md`, `words/沸騰.md`, `words/霊魂.md`, `words/魂.md` (the other 15 articles in the B201 set are unchanged and retain their initial CLEAN verdicts).
- Text sources actually inspected: `b201-confirm-8097368be793\overview.txt`, `inventory.json`, `original-comprehensibility.txt`, `learner.diff`, `articles-01.txt`, `articles-02.txt`, `render-binding-01.txt`, `render-binding-02.txt`; `b201-render-dossier-review-final\inventory.json`.
- Fresh images actually inspected (7 total, all unscaled captures in `b201-render-dossier-review-final`, contentVersion `53b2f55f4b9cc825`): `article-00.png` (`kanji/騰.md`), `article-01.png` (`kanji/髄.md`), `article-02.png` (`kanji/魂.md`), `article-03.png` (`kanji/麗.md`), `article-04.png` (`kanji/麻.md`), plus `table-edges-01.png` (`mobile-00-right.png`..`mobile-03-right.png`) and `table-edges-02.png` (`mobile-04-right.png`). All 5 desktop/mobile pairs and all 5 mobile table right edges rendered cleanly with legible Japanese readings/labels/glosses, no glyph tofu, and full rightmost columns reachable.

Verdicts (correctness: UNREVIEWED; consistency/quiz safety: UNREVIEWED):
- `kanji/騰.md` — scoped coverage: CLEAN; comprehensibility: CLEAN
- `kanji/髄.md` — scoped coverage: CLEAN; comprehensibility: CLEAN
- `kanji/魂.md` — scoped coverage: CLEAN; comprehensibility: CLEAN
- `kanji/麗.md` — scoped coverage: CLEAN; comprehensibility: CLEAN
- `kanji/麻.md` — scoped coverage: CLEAN; comprehensibility: CLEAN
- Header-only changed word articles (`words/沸騰.md`, `words/霊魂.md`, `words/魂.md`) — scoped coverage: CLEAN; comprehensibility: CLEAN (bodies unchanged)
- Remaining 15 unchanged B201 articles — retain initial scoped coverage: CLEAN; comprehensibility: CLEAN

Original finding dispositions:
1. `kanji/麗.md:37-38, 48-49` (moderate, comprehensibility — pipeline/priority-tag jargon): **resolved**. Readings and Notes now state cleanly that `麗しい` and `麗らか` are recognition words not quizzed on this card and that omission from quiz practice does not imply rarity. Added `[佳](佳.md)` comparison fits naturally with no regression.
2. `kanji/麻.md:36, 48` (moderate, comprehensibility — `spec2 tag`/`this batch`/`frozen metadata` jargon): **resolved**. `マア` row now explains the long sound and dictionary spelling in plain English ("The source dictionary writes that long sound as マア"), and Notes drop `frozen metadata` while adding the gloss `しびれる ('become numb')`. No regression.
3. `kanji/騰.md:49-50` (minor, comprehensibility — `metadata dot` and `search-only form` jargon): **resolved**. Both jargon phrases are removed; `騰げる` is clearly explained as kept "for dictionary searches only." The revised Readings and Notes clearly distinguish `騰がる` (`騰` writes `あ`, `がる` in kana) from occasional financial `騰る` (`騰` writes `あが`, `る` in kana) and note the `騰る` (`のぼる`) cross-reading; my initial overbroad suggestion to ban `騰る` for `あがる` is withdrawn. Removing rare `騰がる` from Common words is also cleaner for learners. No regression.
4. `kanji/髄.md:45` (minor, comprehensibility — `frozen reading list` jargon and unglossed archaic `なずき`): **resolved**. Rewritten in plain learner-facing prose ("This card practices ズイ") with a clear gloss for archaic `なずき` ("brain, skull or head"). No regression.

Changed-passage regression check:
- `kanji/魂.md`: New Notes bullets contrasting `[醜](醜.md)` and `[雲](雲.md)` by shape and noting semantic overlap with `鬼` (dead person's soul) and `魅` (supernatural spirit) are clear, concise, and free of regressions.
- `words/沸騰.md`, `words/霊魂.md`, `words/魂.md`: Front-matter `quiz_exclusions` changes only; rendered bodies unchanged.

Findings: none.

Optional (nonblocking):
- Prior optional suggestions not taken (`kanji/騰.md:25` "shows the sound element as images", inherited `kanji/沸.md:29` unlinked `沸騰`, inherited `kanji/酔.md` entry IDs, optional second examples in `words/沸騰.md` and `words/骨髄.md`) remain nonblocking.

Limits:
- Unassigned facets (linguistic/dictionary correctness and cross-file consistency/quiz safety) remain unreviewed; dictionary families, counterpart articles, source records, and mechanical/quiz proofs were not audited here.
- Visual confirmation is based on Playwright headless Microsoft Edge captures of GitHub Markdown API HTML with local responsive CSS (1280px desktop / 390px mobile), not native Android rendering, physical handset fonts, touch-gesture discovery, or accessibility testing. Original single captures in `b201-render-review-final` and `b201-scroll-review-final` were not opened separately because all 7 unscaled dossier sheets were fully legible.