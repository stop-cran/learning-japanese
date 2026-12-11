# B229 R1 Independent Comprehensibility & Scoped-Coverage Review

- **Candidate commit:** `4e75145966a4a3779297e32056ac1b620929431f` (base `d0578da5b22b5387a2b0cbfe1aa1b02d4adc8fe2`, contentVersion `4cf3a0cc097df17f`)
- **Reviewer model:** Gemini 4 Neon (`gemini-4-neon`)

## Verdicts by Path

| Path | Scope | Comprehensibility | Scoped Coverage |
| --- | --- | --- | --- |
| `kanji/芙.md` | Full new article | **CLEAN** | **CLEAN** |
| `kanji/芹.md` | Full new article | **CLEAN** | **CLEAN** |
| `kanji/苑.md` | Full new article | **CLEAN** | **CLEAN** |
| `kanji/蓉.md` | Full new article | **CLEAN** | **CLEAN** |
| `words/外苑.md` | Full new article | **CLEAN** | **CLEAN** |
| `words/芙蓉.md` | Full new article | **CLEAN** | **CLEAN** |
| `words/芹.md` | Full new article | **CLEAN** | **CLEAN** |
| `kanji/外.md` | Retained (changed passages & direct interactions only) | **CLEAN** | **CLEAN** |

## Actionable Findings

None. All eight articles are clear, well-structured, and appropriately scoped for an English-speaking learner:
- **Reading allocation & zero-reading-quiz cards:** `kanji/芙.md` (`quizOnyomi: []`) and `kanji/蓉.md` (`quizOnyomi: []`) clearly explain in both the Readings table and Notes why no reading question is asked (unlisted-reading collision with `舗` for フ and `陶` for ヨウ), that the meaning quiz remains active, and that the readings stay in the card's reference data. `kanji/芹.md` properly selects only `せり` and keeps rare/archaic `キン` (`芹菜`, `献芹`) recognition-only. `kanji/苑.md` properly selects only `エン`, keeps `オン` and `その` recognition-only, and clearly documents KANJIDIC2 `う.つ` as `source-only` alongside Kanjipedia `ウツ`.
- **Examples, translations & contrasts:** All example sentences across `words/外苑.md`, `words/芙蓉.md`, and `words/芹.md` are natural, accurately glossed, and have exact kana readings. Practical contrasts are strong—especially distinguishing cotton rose (shrub) vs. lotus (water plant) in `words/芙蓉.md`, flagging English "Japanese parsley" ambiguity (`芹` vs. `三つ葉` vs. `パセリ`) and poisonous `毒芹` in `words/芹.md`, and pairing `外苑`/`内苑` while contrasting `庭`/`公園` in `words/外苑.md`.
- **Look-alikes & spelling task:** Kanji look-alike notes align with declared `distractors`. Word `typing_hint` fields (`Not 外延 or 外縁`, `Not 不要 or 扶養`, `Not 競り, an auction`) match the actual IME homophones and align with the Type harness outputs (`Exact` on target kanji, `KanaOnly` on kana, `Wrong` on homophones and excluded synonyms).
- **Retained `kanji/外.md`:** The three additions (`[外苑](../words/外苑.md) がいえん` in Readings `ガイ`, the Common words entry, and the Notes breakdown linking `[苑](苑.md)`) match surrounding conventions and complete the reciprocal link cleanly.

## Optional Suggestions (Non-blocking)

1. **`kanji/芙.md`, `kanji/芹.md`, `kanji/蓉.md` (Readings intro):** Each includes *"Rows marked **source-only** are reference readings, not selected for practice."*, although none of these three tables contain a `source-only` row (only `kanji/苑.md` does). Omitting that sentence when unused—or broadening it to cover recognition-only rows—would avoid a minor mismatch, though the row text itself is unambiguous.
2. **`kanji/苑.md` (Readings `オン` row):** `鹿苑 ろくおん` has no English gloss (unlike `紫苑 しおん — Tartarian aster` and `御苑 ぎょえん, "imperial garden"`). Adding a brief gloss (e.g., *"deer park"*) would help English-speaking learners.
3. **`kanji/蓉.md` (Notes):** `蓉城` is mentioned without a reading; adding its reading (`ようじょう`) would help learners who want to pronounce it.
4. **`words/外苑.md` (Distinctive meaning):** `庭園` is mentioned without a reading (`ていえん`); adding `(ていえん)` would keep reading support consistent across the article.

## Exact Read & Visual Coverage

- **Shared read list (`-blind\shared-read-list.json`) — all 9 files read fully in order:**
  1. `01-snapshot.json`
  2. `02-articles-01.txt` (`kanji/芙.md`, `kanji/芹.md`, `kanji/苑.md`)
  3. `02-articles-02.txt` (`kanji/蓉.md`, `words/外苑.md`, `words/芙蓉.md`, `words/芹.md`)
  4. `02-articles-03.txt` (`kanji/外.md`)
  5. `03-retained.diff`
  6. `04-declarations.json`
  7. `05-relevant-families-01.xml`
  8. `05-relevant-families-02.xml`
  9. `06-publisher-evidence.json`
- **Additional packet files read:**
  - `-blind\family-index.json`
  - `-render\results.json`
  - `-type-r1\installed-stdout.tsv`
  - `-type-r1\without-target-declarations-stdout.tsv`
- **Visual captures inspected directly (21/21 PNGs):**
  - Desktop (8/8): `desktop-00.png` through `desktop-07.png` (`外`, `芙`, `芹`, `苑`, `蓉`, `外苑`, `芙蓉`, `芹` word) — all rendered cleanly with no overflow, clipping, or broken links.
  - Mobile (8/8): `mobile-00.png` through `mobile-07.png` — clean wrapping and hierarchy across all 8 cards.
  - Mobile table right-edge captures (5/5): `mobile-00-table-00.png` through `mobile-04-table-00.png` — horizontal scrolling reaches the full right edge cleanly on all 5 kanji tables.

## Limits

- Read-only review of the blind packet, local Playwright/Edge browser captures, and Type harness TSV outputs; no native Android device rendering, live quiz execution, Git inspection, or external web fetching was performed.
- On retained `kanji/外.md`, review was strictly limited to the changed passages in `03-retained.diff` and direct interactions with `words/外苑.md` and `kanji/苑.md`.
- Note on `words/芙蓉.md` Type TSV: `ふよう` (hiragana) was tested (`KanaOnly`), whereas katakana `フヨウ` was not listed as a separate probe row (unlike `セリ` on `words/芹.md`).