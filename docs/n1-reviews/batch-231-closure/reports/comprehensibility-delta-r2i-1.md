Snapshot: 66dbf38032243b78a957c48139b55d7a954eae13
Model: Gemini 4 Neon (gemini-4-neon)
Facet: Comprehensibility and scoped coverage (B231 R2i delta recheck vs R1 `a870776226caada6fad347052cb1a1ea1fd79057`)

## 1. Reconciliation of R1 Items

1. **`words/萌芽.md` — Example 2 kana omitted particle `が` (R1 Medium actionable finding): RESOLVED.**
   - R2i reads: `この時代には、すでに民主主義の萌芽が見られる。 (このじだいには、すでにみんしゅしゅぎのほうががみられる。) — The first signs of democracy can already be seen in this period.`
   - Verified in `02-articles-05.txt`, `08-article-delta.diff`, `desktop-14.png`, and `mobile-14.png`.
2. **`words/萌芽.md` — Link `[邦画](邦画.md)` and add a spelling-exercise reminder (R1 optional): OPTIONAL (applied / resolved).**
   - R2i Distinctive meaning now links `[邦画](邦画.md)` and ends with `In the spelling exercise, write 萌芽: 萌, with 明 under 艹, then 芽.` Verified in `02-articles-05.txt`, `08-article-delta.diff`, `desktop-14.png`, and `mobile-14.png`.
3. **`words/蓮.md` — Link `[斜](斜.md)` (R1 optional): OPTIONAL (applied / resolved).**
   - R2i Distinctive meaning now links `[斜](斜.md)`. Verified in `02-articles-07.txt`, `08-article-delta.diff`, `desktop-17.png`, and `mobile-17.png`.

## 2. Review of All R1 → R2i Changed Passages and Rendering

- **`words/萌芽.md`**:
  - Example 1 updated to `春になると、木々が萌芽する。 (はるになると、きぎがほうがする。) — In spring, the trees put out new shoots.` Clear, natural, accurate kana and translation; directly illustrates the `萌芽する` する-verb usage introduced in the preceding sentence.
  - Example 2 kana fix, `[邦画](邦画.md)` link, and spelling-exercise sentence all render cleanly on desktop (`desktop-14.png`) and mobile (`mobile-14.png`) with no regressions.
- **`kanji/萌.md`**:
  - Notes sentence updated to `Kanjipedia lists four readings that KANJIDIC2 does not: ボウ, めぐ.む, も.やし and たみ.` Accurate against `06-publisher-evidence.json` and `revision-sources.json` and clearly separated from the taught reading (`ホウ`). Renders cleanly in `desktop-05.png` (and table right edge in `mobile-05-table-00.png`).
- **`kanji/葵.md`**:
  - Notes adds `字通 quotes an old Japanese character dictionary, 名義抄, that glosses 葵 itself as ワサヒ as well as アフヒ; that is a historical gloss, not a reading this card teaches.` Clear learner-facing explanation that avoids confusing a historical dictionary gloss with a modern single-kanji reading, while keeping the whole-word `山葵` (`わさび`) explanation intact. Renders cleanly in `desktop-07.png` (and table right edge in `mobile-07-table-00.png`).
- **`kanji/萩.md`, `kanji/蒼.md`, `kanji/蓮.md`**:
  - Metadata lines add JMdict entries `2520180` (`秋の七草`), `1265100` (`古びる`), and `1625090` (`芙蓉`) respectively. All verified in `jmdict-entries.xml`; clean in `desktop-06.png`, `desktop-08.png`, `desktop-09.png`, and mobile table captures `mobile-06/08/09-table-00.png`.
- **`kanji/秋.md`**:
  - Adds `Metadata: Additional word pair: [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project), continuation snapshot 2026-12-01, entry 2846113.` before `Dictionary data:`, matching `kanji/白.md`. Renders cleanly in `desktop-02.png`, `mobile-02.png`, and `mobile-02-table-00.png`.
- **`kanji/白.md`**:
  - Common-word bullet for `[青白い](../words/青白い.md)` now uses ` — ` consistently with the other bullets. Renders cleanly in `desktop-01.png`, `mobile-01.png`, and `mobile-01-table-00.png`.
- **Unchanged scopes (10 byte-identical to R1 per `09-revision-bindings.json`)**:
  - `kanji/山.md`, `kanji/芽.md`, `kanji/華.md`, `words/芙蓉.md`, `words/萌える.md`, `words/秋萩.md`, `words/葵.md`, `words/山葵.md`, `words/蒼白.md`, `words/蓮華.md`. No front matter, quiz declaration, exclusion, typing hint, or reading selection changed (`04-declarations.json`, `09-revision-bindings.json`).

