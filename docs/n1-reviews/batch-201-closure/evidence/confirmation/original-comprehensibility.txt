Snapshot: 39c357fdff8467546d66eb18c2460b8c25e2408a (local unpublished; base 20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3; contentVersion 41929426ecf19223)

Scope:
- Assigned facets: comprehensibility (for an English-speaking learner) and scoped coverage (assessed separately). Correctness and consistency/quiz safety are unassigned and unreviewed.
- Articles reviewed in full (23 total):
  - 5 new kanji cards: `kanji/騰.md`, `kanji/髄.md`, `kanji/魂.md`, `kanji/麗.md`, `kanji/麻.md`
  - 8 new word articles: `words/沸騰.md`, `words/真髄.md`, `words/霊魂.md`, `words/骨髄.md`, `words/高騰.md`, `words/魂.md`, `words/麻.md`, `words/麻酔.md`
  - 10 retained learner articles (changed scope vs inherited kept separate): `kanji/上.md`, `kanji/沸.md`, `kanji/真.md`, `kanji/酔.md`, `kanji/霊.md`, `kanji/骨.md`, `kanji/高.md`, `words/きれい.md`, `words/上がる.md`, `words/御霊.md`
- Reviewer model (runtime-exposed): Gemini 4 Neon (`gemini-4-neon`).
- Text sources actually inspected: `b201-packet-39c357fdff84\snapshot.txt`, `rubric-01.txt`, `format-01.txt`, `common-01.txt`, `common-02.txt`, `reused-01.txt`, `reused-02.txt`, `changed-01.txt`, `kanji-麗.md`, `kanji-騰.md`, `kanji-髄.md`, `kanji-麻.md`; `b201-mechanical-39c357fdff84\render-evidence-01.txt`; `b201-render-dossier-labels\inventory.json`.
- Images actually inspected (26 total, all unscaled paired captures in `b201-render-dossier-labels`): `article-00.png` through `article-22.png` (all 23 desktop 1280px + mobile 390px full-depth pairs) and `table-edges-01.png` through `table-edges-03.png` (all 12 kanji mobile right-edge captures `mobile-00-right.png`..`mobile-11-right.png`). All 23 pairs and all 12 mobile table right edges rendered cleanly with legible Japanese readings/labels/glosses, no glyph tofu (including `遀`, `髓`, `丽`, `痲酔`, `麻睡`), and full rightmost columns reachable.

Verdicts (correctness: UNREVIEWED; consistency/quiz safety: UNREVIEWED):
- `kanji/麗.md` — scoped coverage: CLEAN; comprehensibility: NEEDS FIX
- `kanji/麻.md` — scoped coverage: CLEAN; comprehensibility: NEEDS FIX
- `kanji/騰.md` — scoped coverage: CLEAN; comprehensibility: NEEDS FIX
- `kanji/髄.md` — scoped coverage: CLEAN; comprehensibility: NEEDS FIX
- `kanji/魂.md` — scoped coverage: CLEAN; comprehensibility: CLEAN
- All 8 new word articles (`words/沸騰.md`, `words/真髄.md`, `words/霊魂.md`, `words/骨髄.md`, `words/高騰.md`, `words/魂.md`, `words/麻.md`, `words/麻酔.md`) — scoped coverage: CLEAN; comprehensibility: CLEAN
- All 10 retained articles, changed scope (`kanji/上.md`, `kanji/沸.md`, `kanji/真.md`, `kanji/酔.md`, `kanji/霊.md`, `kanji/骨.md`, `kanji/高.md`, `words/きれい.md`, `words/上がる.md`, `words/御霊.md`) — scoped coverage: CLEAN; comprehensibility: CLEAN

Findings:
1. Severity: moderate | Facet: comprehensibility | Location: `kanji/麗.md:37-38, 48-49`
   - Claim & impact: Learner-facing Readings rows and Notes expose internal curation/pipeline jargon ("A verified unflagged word, but without a qualifying spelling-priority tag in this snapshot", "This spelling has no qualifying priority tag in the snapshot", "No qualifying priority tag was found for these spellings in the pinned dictionary", "The frozen metadata and selected practice here"). An English-speaking learner cannot interpret "unflagged word", "qualifying spelling-priority tag", "this snapshot", or "pinned dictionary", obscuring the simple practical point (that `麗しい` and `麗らか` are real recognition words not quizzed here, and not necessarily rare).
   - Remedy: Rewrite lines 37–38 and 48–49 in plain learner-facing terms: state that `麗しい` (うるわしい) and `麗らか` (うららか, usually written in kana) are real words included for recognition rather than quiz practice on this card, and that leaving them out of quiz practice does not mean they are rare; replace "The frozen metadata" in line 49 with "The readings listed on this card".
   - Evidence: `kanji/麗.md` text in `common-01.txt` / `kanji-麗.md`; visually verified in `article-10.png` and `table-edges-03.png` (`mobile-10-right.png`).
   - Confidence: high

