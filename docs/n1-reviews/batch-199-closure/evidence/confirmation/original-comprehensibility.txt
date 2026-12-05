# Blind B199 Comprehensibility & Scoped-Coverage Review

## Snapshot
- **Candidate:** signed local UNPUBLISHED `a889f372d60b56792c7d8e768c6448e7d799aaf5`
- **Accepted base:** `8be6fc0e22dc1a0eea45ad2467f9b73316adb79b`
- **contentVersion:** `976b93ede9c97c83`
- **Render provenance & binding:** `b199-render-author-final` and `b199-scroll-author-final` captures were rendered from `d8e321350e32b0bd` via GitHub Markdown API (`mode=gfm`) plus local responsive CSS in Playwright headless Microsoft Edge (`1280x900` desktop, `390x844` mobile). `b199-mechanical-a889f372d60b\author-to-candidate-diff-01.txt` confirms that between `d8e321350e32b0bd` and `a889f372d60b56792c7d8e768c6448e7d799aaf5` only 7 non-rendered `quiz_exclusions` front-matter lines changed (`words/丘陵.md`, `words/優雅.md`, `words/悪霊.md`, `words/陳列.md`, `words/陶器.md`, `words/雌.md`, `words/雌雄.md`), leaving all 38 rendered Markdown body inputs byte-identical. These are not freshly rerun candidate captures and do not constitute native Android/phone/native-font/touch acceptance.

## Scope
- **Observable model identity:** Declared runtime model in system metadata is `Gemini 4 Neon` (`gemini-4-neon`); self-reported/declared only, not independent telemetry proof.
- **Packet & mechanical text inspected (serially, 1 tool call per turn):**
  - `b199-packet-a889f372d60b`: `snapshot.txt`, `inventory.json` (complete), `rubric-01.txt`, `format-01.txt`, `common-01.txt`–`common-04.txt` (all 25 complete new articles: 10 kanji `陣 陪 陳 陵 陶 隆 隷 雅 雌 霊`, 15 words `陣地 陪審 陳列 丘陵 陵 陶器 隆盛 奴隷 優雅 雌 雌花 雌雄 幽霊 悪霊 御霊`), `changed-01.txt`–`changed-02.txt` (all 13 retained diffs), `reused-01.txt`–`reused-03.txt` (all 13 complete retained kanji articles: `丘 優 列 器 地 奴 審 幽 御 悪 盛 花 雄`).
  - `b199-mechanical-a889f372d60b`: `snapshot.txt`, `inventory.json` (lines 1–200), `author-to-candidate-diff-01.txt` (complete), `b199-readability-976b93ede9c97c83-01.txt` (lines 1–120).
  - Capture inventories: `b199-preview\inventory.json` (complete), `b199-render-author-final\results.json` (lines 1–200), `b199-scroll-author-final\results.json` (lines 1–250).
- **Rendered PNGs actually viewed (63 total, serially 1 per turn):**
  - All 10 new kanji (`12` 陣, `13` 陪, `14` 陳, `15` 陵, `16` 陶, `17` 隆, `18` 隷, `20` 雅, `21` 雌, `22` 霊): `desktop-XX.png`, `mobile-XX.png`, and `mobile-XX-right.png` (30 PNGs).
  - All 15 new words (`23` 丘陵, `24` 優雅, `25` 奴隷, `26` 幽霊, `27` 御霊, `28` 悪霊, `29` 陣地, `30` 陪審, `31` 陳列, `32` 陵, `33` 陶器, `34` 隆盛, `35` 雌, `36` 雌花, `37` 雌雄): `desktop-XX.png` and `mobile-XX.png` (30 PNGs).
  - Retained spot-checks: `desktop-03.png` (`kanji/器.md`), `desktop-06.png` (`kanji/審.md`), `desktop-08.png` (`kanji/御.md`) (3 PNGs).
  - Uninspected captures: remaining retained desktop/mobile/right-edge PNGs (`00–02`, `04–05`, `07`, `09–11`, `19`; mobile/right-edge for `03`, `06`, `08`).

