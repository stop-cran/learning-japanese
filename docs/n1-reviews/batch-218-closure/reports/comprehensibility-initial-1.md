B218 learner-readability blind review — candidate `dd2edee8e82a00f501643b0902b3d55e0474e0a4` (parent `acf0e92b7597125d4f692cd39adf40eaf81367c5`, `contentVersion 959323af2eeaec96`).

Overall verdict: **NEEDS FIX** (2 actionable defects: 1 Medium in `kanji/渚.md`, 1 Low in `kanji/熙.md`; all 4 new word articles, 2 new kanji articles, and all 5 retained edits are CLEAN).

### Per-path verdicts (Comprehension / Scoped coverage)

| Path | Scope | Comprehension | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/渚.md` | New (full) | NEEDS FIX | CLEAN |
| `kanji/渥.md` | New (full) | CLEAN | CLEAN |
| `kanji/澪.md` | New (full) | CLEAN | CLEAN |
| `kanji/熙.md` | New (full) | NEEDS FIX | CLEAN |
| `words/渚畔.md` | New (full) | CLEAN | CLEAN |
| `words/優渥.md` | New (full) | CLEAN | CLEAN |
| `words/澪つくし.md` | New (full) | CLEAN | CLEAN |
| `words/康熙字典.md` | New (full) | CLEAN | CLEAN |
| `kanji/優.md` | Retained edit + direct interactions | CLEAN | CLEAN |
| `kanji/典.md` | Retained edit + direct interactions | CLEAN | CLEAN |
| `kanji/字.md` | Retained edit + direct interactions | CLEAN | CLEAN |
| `kanji/康.md` | Retained edit + direct interactions | CLEAN | CLEAN |
| `kanji/畔.md` | Retained edit + direct interactions | CLEAN | CLEAN |

### Actionable defects

1. **Practiced vs. reference reading contradiction in `kanji/渚.md`**
   - **Severity:** Medium
   - **Location:** `kanji/渚.md`, Readings table (`なぎさ` row) and Common words section (`渚 (なぎさ)` and `渚畔 (しょはん)` bullets), interacting with frontmatter `quizOnyomi: [ショ]` / `quizKunyomi: []`.
   - **Evidence:** Only `ショ` is quizzed (`quizOnyomi: [ショ]`, `quizKunyomi: []`), while `なぎさ` is unquizzed reference material (`Type: kun, recognition`). However, Meaning and origin opens with `渚 (なぎさ)`, the Readings table does not explain that `recognition` means unquizzed, and Common words calls `渚 (なぎさ)` "the useful reading to know when the character stands alone" while calling the quizzed word `[渚畔](../words/渚畔.md) (しょはん)` "a literary compound **for recognition** rather than everyday conversation."
   - **Impact:** Reusing "recognition" for the quizzed on-reading compound while highlighting `なぎさ` as "the useful reading to know" blurs what is practiced versus reference material; an English-speaking learner can reasonably expect `なぎさ` to be tested or assume `ショ` is not quizzed.
   - **Fix:** Add one sentence under the Readings table stating that practice quizzes `ショ` (in `渚畔`) while `なぎさ` is included for reference/recognition, and reword the `渚畔` bullet in Common words so it contrasts literary reading use with everyday conversation without reusing the label "for recognition" (e.g., "a literary compound to know when reading older prose rather than for everyday conversation").
   - **Confidence:** High

2. **Internal snapshot jargon exposed to learners in `kanji/熙.md`**
   - **Severity:** Low
   - **Location:** `kanji/熙.md`, Readings table, `かわ.く` row (`Typical words` column).
   - **Evidence:** The cell reads `“To dry” in the frozen inventory. *Jitsū* discusses this as an old interpretation, not the everyday spelling of [乾く](../words/乾く.md).`
   - **Impact:** "the frozen inventory" is internal project/snapshot terminology; an English-speaking learner reading the card does not know what inventory it refers to, especially since the `たのし.む` row in the same table names `KANJIDIC2` directly.
   - **Fix:** Replace `in the frozen inventory` with `in KANJIDIC2` (or `in KANJIDIC2's reading list`).
   - **Confidence:** High

### Optional preferences (non-blocking)

- **`kanji/渥.md` (`Readings` table):** Consider adding a brief line under the table clarifying that only `アク` is practiced while `あつ.い` (`recognition`) and `うるお.う` (`source-only`) are reference-only, and replacing the dictionary jargon `headed by Kanjipedia` with `listed in Kanjipedia` (same phrase appears in `kanji/熙.md` `ひか.る` row).
- **`kanji/澪.md` (`Readings` table):** Consider noting explicitly that `レイ` (`on, recognition`) is reference-only and only `みお` is quizzed (though "the channel in this lesson is みお" in Notes already points the learner in the right direction).
- **`words/澪つくし.md`:** Register is clearly framed as traditional/historical/emblematic; optionally mention that dictionaries also tag it as poetic/literary.
- **`kanji/字.md` (direct interaction with retained prose):** The inherited intro line above Readings says `This table focuses on everyday ジ words`, while the newly added `康熙字典` is a historical dictionary title; harmless for comprehension, optional to soften if touched later.
- **`kanji/康.md` (direct interaction with retained prose):** The inherited line below Readings says `in the selected word` (singular), which now sits under two linked words (`健康` and `康熙字典`); harmless for comprehension, optional to pluralize if touched later.

### Verification performed & explicit limits

- **Directly read in full (serial direct tool calls):** `shared-read-list.json` and all 8 common files in `b218-dd2edee8e82a-blind` (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json` in ranges 1–250, 251–500, 501–735, and `05-selected-families.xml`), plus `b218-dd2edee8e82a-render/results.json` (lines 1–450).
- **Directly inspected rendered captures:** 7 screenshots in `b218-dd2edee8e82a-render` covering desktop, mobile, and mobile far-edge tables: `desktop-07.png` (`kanji/熙.md`), `mobile-07-table-00.png` (`kanji/熙.md` far-edge table), `desktop-09.png` (`words/優渥.md`), `mobile-12.png` (`words/澪つくし.md`), `mobile-01-table-00.png` (`kanji/典.md` far-edge table), `desktop-10.png` (`words/康熙字典.md`), and `mobile-04-table-00.png` (`kanji/渚.md` far-edge table). All inspected captures rendered cleanly with readable typography, intact tables, and no right-edge clipping.
- **Accepted as recorded / not directly checked:** Remaining screenshots in `b218-dd2edee8e82a-render` (accepted via `results.json` dimensions/table metadata), external publisher/source URLs (Kotobank, Kanjipedia, NDL, Diet API, Osaka City, Tokyo Metropolitan Library, CODH — accepted as recorded in `04-declarations.json`), and actual Android device rendering, font rendering, or SRS scheduling behavior (out of scope for local HTML captures).