2. Severity: moderate | Facet: comprehensibility | Location: `kanji/麻.md:36, 48`
   - Claim & impact: The `マア` Readings row and Notes expose raw JMdict/batch authoring jargon: "The frozen source writes マア. 麻婆 has a qualifying spec2 tag, but this batch keeps the borrowing-related reading for recognition rather than adding that word as a practice article" (line 36) and "do not replace the frozen metadata" (line 48). Learners have no context for `spec2 tag`, `this batch`, `frozen source`, or `frozen metadata`.
   - Remedy: Replace with plain learner-facing prose: e.g., in line 36, "Recognize the long マー in 麻雀 (マージャン), mahjong, and 麻婆 (マーボー), mapo-style food. Reference lists write this reading as マア; this card includes it for recognition rather than quiz practice." In line 48, replace "replace the frozen metadata" with "change the standard readings listed on this card".
   - Evidence: `kanji/麻.md` text in `common-01.txt` / `kanji-麻.md`; visually verified in `article-11.png` and `table-edges-03.png` (`mobile-11-right.png`).
   - Confidence: high

3. Severity: minor | Facet: comprehensibility | Location: `kanji/騰.md:49-50`
   - Claim & impact: Notes use unexplained pipeline/dictionary jargon: "removing the metadata dot" (line 49) and "a search-only form" (line 50). A learner may not know what "metadata" refers to (as opposed to the dot visible in `あが.る` in the Readings table) or what "search-only form" means (contrast `words/麻酔.md:27`, which clearly explains `麻睡` as kept "only for dictionary searches").
   - Remedy: In line 49, refer to the dot in `あが.る` in the Readings table and show the contrast directly (write `騰がる`, not `騰る`, for `あがる`). In line 50, explain `騰げる` in plain English as a non-standard spelling kept in dictionaries only for lookups.
   - Evidence: `kanji/騰.md` text in `common-01.txt` / `kanji-騰.md`; visually verified in `article-05.png`.
   - Confidence: high

4. Severity: minor | Facet: comprehensibility | Location: `kanji/髄.md:45`
   - Claim & impact: Notes use pipeline jargon ("The frozen reading list has ズイ only") and mention "The archaic なずき entry" without an English gloss, leaving learners unable to tell what `なずき` means beyond not being `のう`.
   - Remedy: Replace "The frozen reading list has ズイ only" with plain phrasing (e.g. "This card covers the standard reading ズイ only") and add a short English gloss for archaic `なずき` (or drop the mention if unnecessary).
   - Evidence: `kanji/髄.md` text in `common-01.txt` / `kanji-髄.md`; visually verified in `article-07.png`.
   - Confidence: high

Optional (nonblocking):
- `kanji/騰.md:25`: "That source shows the sound element as images" is slightly source-meta; consider "represents the historical sound element graphically rather than as modern 月".
- `kanji/麻.md:48`: If keeping the mention of `バ`, `しび.れる`, `お`, and `そ`, brief glosses/examples would help learners connect `しび.れる` to the numbness sense.
- `kanji/沸.md:29` (inherited): The `フツ` Readings row still leaves `沸騰 ふっとう - boiling; seething` unlinked while Common words was updated to `[沸騰](../words/沸騰.md) ふっとう — boiling; heated excitement`.
- `kanji/酔.md` (inherited): Inherited Readings/Notes contain raw JMdict entry IDs and quiz-selection commentary; kept separate as unchanged inherited text.
- `words/沸騰.md` and `words/骨髄.md`: Optional second example sentences illustrating the excitement/debate sense (`沸騰`) or figurative sense (`骨髄`).

Limits:
- Unassigned facets (linguistic/dictionary correctness and cross-file consistency/quiz safety) were not reviewed; `families-*.txt`, `comparison-*.txt`, `source-record-*.txt`, `external-*.txt`, `quiz-*.txt`, and mechanical gate outputs were not read because they fall outside the comprehensibility/scoped-coverage check of the 23 articles.
- Visual review is based on headless Microsoft Edge captures of GitHub Markdown API HTML with local responsive CSS (1280px desktop / 390px mobile), not native Android rendering, physical handset fonts, touch scrolling, or accessibility testing. Original individual files in `b201-render-labels` and `b201-scroll-labels` were not opened separately because the unscaled paired sheets in `b201-render-dossier-labels` were fully legible.