## 3. Per-Path Verdicts (All 19 Paths)

| # | Path | Scope | Comprehensibility | Scoped Coverage |
|---|---|---|---|---|
| 1 | `kanji/山.md` | Retained (unchanged from R1) | CLEAN | CLEAN |
| 2 | `kanji/白.md` | Retained (changed in R2i) | CLEAN | CLEAN |
| 3 | `kanji/秋.md` | Retained (changed in R2i) | CLEAN | CLEAN |
| 4 | `kanji/芽.md` | Retained (unchanged from R1) | CLEAN | CLEAN |
| 5 | `kanji/華.md` | Retained (unchanged from R1) | CLEAN | CLEAN |
| 6 | `kanji/萌.md` | New (changed in R2i) | CLEAN | CLEAN |
| 7 | `kanji/萩.md` | New (changed in R2i) | CLEAN | CLEAN |
| 8 | `kanji/葵.md` | New (changed in R2i) | CLEAN | CLEAN |
| 9 | `kanji/蒼.md` | New (changed in R2i) | CLEAN | CLEAN |
| 10 | `kanji/蓮.md` | New (changed in R2i) | CLEAN | CLEAN |
| 11 | `words/山葵.md` | New (unchanged from R1) | CLEAN | CLEAN |
| 12 | `words/秋萩.md` | New (unchanged from R1) | CLEAN | CLEAN |
| 13 | `words/芙蓉.md` | Retained (unchanged from R1) | CLEAN | CLEAN |
| 14 | `words/萌える.md` | New (unchanged from R1) | CLEAN | CLEAN |
| 15 | `words/萌芽.md` | New (changed in R2i) | CLEAN | CLEAN |
| 16 | `words/葵.md` | New (unchanged from R1) | CLEAN | CLEAN |
| 17 | `words/蒼白.md` | New (unchanged from R1) | CLEAN | CLEAN |
| 18 | `words/蓮.md` | New (changed in R2i) | CLEAN | CLEAN |
| 19 | `words/蓮華.md` | New (unchanged from R1) | CLEAN | CLEAN |

## 4. New Actionable Findings

None.

## 5. Optional Suggestions

None.

## 6. Exact Material Read and Limits

All files under `<writer-files>\`, read in order, one direct `view` per response:

- **Blind packet (`b231-66dbf3803224-blind\`)**:
  - `shared-read-list.json` (full)
  - `01-snapshot.json` (full)
  - `02-articles-01.txt` through `02-articles-07.txt` (each full)
  - `03-retained.diff` (full)
  - `04-declarations.json` (full)
  - `05-relevant-families-01.xml` through `05-relevant-families-03.xml` (each full)
  - `06-publisher-evidence.json` (full: lines 1–450, 451–900, 901–EOF)
  - `06c-integration.json` (full)
  - `08-article-delta.diff` (full)
  - `09-revision-bindings.json` (full)
- **Delta evidence (`b231-66dbf3803224-delta-evidence\`)**:
  - `revision-sources.json` (full)
  - `jmdict-entries.xml` (full)
- **Render packet (`b231-66dbf3803224-render\`)**:
  - `results.json` (full: lines 1–400, 401–850, 851–EOF)
  - Desktop images directly visually inspected (9/9): `desktop-01.png`, `desktop-02.png`, `desktop-05.png`, `desktop-06.png`, `desktop-07.png`, `desktop-08.png`, `desktop-09.png`, `desktop-14.png`, `desktop-17.png`.
  - Mobile full-page images directly visually inspected (4/9): `mobile-01.png`, `mobile-02.png`, `mobile-14.png`, `mobile-17.png`.
  - Mobile table right-edge images directly visually inspected (7/7): `mobile-01-table-00.png`, `mobile-02-table-00.png`, `mobile-05-table-00.png`, `mobile-06-table-00.png`, `mobile-07-table-00.png`, `mobile-08-table-00.png`, `mobile-09-table-00.png`.

**Limits**:
- `mobile-05.png`, `mobile-06.png`, `mobile-07.png`, `mobile-08.png`, and `mobile-09.png` were requested via `view`, but the runtime omitted their image pixels due to its 10-image context cap (`You've reached the maximum number of images you can view (10)`). For those 5 kanji articles (`萌`, `萩`, `葵`, `蒼`, `蓮`), all R1→R2i changes were 1-sentence prose edits in Notes/Metadata (no structural or table changes), and were directly verified in `desktop-05.png`–`desktop-09.png`, `mobile-05-table-00.png`–`mobile-09-table-00.png`, `results.json`, and `08-article-delta.diff`.
- Render captures are local Playwright/Edge renders, not Android WebView renders.
- Review was strictly read-only (no Git, commands, tests, edits, other agents, or other reviewers' reports).