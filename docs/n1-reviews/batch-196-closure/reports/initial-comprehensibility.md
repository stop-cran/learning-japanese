Snapshot: e153f59b6357bb07226ff50cff7ff4c9e723d236 (base d63eadfadc0f2615c8266870c5c8a3d61ddf273f; contentVersion 42a50346b8cac72c; local drafts, not published).

Scope: All 43 complete learner articles in the shared B196 sample — 10 new kanji (`kanji/還.md`, `那.md`, `邦.md`, `邪.md`, `邸.md`, `郎.md`, `郭.md`, `酪.md`, `酬.md`, `酵.md`), 14 new words (`words/報酬.md`, `官邸.md`, `帰還.md`, `応酬.md`, `新郎.md`, `旦那.md`, `発酵.md`, `輪郭.md`, `還元.md`, `邦人.md`, `邦画.md`, `邸宅.md`, `酪農.md`, `酵素.md`), and 19 edited reuses (`kanji/人.md`, `元.md`, `報.md`, `宅.md`, `官.md`, `帰.md`, `応.md`, `新.md`, `旦.md`, `画.md`, `発.md`, `素.md`, `輪.md`, `農.md`, `風.md`, `魔.md`, `words/おじゃまします.md`, `じゃま.md`, `風邪.md`) plus their exact diffs in `changed-01..02.txt`. Facets: comprehensibility and scoped coverage only. Reviewer model: Gemini 4 Neon (`gemini-4-neon`).

Verdicts:
- Comprehensibility: NEEDS FIX (4 minor findings across `kanji/還.md`, `kanji/郎.md`, `kanji/邪.md`, `words/輪郭.md`; remaining 39 articles CLEAN).
- Scoped coverage: NEEDS FIX (2 minor findings across `kanji/還.md`, `kanji/応.md`, `kanji/素.md`; remaining 40 articles CLEAN).
- Correctness: NOT REVIEWED (unassigned facet).
- Consistency / quiz safety: NOT REVIEWED (unassigned facet).

Findings:
1. Minor | comprehensibility, scoped coverage | `kanji/還.md:35`
   - Claim & impact: The `かえ.る` reading row states *"還る (かえる), return, is listed as another spelling of [帰る](../words/帰る.md) in JMdict, without a rare-spelling label. ... For ordinary going home, learn 帰る; the fuller spelling comparison is in the linked article."* The only link in that cell is `words/帰る.md`, which does not contain the 帰る/還る comparison — it only links onward at the bottom to `../articles/kaeru-change-replace-and-return.md`. A learner clicking the link expecting the comparison hits a dead-end word card and must follow a second link.
   - Remedy: Link `[Kaeru: change, replace, exchange, and return](../articles/kaeru-change-replace-and-return.md)` directly (matching `kanji/帰.md:48`), or state explicitly that `words/帰る.md` points to that comparison article.
   - Evidence: Supplied `common-01.txt` / `kanji-還.md` (`kanji/還.md:35`), direct local repo read of `words/帰る.md`, and rendered captures `desktop-14.png`, `mobile-14.png`, `mobile-14-right.png`.
   - Confidence: High.

2. Minor | scoped coverage | `kanji/応.md:55,59` and `kanji/素.md:58,62`
   - Claim & impact: Both edited reused kanji cards added a new B196 word to `## Common words` (`応酬` in `kanji/応.md:55`; `酵素` in `kanji/素.md:58`), but neither updated the first `## Notes` bullet that enumerates *"The other kanji in the common words are..."* (`kanji/応.md:59` omits `[酬](酬.md)` in `応酬`; `kanji/素.md:62` omits `[酵](酵.md)` in `酵素`, whereas earlier batches updated that exact sentence for `朴` in `素朴` and `窒` in `窒素`). Learners reading the card see an apparently complete partner-kanji list that omits the newly added N1 partner kanji.
   - Remedy: Add `[酬](酬.md)` for `応酬` in `kanji/応.md:59` and `[酵](酵.md)` for `酵素` in `kanji/素.md:62`.
   - Evidence: Supplied `reused-02.txt`, `reused-03.txt`, `changed-01.txt`, `changed-02.txt`.
   - Confidence: High.

