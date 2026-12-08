B216 R4 learner-comprehensibility and scoped-coverage recheck complete (`662575376b650df1c9635dc4b012f9eaf12918ab`, public parent `795ec6458867d66bee851f262d380f2b4cdd8dd3`, `contentVersion: ed0a10e2640805c5`, baseline: my R2 review of `a6993a36d6298ad71786036d7e7d71f902670bf9`).

### Summary Verdict
All 18 articles (11 new, 7 retained edits/direct interactions) are **CLEAN | CLEAN**. No new blocking or non-blocking defects were introduced in R4. The R4 revisions strengthen standalone English clarity, Buddhist scope accuracy (`欣求`, `欣`, `求`), `うしお` disambiguation (`汐`), and `欽定` Type-quiz cueing and near-synonym contrast (`勅定`).

### Full 18-Path Table

| Path | Comprehensibility | Scoped coverage |
|---|---|---|
| `kanji/欣.md` (new, revised) | CLEAN | CLEAN |
| `kanji/欽.md` (new) | CLEAN | CLEAN |
| `kanji/毅.md` (new) | CLEAN | CLEAN |
| `kanji/毬.md` (new) | CLEAN | CLEAN |
| `kanji/汐.md` (new, revised) | CLEAN | CLEAN |
| `words/欣然.md` (new, revised) | CLEAN | CLEAN |
| `words/欣求.md` (new, revised) | CLEAN | CLEAN |
| `words/欽定.md` (new, revised) | CLEAN | CLEAN |
| `words/毅然.md` (new) | CLEAN | CLEAN |
| `words/毬果.md` (new) | CLEAN | CLEAN |
| `words/潮汐表.md` (new) | CLEAN | CLEAN |
| `kanji/定.md` (retained) | CLEAN | CLEAN |
| `kanji/果.md` (retained) | CLEAN | CLEAN |
| `kanji/求.md` (retained, revised) | CLEAN | CLEAN |
| `kanji/潮.md` (retained) | CLEAN | CLEAN |
| `kanji/然.md` (retained) | CLEAN | CLEAN |
| `kanji/表.md` (retained) | CLEAN | CLEAN |
| `words/潮.md` (retained) | CLEAN | CLEAN |

### Evaluation of R4 Changes Since R2 (`17-since-initial-review.diff`)
1. **`words/欣求.md`**: Broadening the gloss to "earnest Buddhist aspiration" and meaning to "seeking a spiritual goal wholeheartedly and with joy" removes Pure-Land-only over-narrowing. The revised first example (`若い僧は悟りを欣求し、山で修行を続けた。`) provides a genuinely distinct second context (enlightenment `悟り` vs. Pure Land rebirth `極楽往生`) and contrasts `欣求し` with `欣求する`; readings and English are natural and clear. Expanding `quiz_exclusions` to `[求める, 祈る, 願う, 願い, 希望, 望む, 望み, 憧れる]` removes Meaning-quiz overlap with everyday seeking/praying/wishing words while keeping `開眼` exposed. Visible Type hint (`Two kanji; the first contains 欠.`) remains clear.
2. **`kanji/欣.md` & `kanji/求.md`**: Both now align with the broadened `欣求` scope (`pursues a spiritual goal` in `kanji/欣.md` Meaning and origin; `earnestly seeking a spiritual goal in Buddhism` in `kanji/求.md` `グ` row). Retaining "especially for rebirth in the Pure Land" in `kanji/欣.md`'s `ゴン` row is consistent and helpful.
3. **`words/欽定.md`**: Adding `typing_hint: First kanji has 金 left of 欠.` gives an immediately intelligible visual cue that distinguishes `欽定` from `勅定`/`勅諚`/`勅令`/`決定`/`命令`. Changing Example 2 from `編集した` to `編纂した (へんさんした)` ("compiled") fits the imperial compilation `『四庫全書』` better, and the explanation cleanly distinguishes Iwakura Tomomi's **proposal** from promulgation. The new `勅定 (ちょくじょう)` contrast paragraph in `Synonyms and antonyms` clearly explains both semantic overlap and different first kanji/reading.
4. **`kanji/汐.md`**: Expanding the `うしお` row ("The separate うしお entry also lists culinary abbreviations; it is the sea meaning that is poetic.") prevents dictionary-lookup confusion and stays consistent with `kanji/潮.md` and `words/潮.md`.
5. **`words/欣然.md`**: Replacing "Read the と together with the description..." with "In both examples, **欣然と** means “gladly”; the next verb tells you what the person did." is simpler and clearer for English learners.

### Reconciliation of Prior R2 Optional Observations
All 5 optional, non-blocking observations from R2 remain unchanged in R4 and remain optional (none affect CLEAN verdicts):
1. `words/毬果.md` (`種子` vs. `種`; "the learner" vs. "we") — unchanged, still optional.
2. `kanji/毅.md` (bare `ごうき` in the `ギ` row before `剛毅` appears in `Common words`) — unchanged, still optional.
3. Unexplained dictionary name `Shin Jigen` and "heads this spelling" phrasing (`kanji/欣.md` et al.) — unchanged, still optional.
4. `kanji/定.md` (`(よてい)` vs. bare `きんてい` punctuation in retained Readings table) — unchanged, still optional.
5. `words/潮汐表.md` (no optional cross-mention of `潮見表`) — unchanged, still optional.

### New Defects
None. Confidence: **high** for text, quiz cues, and preview layout legibility.

### Direct Reads & Fresh Image Views vs. Recorded Evidence
- **Direct text reads (complete, one `view` per turn):** `shared-read-list.json` and all 13 named files in `b216-662575376b65-blind` (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`–`04.txt`, `03-retained.diff`, `04-declarations.json` in 200-line ranges, `05-selected-families.xml`, `17-since-prior.diff`, `17-since-initial-review.diff`, `18-preselection-controls.json`, `22-source-and-meaning-repair.json`).
- **Fresh R4 render image views (`b216-662575376b65-render`, 51 PNGs total + `results.json`):** Visually inspected **6 PNGs** covering all 6 articles changed since R2 across desktop, mobile, and mobile right-edge table views — all crisp, legible, with zero clipping or overflow:
  - `desktop-02.png` (`kanji/欣.md`)
  - `mobile-06-table-00.png` (`kanji/求.md` mobile right-edge table)
  - `mobile-07-table-00.png` (`kanji/汐.md` mobile right-edge table)
  - `desktop-11.png` (`words/欣求.md`)
  - `desktop-12.png` (`words/欣然.md`)
  - `mobile-13.png` (`words/欽定.md`)
- **Recorded checks read directly (not re-executed):** `08-type-installed.tsv` (5861 words, 66 probes, including `欽定` new hint `First kanji has 金 left of 欠.`), `10-gates.json` (all 0 except `lint: 1`, verified in `gate-lint.txt` as the same 19 expected `phonetic`/retained-reading errors), `11-render-index.json`, `13-package-check.txt` (11467 files), `14-tests.txt` (526 tests OK), `15-links.json` (138 local links, all external HTTP 200), `16-canonical-validator.txt` (0 errors), `19-reciprocity.json` (0 failed directions, 0 required absent).

### Limits
- Read-only review of the immutable R4 packet; no code/tests executed, no live external URLs fetched, and no native Android app rendering or native acceptance claimed (preview PNGs are Python-Markdown local renders).
- Only the 6 changed-article PNGs listed above were freshly visually inspected in R4; the remaining 45 PNGs in `b216-662575376b65-render` were not opened individually in R4.