## Verdicts
*(CLEAN = no actionable defect established within inspected scope, not exhaustive correctness.)*

| Article / Group | Comprehensibility | Scoped Coverage |
|---|---|---|
| All 10 new kanji (`kanji/陣.md`, `陪.md`, `陳.md`, `陵.md`, `陶.md`, `隆.md`, `隷.md`, `雅.md`, `雌.md`, `霊.md`) | **CLEAN** | **CLEAN** |
| All 15 new words (`words/陣地.md`, `陪審.md`, `陳列.md`, `丘陵.md`, `陵.md`, `陶器.md`, `隆盛.md`, `奴隷.md`, `優雅.md`, `雌.md`, `雌花.md`, `雌雄.md`, `幽霊.md`, `悪霊.md`, `御霊.md`) | **CLEAN** | **CLEAN** |
| 10 retained kanji (`kanji/丘.md`, `優.md`, `列.md`, `地.md`, `奴.md`, `幽.md`, `悪.md`, `盛.md`, `花.md`, `雄.md`) | **CLEAN** | **CLEAN** |
| `kanji/御.md` (retained) | **NEEDS FIX** | **NEEDS FIX** |
| `kanji/審.md` (retained) | **NEEDS FIX** | **CLEAN** |
| `kanji/器.md` (retained) | **NEEDS FIX** | **CLEAN** |

**Visual presentation summary (new articles):** All 60 new-article captures (`desktop`, `mobile`, and new-kanji `mobile-right`) are legible at captured resolution with proper heading/list/table hierarchy, clean label/reading/gloss column alignment, and full narrow-screen horizontal reachability of every new-kanji table's right edge.

## Findings

### F1 — `kanji/御.md`: Newly added `御霊 みたま` leaves `み-` unallocated and outside `## Readings`
- **Severity:** Minor
- **Facet:** Comprehensibility; Scoped coverage
- **Location:** `kanji/御.md:33-42` (`## Readings` table/note and `## Common words`)
- **Claim & learning impact:** B199 adds `- [御霊](../words/御霊.md) みたま — revered spirit` to `## Common words` (line 42). Immediately above, `## Readings` lists only `お-`, `おん-`, and `ゴ`, and the summary line (line 35) states: `Metadata also preserves ギョ and み-. Prefix readings are learned with their words; 御曹司 illustrates おん-, not ゴ or お-.` Unlike `おん-` (which has a table row explaining `御 supplies おん` for `御曹司`), `み-` is still treated as an unillustrated metadata-only reading, and the learner on `kanji/御.md` is never told how `御霊` splits into `御` (`み`) + `霊` (`たま`).
- **Remedy:** Add a `み-` row (`kun prefix`) to the `## Readings` table citing `[御霊](../words/御霊.md) みたま — revered spirit; 御 supplies み`, and update the line below the table so it reflects that `み-` is now illustrated (e.g., `Metadata also preserves ギョ. Prefix readings are learned with their words; 御曹司 illustrates おん- and 御霊 illustrates み-.`).
- **Evidence:** `changed-01.txt` (`kanji/御.md`), `reused-02.txt` (`kanji/御.md`), and visual inspection of `desktop-08.png`.
- **Confidence:** High.

### F2 — `kanji/審.md`: `## Notes` still refers to singular "the common word" and omits `陪` from newly added `陪審`
- **Severity:** Minor
- **Facet:** Comprehensibility
- **Location:** `kanji/審.md:49-54` (`## Common words` and `## Notes` bullet 1)
- **Claim & learning impact:** B199 adds `- [陪審](../words/陪審.md) ばいしん — jury` to `## Common words` (line 50), creating a two-word list (`審判`, `陪審`). Immediately below, the first bullet of `## Notes` (line 54) still reads: `- The other kanji in the common word is [判](判.md), "judge; seal," in 審判.` This directly contradicts the two-item list above it and omits `[陪](陪.md)` ("accompany; assist") in `陪審`.
- **Remedy:** Update line 54 to plural and include `陪` (e.g., `- The other kanji in the common words are [判](判.md), "judge; seal," in 審判 and [陪](陪.md), "accompany; assist," in 陪審.`).
- **Evidence:** `changed-01.txt` (`kanji/審.md`), `reused-02.txt` (`kanji/審.md`), and visual inspection of `desktop-06.png`.
- **Confidence:** High.

