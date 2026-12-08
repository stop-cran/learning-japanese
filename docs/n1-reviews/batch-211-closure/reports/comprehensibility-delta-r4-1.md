# B211 Confirmation Review — Comprehensibility & Scoped Coverage

## Snapshot
- Candidate: `2f40c704631423066b4ed5b8a856cd13b3fddc3a` (initial reviewed: `6d680c5aa3b09bfaa8cc68d3f0d6c60819a0be74`)
- Base / selection: `6283e4e6e10b73a1b43cc6838196f0a40443dd3b`
- `contentVersion`: `1d31985c73541652`
- `manifestSha256`: `ea80605fd648d388aaf683bdcd478ec1a5ef5f6057f742ecabd01e4050d6f997`
- Exposed response-model identifier: `gemini-4-neon` (Gemini 4 Neon)

## Resolution of Original Findings (F1–F3)
- **F1 (Missing name-use / jinmeiyō orientation on `旭 昂 昌 昴 晃`) — RESOLVED.** All five cards now state in `Notes` that the `grade-9` classification marks a name-use (`jinmeiyō`) kanji rather than a ninth school grade and that personal-name readings are outside the card's scope.
- **F2 (Internal pipeline jargon in reading notes on `旭 昂 昌 晃`) — RESOLVED.** All `"pinned JMdict snapshot"`, `"priority tags"`, and `"frozen inventory"` wording has been replaced with plain learner explanations (`"marks 朝日, not 旭, as the common spelling"`, `"JMdict does not list 昂がる as a spelling"`, `"marks only 繁盛 as the common spelling"`, `"not one of this card's kun readings, which follow KANJIDIC2"`).
- **F3 (Prose `typing_hint` on `words/意気軒昂.md`) — RESOLVED.** `words/意気軒昂.md:8` is now `typing_hint: 昂`, and `How the kanji combine` connects it (`"and a typing hint with 昂 asks for it"`).

## Assessment of Revision Changes
- **Corrected `kanji/昂.md` wording:** Clear and accurate. `あ.がる` and `たか.い` redirect to `上がる`/`高い`; `たか.ぶる` clearly pairs `昂ぶる` (`昂` = `たか`) and `昂る` (`昂` = `たかぶ`) alongside `高ぶる` without unverified frequency claims.
- **`kanji/宿.md` reading rows:** Clear. Added `やど.る` (`宿る (やどる) — dwell in; reside within.`) and `やど.す` (`宿す (やどす) — harbor; carry (a child).`), paired with the `Notes` contrast (`"Unlike the noun やど, やど.る is intransitive and やど.す is transitive."`).
- **Article examples:**
  - `words/旭日.md`: Added `旭日のアメリカ` contrasted with `落日のイギリス` (`落日` glossed as setting sun), making the figurative sense concrete.
[Historical source-derived example omitted. The final card uses independently authored examples.]
  - `words/意気軒昂.md`: Added `四字熟語を知る辞典`'s literary quote `「まだ意気軒昂なのだ」` with kana on both quote and author, supporting the `な-adjective` explanation alongside Daijisen's `たる-adjective` phrase and the original sentence.
- **Clue & grammar distinctions:**
  - `words/意気軒昂.md`: Clearly separates Digital Daijisen's `たる-adjective` (`ト・タル`) from JMdict / `四字熟語を知る辞典`'s `な-adjective` usage.
  - `words/昴宿.md`: `typing_hint: 宿` and the `**Spelling cue:**` note cleanly distinguish `昴宿` from bare `昴` and `昴星`.
  - `words/隆昌.md`, `words/繁栄.md`, `words/隆盛.md`: Mutual `typing_alternatives` are clearly explained in each card's `**Typing quiz:**` paragraph while preserving grammatical boundaries (`隆昌` noun-only; `繁栄` forms intransitive `繁栄する`; `隆盛` adds `な-adjective` `隆盛な`).

