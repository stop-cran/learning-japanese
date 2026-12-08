# B214 R3 English-Speaking Learner Comprehensibility & Scoped Coverage Review

- **Candidate:** `e50f7302f24b61d49603df70199fb5cee45bbdd3` (sole public parent `73b48cf3d57f01e5ac11acf8a65ef6be7a439ac4`, `contentVersion` `312738cfbb8e419c`)
- **Reviewer model:** Gemini 4 Neon (`gemini-4-neon`)
- **Overall verdict:** **18/18 CLEAN** for both comprehensibility and scoped coverage. Zero actionable defects remain.

## 18-Scope Verdict Table

| Path | Comprehension | Scoped Coverage | Evidence |
|---|---|---|---|
| `kanji/杜.md` | CLEAN | CLEAN | Fresh R3 read (`02-articles-01.txt`, `23-since-initial-review.diff`) + fresh 390px local preview (`mobile-03.png`). Revised `## Notes` cleanly explains personal-name allowance vs. grove use. |
| `kanji/柊.md` | CLEAN | CLEAN | Unchanged since R1 (verified via `01-snapshot.json` SHA256 & `23-since-initial-review.diff`); fresh R3 read (`02-articles-01.txt`) + carried R1 local preview (`mobile-04.png`, `mobile-04-table-00.png`). |
| `kanji/柾.md` | CLEAN | CLEAN | Fresh R3 read (`02-articles-01.txt`, `23-since-initial-review.diff`) + fresh 390px local preview (`mobile-05.png`). Revised `## Readings` cites `KANJIDIC2` plainly instead of "frozen metadata". |
| `kanji/梧.md` | CLEAN | CLEAN | Unchanged since R1 (`01-snapshot.json`, `23-since-initial-review.diff`); fresh R3 read (`02-articles-02.txt`) + carried R1 local preview (`mobile-06.png`, `mobile-06-table-00.png`). |
| `kanji/椰.md` | CLEAN | CLEAN | Unchanged since R1 (`01-snapshot.json`, `23-since-initial-review.diff`); fresh R3 read (`02-articles-02.txt`) + carried R1 local preview (`mobile-07.png`, `mobile-07-table-00.png`). |
| `words/杜仲茶.md` | CLEAN | CLEAN | Fresh R3 read (`02-articles-03.txt`, `18`/`19`, `23-since-initial-review.diff`) + fresh 390px local preview (`mobile-10.png`). Introduces `(tochū tea)` up front; example translations read naturally in English. |
| `words/柊.md` | CLEAN | CLEAN | Fresh R3 read (`02-articles-03.txt`, `04-declarations.json`, `23-since-initial-review.diff`) + fresh 390px local preview (`mobile-11.png`). Four-kana cue (`ひ・い・ら・ぎ` vs. dictionary `ひらぎ`) is explicit and matches `typing_hint`. |
| `words/柾.md` | CLEAN | CLEAN | Unchanged since R1 (`01-snapshot.json`, `23-since-initial-review.diff`); fresh R3 read (`02-articles-03.txt`) + carried R1 local preview (`mobile-12.png`). |
| `words/抵梧.md` | CLEAN | CLEAN | Fresh R3 read (`02-articles-02.txt`, `20`/`24`, `23-since-initial-review.diff`) + fresh 390px local preview (`mobile-09.png`). Explains one-way Type acceptance on `相違`/`違い`/`矛盾` vs. narrower reverse prompt without implying everyday interchangeability or equal kana credit. |
| `words/椰子.md` | CLEAN | CLEAN | Unchanged since R1 (`01-snapshot.json`, `23-since-initial-review.diff`); fresh R3 read (`02-articles-04.txt`) + carried R1 local preview (`mobile-14.png`). |
| `kanji/仲.md` | CLEAN | CLEAN | Retained edit unchanged since R1 (`03-retained.diff`, `23-since-initial-review.diff`); carried R1 local preview (`mobile-00-table-00.png`). |
| `kanji/子.md` | CLEAN | CLEAN | Retained edit unchanged since R1 (`03-retained.diff`, `23-since-initial-review.diff`); carried R1 local preview (`mobile-01-table-00.png`). |
| `kanji/抵.md` | CLEAN | CLEAN | Retained edit unchanged since R1 (`03-retained.diff`, `23-since-initial-review.diff`); carried R1 local preview (`mobile-02-table-00.png`). |
| `kanji/茶.md` | CLEAN | CLEAN | Retained edit unchanged since R1 (`03-retained.diff`, `23-since-initial-review.diff`); carried R1 local preview (`mobile-08-table-00.png`). |
| `words/森.md` | CLEAN | CLEAN | Fresh R3 read (`03-retained.diff`, `23-since-initial-review.diff`) + fresh 390px local preview (`mobile-13.png`). Now introduces `杜` and the shrine-grove sense directly before `鎮守の杜` in `## Meaning`, and contrasts `鎮守の森`/`鎮守の杜` cleanly in `## How the kanji combine`. |
| `words/相違.md` | CLEAN | CLEAN | Fresh R3 read (`03-retained.diff`, `04-declarations.json`, `24-type-grade-deltas.json`) + fresh 390px local preview (`mobile-15.png`). Explains that the broad Type prompt accepts dated `抵梧 (ていご)` while guiding learners to `意見の相違` for present-day formal discussion. |
| `words/矛盾.md` | CLEAN | CLEAN | Fresh R3 read (`03-retained.diff`, `04-declarations.json`, `24-type-grade-deltas.json`) + fresh 390px local preview (`mobile-16.png`). Frames `抵梧 (ていご)` as older writing for provisions and directs learners to `矛盾` for present-day logical contradictions. |
| `words/違い.md` | CLEAN | CLEAN | Fresh R3 read (`03-retained.diff`, `04-declarations.json`, `24-type-grade-deltas.json`) + fresh 390px local preview (`mobile-17.png`). Clearly warns not to use dated `抵梧` for everyday "What's the difference?" while explaining the Type acceptance. |