### F3 — `kanji/器.md`: `## Notes` companion-kanji inventory omits `陶` from newly added `陶器`
- **Severity:** Minor
- **Facet:** Comprehensibility
- **Location:** `kanji/器.md:49-54` (`## Common words` and `## Notes` bullet 1)
- **Claim & learning impact:** B199 adds `- [陶器](../words/陶器.md) とうき — pottery; earthenware` to `## Common words` (line 50). The first bullet of `## Notes` immediately below (line 54) enumerates `"The other kanji in the common words are ..."` and lists every companion kanji from the first eight words (including `[漆](漆.md)` from `漆器`), but omits `[陶](陶.md)` from `陶器`, leaving the exhaustive list stale.
- **Remedy:** Append `[陶](陶.md), "pottery; nurture,"` to the companion-kanji list in line 54.
- **Evidence:** `changed-01.txt` (`kanji/器.md`), `reused-01.txt` (`kanji/器.md`), and visual inspection of `desktop-03.png`.
- **Confidence:** High.

## Optional (Non-Blocking Polish)
- `kanji/陳.md` (`## Readings`, `ひ.ねる` row): mentions `"intransitive ichidan verb"` and `"transitive godan"`; briefly glossing `ichidan`/`godan` (e.g., ru-verb / u-verb) would help learners unfamiliar with those labels, though acceptable for an N1 card.
- `kanji/陶.md` (`## Meaning and origin` mnemonic): mentions `缶` without an inline gloss ("earthen jar; can").
- `kanji/奴.md` (`## Readings`, `ド` row): plain-text `奴隷 (どれい)` could link to `[奴隷](../words/奴隷.md)` now that the word article exists (it is already linked in `## Common words`).
- `kanji/審.md` (`## Meaning and origin`): pre-existing unchanged filler `"in order to"` triggers the mechanical readability check (`b199-readability-976b93ede9c97c83-01.txt`); not a B199 regression, but easy to trim if editing `kanji/審.md` for F2.

## Limits
- **Unassigned facets not certified:** Dictionary/etymological truth, quiz mechanics/safety (`reading_options`, `quiz_exclusions`, distractors), manifest integration, legacy lint, native Android/device/native-font/touch rendering, and linguistic naturalness beyond static English learner comprehensibility.
- **Visual coverage limits:** Captures come from `d8e321350e32b0bd` in headless Edge + GFM API (verified body-identical to `a889f372d60b56792c7d8e768c6448e7d799aaf5`). Only 3 retained desktop captures (`器`, `審`, `御`) were viewed alongside all 60 new-article captures.
- **Considered-but-declined items:**
  - `words/御霊.md` (`御魂` without repeated kana): declined because `みたま` is already the headword in the same sentence.
  - `kanji/盛.md` (`## Notes` bullet 1): declined because it explicitly scopes itself to `盛る, 盛り and 盛ん` (okurigana-only words), not all `Common words`, and `隆盛` is already covered in `## Readings`.
  - `kanji/審.md` (`## Readings` prose `"the reading with a linked word article"`): declined as non-misleading phrasing.
  - Source-only/rare readings (`陳` `ひ.ねる`, `陵` `みささぎ`, `雌` `めす/め-/シ`, `霊` `たま/レイ/リョウ`, `陶器` `すえき`): declined; all are clearly framed as documented recognition vs. chosen practice without calling real readings invalid.