3. Minor | comprehensibility | `kanji/郎.md:23`
   - Claim & impact: *"The 'son' sense in the source metadata is useful for name endings such as 太郎 (たろう), not a general counter for counting people."* The card title is `young man; male name ending`, and learners never see KANJIDIC2's hidden `meanings` array (`["son", "counter for sons"]`). Referring to *"the 'son' sense in the source metadata"* and disclaiming a counter without introducing where *"son"* / *"counter"* comes from is abrupt and opaque to an independent reader.
   - Remedy: Introduce the dictionary gloss explicitly in learner-facing prose, e.g., *"English kanji dictionaries (such as KANJIDIC2) often gloss 郎 as 'son' or 'counter for sons'; that reflects male name endings such as 太郎 (たろう), not a general counter for counting people."*
   - Evidence: Supplied `common-02.txt` (`kanji/郎.md:23`) and `frozen-01.txt` (KANJIDIC2 `meanings` for 郎).
   - Confidence: High.

4. Minor | comprehensibility | `kanji/邪.md:35` and `words/輪郭.md:29`
   - Claim & impact: Both articles use the unexplained JMdict internal tag `"search-only"` in learner prose (`kanji/邪.md:35`: *"邪ま is search-only in JMdict, not the model spelling"*; `words/輪郭.md:29`: *"JMdict marks 輪廓 as a rarely used spelling and 輪かく as search-only; this card teaches 輪郭"*). English-speaking learners unfamiliar with JMdict's `sK` flag cannot tell what *"search-only"* means without a brief gloss.
   - Remedy: Gloss it in plain English (e.g., *"listed only for dictionary lookup, not as a standard spelling"*).
   - Evidence: Supplied `common-01.txt` (`kanji/邪.md:35`) and `common-03.txt` (`words/輪郭.md:29`).
   - Confidence: High.

Optional:
- `kanji/還.md:45` (*"not suitable opposing meaning answers"*) and `kanji/邸.md:45` (*"not automatically a safe wrong answer"*): internal quiz-audit wording leaks into learner `## Notes`; rephrasing around quiz choices or meaning overlap (as in `kanji/応.md` / `kanji/素.md`) would read more naturally.
- `kanji/那.md:35`: links `[何](../words/何.md)` (word article) while calling it *"the everyday character is 何"* (compare `kanji/那.md:45`, which links `[何](何.md)`). Linking the kanji card or writing *"the everyday word/spelling"* would be slightly tighter.
- `kanji/邸.md:44`: adding a concrete surname example such as `田中邸 (たなかてい)` would make the `-邸` suffix note immediately actionable.
- Reading-table Type label `"source-only here"` across 8 new kanji cards (`還`, `那`, `邦`, `邪`, `邸`, `郎`, `郭`, `酬`): matches existing repo convention (e.g. `kanji/旦.md`) and is explained by the adjacent cell, so not a defect, though `"recognition-only here"` or a short table intro would be clearer to first-time readers.
- `words/旦那.md:17`: the single example sentence illustrates only the familiar `husband` sense; adding an example for `master`/`patron` (or turning `お隣の旦那さん` into a full example sentence) would broaden coverage of its multi-sense title.

Limits:
- Unassigned facets (`correctness`, `consistency / quiz safety`, mechanical validation) were not reviewed.
- No fresh external web retrieval was performed; assessment relied on the supplied frozen packet (`snapshot.txt`, `rubric-01.txt`, `format-01.txt`, `inventory.json`, `common-01..04.txt`, `reused-01..04.txt`, `changed-01..02.txt`, `quiz-readingDispositions-01.txt`, `frozen-01.txt`, `kanji-還.md`) plus one direct local repository read of `words/帰る.md`.
- Visual/layout inspection covered 9 actual browser captures out of 86 render captures and 26 scroll checks: `b196-render-citation` (`desktop-14.png`, `mobile-14.png`, `desktop-22.png`, `desktop-33.png`, `mobile-33.png`, `desktop-08.png`) and `b196-scroll-citation` (`mobile-14-right.png`, `mobile-15-right.png`, `mobile-22-right.png`). All 9 viewed captures rendered cleanly without clipping or overlap; the remaining 80 render captures and 23 scroll captures were checked via `results.json` metadata only. Browser captures use GitHub Markdown API + Playwright Edge local CSS and do not certify Android WebView/device rendering.