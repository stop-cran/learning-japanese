### B196 Confirmation Report (Comprehensibility & Scoped Coverage)

**Snapshot:** Final `9b8709dda7438272aade09b7ceab268fb994a261` (`contentVersion: 7e49c41f510e842b`) vs. initial `e153f59b6357bb07226ff50cff7ff4c9e723d236` (base `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; local committed drafts, not published).
**Scope & Model:** Bounded original-reviewer confirmation of the 8 changed learner articles (`kanji/応.md`, `kanji/素.md`, `kanji/還.md`, `kanji/邪.md`, `kanji/郎.md`, `words/旦那.md`, `words/輪郭.md`, `words/還元.md`) and 3 linked destination articles (`words/要領.md`, `words/返却.md`, `articles/kaeru-change-replace-and-return.md`), retaining initial review of the 35 unchanged articles. Facets: comprehensibility and scoped coverage only. Model: Gemini 4 Neon (`gemini-4-neon`).

**Verdicts:**
- **Comprehensibility:** CLEAN
- **Scoped coverage:** CLEAN
- **Correctness / Consistency & quiz safety:** NOT REVIEWED (unassigned facets)

**Original Finding Dispositions (4/4 Resolved):**
1. **RESOLVED** — `kanji/還.md:35` (comprehensibility, scoped coverage): Direct link `[帰る/還る spelling comparison](../articles/kaeru-change-replace-and-return.md)` now points straight to the comparison article, whose `## 還る: a more marked spelling of return` section (verified in `destinations.txt`) supplies the promised spelling comparison.
2. **RESOLVED** — `kanji/応.md:59` and `kanji/素.md:62` (scoped coverage): First `## Notes` bullet now includes `and [酬](酬.md), "repay; reward; respond," in 応酬.` (`応`) and `and [酵](酵.md), fermentation, in 酵素.` (`素`), matching every partner kanji in `## Common words`.
3. **RESOLVED** — `kanji/郎.md:23` (comprehensibility): Explicitly introduces `KANJIDIC2's English glosses include 'son' and 'counter for sons'. Think of male name endings such as 太郎 (たろう), not a general way to count people.` — self-contained without presupposing hidden metadata.
4. **RESOLVED** — `kanji/邪.md:35` and `words/輪郭.md:29` (comprehensibility): Replaced unexplained JMdict tag `"search-only"` with plain-English `"a dictionary search aid in JMdict, not the spelling taught here"` (`邪`) and `"lists 輪かく only as a dictionary search aid"` (`輪郭`).

**Additional Changes Checked (No Regressions):**
- `words/輪郭.md:25` (`要領` comparison): Clear, concise, matches `words/要領.md`; fits naturally after `要旨`/`要点`.
- `words/還元.md:25` (`返却` comparison): Clear, concise, matches `words/返却.md`; contrasts cleanly with `返す`/`返る`.
- `words/旦那.md:15-17` (address vs. financial-patron distinction): Improves comprehensibility by clearly separating familiar husband/house-or-shop master, `'sir'`/`'boss'` address, and the specific financial-patron sense (`not any kind of supporter`). No regression.

**Optional Original Suggestions:**
- All 5 optional polish items from the initial report remain **OPTIONAL** (non-blocking).

**Inspected Packet Ranges & Visual Captures:**
- Packet `b196-confirm-9b8709dda743` (read complete via `<=230`-line ranges): `overview.txt` (1–27), `learner.diff` (1–171), `articles-01.txt` (1–173), `articles-02.txt` (1–220), `destinations.txt` (1–200, 201–292), `evidence-summary.txt` (1–11).
- Visual renders inspected (10 captures, all clean with no clipping/overlap/layout regressions):
  - `b196-render-confirmation`: `desktop-06.png` (`応`), `desktop-11.png` (`素`), `desktop-14.png` (`還`), `desktop-17.png` (`邪`), `desktop-19.png` (`郎`), `mobile-33.png` (`旦那`), `desktop-35.png` (`輪郭`), `mobile-36.png` (`還元`).
  - `b196-scroll-confirmation`: `mobile-14-right.png` (`還` table right edge), `mobile-17-right.png` (`邪` table right edge).

**Limits:**
- Bounded confirmation of the 8 changed articles and 3 destination articles only; 35 unchanged articles retain initial-review scope.
- Unassigned facets (linguistic certification, correctness, consistency/quiz safety, mechanical gates) were not reviewed.
- Visually inspected 10 of 86 render + 26 scroll captures; remaining captures are attested only by supplied `evidence-summary.txt` metadata.
- Captures are local Edge / GitHub Markdown API renders, not Android WebView or physical device renders.
- Supplied confirmation packet only; no fresh web retrieval or repository edits.