## Reconciliation of R1 Findings & R3 Focus Checks

1. **R1 Defect #1 (`words/森.md` — `NEEDS FIX` → `CLEAN`):** Resolved. `## Meaning` now adds `When もり means the grove around a shrine, it can also be written [杜](../kanji/杜.md).` immediately before the `鎮守の杜から鳥の声が聞こえます。` example, eliminating the cold jump to an unfamiliar kanji/sense.
2. **R1 Optional #1 (`kanji/杜.md`):** Resolved. "The name-use classification does not turn the tree or grove into a person's name." is replaced by `杜 is also allowed in personal names; in 鎮守の杜 it names a grove, not a person.`—immediately understandable to beginners.
3. **R1 Optional #2 (`kanji/柾.md`):** Resolved. "There is no on reading in the frozen metadata." is replaced by `KANJIDIC2 lists no on reading for 柾.`—transparent and matches the page's citation footer.
4. **R1 Optional #3 (`kanji/椰.md`):** Unchanged (cosmetic table-bottom spacing in local HTML preview only; non-blocking).
5. **Four-kana `柊` cue (`words/柊.md`):** Clear and learner-friendly. `typing_hint` (`One kanji with 冬; four kana.`) and `## How the kanji combine` (`**ひ・い・ら・ぎ**` vs. shorter dictionary `**ひらぎ**`) prevent learners from being surprised by the four-kana reading.
6. **New tea translations (`words/杜仲茶.md`):** Natural and idiomatic (`tochū tea` introduced in the opening sentence; "I bought tochū tea at the shop." / "I put cold tochū tea in my water bottle.").
7. **One-way Type allowances (`words/抵梧.md`, `words/相違.md`, `words/矛盾.md`, `words/違い.md`):** Both sides are accurate and clear. Each passage names the kanji spelling `抵梧` as accepted on the broad Type prompts (with `(ていご)` purely as a reading gloss, never implying equal full credit for kana—matching `24-type-grade-deltas.json` where `抵梧` grades `Alternative` and `ていご` grades `KanaOnly`), preserves the one-way asymmetry (narrow reverse prompt on `抵梧`), and explicitly warns against using dated `抵梧` as a modern everyday synonym.
8. **New defects:** None.

## Evidence Ledger & Limits

- **Fresh R3 direct text reads:** `shared-read-list.json`, all 15 named files in `b214-e50f7302f24b-blind` (`00-readme.txt`, `01-snapshot.json`, `02-articles-01..04.txt`, `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `17-since-prior.diff`, `18-original-tea-heading.json`, `19-current-tea-heading.json`, `20-discrepancy-before-and-trial.json`, `23-since-initial-review.diff`, `24-type-grade-deltas.json`), plus `11-render-index.json`.
- **Fresh R3 pixel inspections (local browser 390px preview, `b214-e50f7302f24b-render`):** `mobile-03.png` (`kanji/杜.md`), `mobile-05.png` (`kanji/柾.md`), `mobile-09.png` (`words/抵梧.md`), `mobile-10.png` (`words/杜仲茶.md`), `mobile-11.png` (`words/柊.md`), `mobile-13.png` (`words/森.md`), `mobile-15.png` (`words/相違.md`), `mobile-16.png` (`words/矛盾.md`), `mobile-17.png` (`words/違い.md`). All 9 wrapped cleanly with no clipping, broken links, or layout defects.
- **Carried R1 evidence:** Used only for the 9 byte-identical unchanged scopes (`kanji/柊.md`, `kanji/梧.md`, `kanji/椰.md`, `words/柾.md`, `words/椰子.md`, `kanji/仲.md`, `kanji/子.md`, `kanji/抵.md`, `kanji/茶.md`), confirmed unchanged via `01-snapshot.json` and `23-since-initial-review.diff`.
- **Limits:** Visual evidence is from the local Python-Markdown / Chromium browser preview (`390px` mobile), not native Android app rendering.