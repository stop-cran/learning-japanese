Snapshot: 1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1 (base/selection base 03ab49d3433cd84540495b3de317877f33a68f0f; content version e43c81ed1ef15980; no uncommitted changes).

Scope:
- Assigned facet: Comprehensibility, including Scoped Coverage, for an English-speaking learner (read-only blind review; Correctness and Consistency/Quiz Safety unassigned).
- Model: Gemini 4 Neon (`gemini-4-neon`).
- Text/source files actually read in full: `snapshot.txt`, `scope-01.txt`, `rubric-01.txt`, `format-01.txt`, `common-01.txt` (6 new kanji: 叶, 哉, 啄, 喬, 嘉, 圭), `common-02.txt` (7 new words: 叶う, 叶える, 啄木, 喬木, 嘉納, 圭角, 快哉), `reused-01.txt` (4 retained kanji: 快, 木, 納, 角), `changed-01.txt` (retained diffs — assessed only changed passages and interaction with new cards), `primary-01.txt`, `dictionary-index-01.txt`, `families-02.txt`, `families-03.txt`, `families-04.txt`, `source-characterEntries-01.txt`, `source-publisherObservations-01.txt`, `scope-readingDispositions-01.txt`, and mechanical `render-locations-01.txt`, `render-captures-01.txt`, `render-captures-02.txt`, `render-table-edges-01.txt`, `render-details-01.txt`.
- Text/source files NOT read: `families-01.txt`, `families-05.txt`, `comparison-01..19.txt`, `catalog-kanji-*.txt`, `catalog-words-*.txt`, `content-contract-*.txt`, `level-policy-*.txt`, `n1-contract-01.txt`, `stroke-evidence-01.txt`, `pin-01.txt`, `frozen-01.txt`, and live external publisher pages (carried publisher observations were not freshly re-fetched).
- Browser-render images actually inspected (21 PNGs; headless Edge GitHub-Markdown/local-CSS captures, NOT Android or physical-phone evidence):
  - Desktop full (7): `desktop-00.png` (叶), `desktop-01.png` (哉), `desktop-02.png` (啄; `豖` renders cleanly), `desktop-03.png` (喬), `desktop-04.png` (嘉), `desktop-05.png` (圭), `desktop-10.png` (叶う).
  - Mobile 390px full (4): `mobile-00.png` (叶), `mobile-01.png` (哉), `mobile-14.png` (嘉納), `mobile-16.png` (快哉).
  - Mobile 390px right-edge table captures (8): `mobile-00-table-00.png` (叶), `mobile-01-table-00.png` (哉), `mobile-02-table-00.png` (啄), `mobile-03-table-00.png` (喬), `mobile-04-table-00.png` (嘉), `mobile-05-table-00.png` (圭), `mobile-07-table-00.png` (木), `mobile-08-table-00.png` (納).
  - Unscaled long-page detail crops (2): `mobile-08-part-1.png` (納), `mobile-09-part-1.png` (角).
- Unseen images (28 PNGs): `desktop-06..09.png`, `desktop-11..16.png`, `mobile-02..13.png`, `mobile-15.png`, `mobile-06-table-00.png` (快), `mobile-09-table-00.png` (角), `mobile-08-part-0.png`, `mobile-08-part-2.png`, `mobile-09-part-0.png`.

Verdicts (Comprehensibility / Scoped Coverage; Correctness and Consistency unassigned):
- `kanji/叶.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/哉.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/啄.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/喬.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/嘉.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/圭.md`: Comprehensibility NEEDS FIX | Scoped Coverage CLEAN
- `words/叶う.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/叶える.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/啄木.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/喬木.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/嘉納.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/圭角.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/快哉.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/快.md` (changed passages only): Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/木.md` (changed passages only): Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/納.md` (changed passages only): Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/角.md` (changed passages only): Comprehensibility CLEAN | Scoped Coverage CLEAN

Findings:
1. Minor | Comprehensibility | `kanji/圭.md:23`
   - Claim: Line 23 states, "The separate 字通 entry classifies the character as a pictograph of that ritual object." Two standalone-English comprehensibility gaps appear here: (1) `字通` is written in bare kanji with no kana/romanization (`じつう` / *Jitsū*) and no English gloss identifying it as a Japanese kanji/character dictionary; (2) `"The separate ... entry"` presupposes the Kotobank page structure (separate from Digital Daijisen), which has not been introduced in the body text (Digital Daijisen is only mentioned at the bottom `Metadata:` line).
   - Learner impact: An English-speaking learner reading the standalone card encounters an unread Japanese book title and a dangling `"separate"` reference in the opening paragraph of `## Meaning and origin`.
   - Remedy: Rewrite line 23 to stand alone in English, e.g., `The character dictionary Jitsū (字通, じつう) classifies the character as a pictograph of that ritual object.` (Optionally align `Metadata:` on line 43 to include `Jitsū` / `じつう` as well.)
   - Evidence: `kanji/圭.md:23,43` (`common-01.txt`), visually confirmed in `desktop-05.png`; `rubric-01.txt` standalone English explanation and selective kana/gloss guidance.
   - Confidence: High.

Optional:
- `kanji/圭.md:37`: `"No kun readings are listed in the frozen metadata."` — `"frozen metadata"` reflects internal authoring terminology; `"KANJIDIC2"` or `"the reference metadata"` would be more transparent to learners.
- `kanji/納.md:40`: In `## Readings`, all other unselected rows (`ナ`, `ナン`, `トウ`, `-おさ.める`, `おさ.まる`) state `not selected for questions here` inside the table cell, while the updated `ノウ` row leaves that status to the prose below the table. Adding a brief `(not selected for reading questions here)` in the `ノウ` cell would keep the table self-contained when scanned.
- `words/啄木.md:33`: `"a separately headed biwa-music title"` — briefly glossing `biwa` (traditional Japanese lute) would help learners unfamiliar with the instrument.

Limits:
- Visual inspection covered 21 of 49 browser-render PNGs in headless Microsoft Edge (GitHub Markdown API + local CSS); it does not verify native Android rendering, physical phones, system CJK fonts, or accessibility, nor the 28 uninspected PNGs listed above.
- Carried publisher observations (`source-publisherObservations-01.txt`, `source-characterEntries-01.txt`) were treated as author-supplied evidence, not freshly retrieved from live Kanjipedia/Kotobank/Weblio pages.
- Correctness (outside incidental comprehensibility checks) and Consistency / Quiz Safety (including `quiz_exclusions`, comparison bodies, and manifest/catalog checks) were unassigned and not reviewed.