## Per-Article Verdicts (18 scopes)
| Article | Comprehensibility | Scoped Coverage |
| --- | --- | --- |
| `kanji/旭.md` | CLEAN | CLEAN |
| `kanji/昂.md` | CLEAN | CLEAN |
| `kanji/昌.md` | CLEAN | CLEAN |
| `kanji/昴.md` | CLEAN | CLEAN |
| `kanji/晃.md` | CLEAN | CLEAN |
| `words/旭日.md` | CLEAN | CLEAN |
| `words/意気軒昂.md` | CLEAN | CLEAN |
| `words/隆昌.md` | CLEAN | CLEAN |
| `words/昴宿.md` | CLEAN | CLEAN |
| `words/晃晃.md` | CLEAN | CLEAN |
| `kanji/宿.md` (retained) | CLEAN | CLEAN |
| `kanji/日.md` (retained, unchanged since initial) | CLEAN | CLEAN |
| `kanji/意.md` (retained, unchanged since initial) | CLEAN | CLEAN |
| `kanji/気.md` (retained, unchanged since initial) | CLEAN | CLEAN |
| `kanji/軒.md` (retained, unchanged since initial) | CLEAN | CLEAN |
| `kanji/隆.md` (retained, unchanged since initial) | CLEAN | CLEAN |
| `words/繁栄.md` (retained) | CLEAN | CLEAN |
| `words/隆盛.md` (retained) | CLEAN | CLEAN |

*(CLEAN = no actionable defect established within the reviewed scope, not exhaustive certification.)*

## Remaining Defects
- None.

## Optional
- `words/晃晃.md:8` (`typing_hint: Repeat 晃 without 々`) is unambiguous for English-speaking learners and clearer than the earlier `晃; no 々`, though it remains English prose rather than a language-neutral script cue if the app localizes the caption into non-English languages.
- `kanji/宿.md:32-33` ends the two new reading-table glosses with periods while the first two rows omit trailing periods (cosmetic only).

## Browser Captures & Limits
- **Delta files read:** `b211-delta-2f40c7046314`: `snapshot.json`, `since-initial-01.txt`, `since-initial-02.txt`, and all 13 changed/added full article texts (`article-00`, `03`–`07`, `11`–`17`); `b211-r4-render/results.json` (header/schema verification).
- **Individual `b211-r4-render` captures directly pixel-inspected (8 captures, all verified `contentVersion 1d31985c73541652`, clean alignment, wrapping, and glyph legibility):**
  - `desktop-00.png` and `mobile-00-table-00.png` (`kanji/宿.md` — verifies the two added reading rows on desktop and mobile right-scrolled table edge).
  - `mobile-04-table-00.png` (`kanji/昂.md` — verifies the rewritten `あ.がる`, `たか.い`, `たか.ぶる` reading-table cells on mobile right-scrolled edge).
  - `desktop-11.png` (`words/意気軒昂.md` — verifies the expanded `ト・タル` / `な-adjective` paragraph).
  - `desktop-15.png` and `mobile-15.png` (`words/繁栄.md` — verifies the added `**Typing quiz:**` paragraph at 1280px and 390px).
  - `desktop-17.png` and `mobile-17.png` (`words/隆盛.md` — verifies the added `**Typing quiz:**` paragraph at 1280px and 390px).
- **Carried from prior review (`b211-author-v3-render`):** Full 43-capture pixel inspection of initial `6d680c5aa3b09bfaa8cc68d3f0d6c60819a0be74` (`contentVersion d6f862867af45156`), including the five retained kanji cards unchanged since initial (`kanji/意.md`, `kanji/日.md`, `kanji/気.md`, `kanji/軒.md`, `kanji/隆.md`).
- **Inspection & environment limits:**
  - Because the image viewer enforces a 10-image rolling session limit (and 2 prior captures remained in context), the other updated `b211-r4-render` captures (`desktop-03..07, 12..14, 16`, `mobile-00, 03..07, 11..14, 16`, `mobile-03, 05..07-table-00`) could not be opened in this session and are **not** claimed as pixel-inspected at `1d31985c73541652`.
  - Browser captures reflect GFM + local CSS in headless Edge at 1280px and 390px only; no Android/device rendering or runtime Type-mode grading behavior is inferred.
  - Other review facets (source fidelity, mechanical/schema validation, native Android behavior) remain unassigned.