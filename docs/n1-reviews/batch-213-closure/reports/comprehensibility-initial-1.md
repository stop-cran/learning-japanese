Independent blind comprehensibility & scoped-coverage review — B213 N1 learner cards
Candidate: `e8ef61db9e5d027599904ebd242a1c5fa5e79aa9` | Parent: `e6cb20c88e65f8cbd538fbaeb01b2650e186e90e` | contentVersion: `a98acda10f2e0e45`
Model: `gemini-4-neon` (Gemini 4 Neon)

### Per-Article Verdicts (Comprehensibility vs. Scoped Coverage)

| Article | Scope | Comprehensibility | Scoped Coverage |
|---|---|---|---|
| `kanji/暉.md` | Full (new) | NEEDS FIX (Minor) | CLEAN |
| `kanji/暢.md` | Full (new) | NEEDS FIX (Minor) | CLEAN |
| `kanji/曙.md` | Full (new) | NEEDS FIX (Minor) | CLEAN |
| `kanji/朋.md` | Full (new) | NEEDS FIX (Minor) | CLEAN |
| `kanji/朔.md` | Full (new) | NEEDS FIX (Minor) | CLEAN |
| `words/夕暉.md` | Full (new) | NEEDS FIX (Moderate) | CLEAN |
| `words/流暢.md` | Full (new) | CLEAN | CLEAN |
| `words/曙.md` | Full (new) | CLEAN | CLEAN |
| `words/朔望.md` | Full (new) | CLEAN | CLEAN |
| `kanji/友.md` | Retained diff/interaction | NEEDS FIX (Moderate) | CLEAN |
| `kanji/夕.md` | Retained diff/interaction | NEEDS FIX (Minor) | CLEAN |
| `kanji/望.md` | Retained diff/interaction | NEEDS FIX (Moderate) | CLEAN |
| `kanji/流.md` | Retained diff/interaction | NEEDS FIX (Moderate) | CLEAN |
| `words/友.md` | Retained diff/interaction | CLEAN | CLEAN |
| `words/暁.md` | Retained diff/interaction | CLEAN | CLEAN |

### Actionable Findings

1. **`words/夕暉.md` (Lines 18–19) — Moderate | Confidence: High**
   - **Issue:** The headword and quizzed reading is `夕暉 (せっき)` (`typing_hint: 夕＋日へん・小さいっ`), and `08-type-installed.tsv` grades `せきき` as `Wrong`. However, the card has **zero** example sentences showing `夕暉` read as `せっき`. Its only bullet containing `夕暉` (L18) is metalinguistic (`『太平記』に出てくる「夕暉」は…`) and gives the kana reading `せきき` (glossed in romanization as `*sekiki*`), while L19 uses `夕日` instead of `夕暉`.
   - **Learning impact:** Learners reading `## Meaning` first encounter `「夕暉」` paired with `「せきき」`, directly conflicting with the heading `せっき` and risking wrong quiz recall before they reach `How the kanji combine` / `Distinctive meaning`.
   - **Evidence:** `words/夕暉.md` L1–3, L7, L18–19, L23, L31; `08-type-installed.tsv` row 3 (`夕暉 / せきき -> Wrong`); `mobile-10.png`, `desktop-10.png`.
   - **Remedy:** Include a clearly labeled literary/rare example sentence that models `夕暉` with the headword reading `せっき` as the first bullet, and keep the historical *Taiheiki* `せきき` note in `Distinctive meaning` (or clearly secondary to a `せっき` example).

2. **`kanji/友.md` (L29), `kanji/望.md` (L32), `kanji/流.md` (L35) — Moderate | Confidence: High**
   - **Issue:** In all three retained kanji cards, the **sole** reciprocal link to the newly paired word (`[友](../words/友.md)`, `[朔望](../words/朔望.md)`, `[流暢](../words/流暢.md)`) is placed mid/end-cell inside the 3-column `Readings` table, which overflows horizontally on 390px mobile viewports and clips those links completely off-screen.
   - **Learning impact:**
     - `kanji/友.md` (`mobile-00.png` vs `mobile-00-table-00.png`): `[友](../words/友.md)` is completely hidden off the right edge; only `友達 ともだち` and `みともだち` are visible initially.
     - `kanji/望.md` (`mobile-07.png` vs `mobile-07-table-00.png`): `[朔望](../words/朔望.md) さくぼう` and the critical clarification `In the latter, 望 means the full moon.` are completely hidden off-screen; only broken fragments (`— new and fu`, `the full moor`) show.
     - `kanji/流.md` (`mobile-08.png` vs `mobile-08-table-00.png`): `[流暢](../words/流暢.md)` and its gloss `fluent in speech` are completely hidden off-screen (`交流 こう`, `りゅうち` only), even though `漂流` and `潮流` appear as cleanly wrapping bullets in `Common words`.
   - **Evidence:** `03-retained.diff`; `mobile-00.png`, `mobile-00-table-00.png`, `mobile-07.png`, `mobile-07-table-00.png`, `mobile-08.png`, `mobile-08-table-00.png` (contrast `desktop-07.png` where desktop fits).
   - **Remedy:** Surface each reciprocal link in a wrapping prose/list section (`Common words` for `流暢` [ichi1] and `友`; `Common words` or `Notes` for `朔望` with the `望 = full moon` note) and keep `Readings` table cells concise.

3. **`kanji/夕.md` (L31) — Minor | Confidence: High**
   - **Issue:** While `[夕暉](../words/夕暉.md) せっき` starts at the left of column 3 and is visible on 390px (`mobile-01.png`), the `(rare)` register cue and the sound-change explanation `夕 supplies せっ here.` (promised by L26's intro sentence) are clipped off the right edge (`mobile-01-table-00.png`).
   - **Learning impact:** Narrow-screen readers see `夕暉 せっき` without its `(rare)` warning or the `せっ` explanation unless they notice and scroll the table.
   - **Evidence:** `03-retained.diff` (`kanji/夕.md` L26, L31); `mobile-01.png`, `mobile-01-table-00.png`.
   - **Remedy:** Move `夕 supplies せっ here.` into the prose intro/note outside the table and shorten the cell gloss (`sunset rays (rare)`).

4. **`kanji/暉.md` (L28–29), `kanji/暢.md` (L28–29), `kanji/曙.md` (L28–29), `kanji/朋.md` (L28–29), `kanji/朔.md` (L28–29) — Minor | Confidence: High**
   - **Issue:** All five new kanji cards pack multi-sentence prose explanations and secondary links into column 3 (`Typical words`) of the `Readings` table alongside `kun/on, source-only (for recognition)` in column 2. On 390px mobile, the table overflows horizontally and clips:
     - `kanji/暉.md` (`mobile-02.png` / `mobile-02-table-00.png`): `かが.やく` vs `暉く` okurigana warning and sole `[輝く](../words/輝く.md)` link.
     - `kanji/暢.md` (`mobile-03.png` / `mobile-03-table-00.png`): `りゅうちょう` reading (cut mid-kana), `のび.る` vs `暢びる` kana note, and sole `[伸びる](../words/伸びる.md)` link.
     - `kanji/曙.md` (`mobile-04.png` / `mobile-04-table-00.png`): `曙光` figurative gloss, `[光](光.md)` link, and `no kana ending` note.
     - `kanji/朋.md` (`mobile-05.png` / `mobile-05-table-00.png`): warning that `ほう` is not the standalone *Analects* reading and `とも` alternate-spelling explanation.
     - `kanji/朔.md` (`mobile-06.png` / `mobile-06-table-00.png`): `ついたち` rare-spelling warning, sole `[一日](../words/一日.md)` link, and `いちにち` distinction.
     *(Severity is Minor rather than Moderate because each card's primary reciprocal word link also appears in `Meaning and origin` and `Common words`, which wrap cleanly at 390px.)*
   - **Remedy:** Keep `Typical words` cells to compact `word reading — short gloss` entries and move multi-sentence okurigana/register/comparison notes and secondary links into a short paragraph directly under the table or in `Notes`.

### Shared-Sample & Beginner-Facing Highlights (Clean Areas)
- **`words/流暢.md`, `words/曙.md`, `words/朔望.md`, `words/友.md`, `words/暁.md`:** All render cleanly on 390px with clear distinctions. `流暢` cleanly teaches `な/に`, `流ちょう` vs `流暢` (`漢字二字`), and `ぺらぺら`/`さわやか` contrasts. `曙` and `暁` clearly explain the asymmetric overlap (`typing_alternatives: [暁]` on `曙`, `成功の暁には` exclusive to `暁`). `友` clearly explains `朋` (*Analects*) and `一字・又`. `朔望` gives an especially clear beginner-facing lunar timing explanation (29.5 days = new moon to next new moon; traditional day 1 = day containing new moon; 15th night = around full moon; modern calendar dates need not match).

### Optional Refinements (Non-Blocking)
- `words/夕暉.md` L7/L23: `typing_hint: 夕＋日へん・小さいっ` works well for N1, and L23 explains "日 on the left" and `せっ`, though explicitly mentioning `日へん` and small `っ` in prose would make the cue even clearer to beginners.
- `words/夕暉.md` L18 vs L31: Use consistent kana (`せきき`) rather than switching to romanization `*sekiki*` in L18.

### Files & Images Directly Inspected
- **Text/JSON/XML (in place via `view`):** `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `11-render-index.json`, `08-type-installed.tsv`, `15-links.json`.
- **Rendered PNGs (in `b213-e8ef61db9e5d-render`, 27 images total):**
  - Desktop (3): `desktop-02.png`, `desktop-07.png`, `desktop-10.png`.
  - Mobile 390px (15): `mobile-00.png` through `mobile-14.png` (all 15 articles).
  - Mobile right-edge table crops (9): `mobile-00-table-00.png` through `mobile-08-table-00.png` (all 9 kanji tables).

### Limits
- Visual inspection used local Python-Markdown/Edge HTML previews (1280px / 390px CSS px); these previews are not native Android/device acceptance (actual native table wrapping or scroll affordances may differ).
- Did not inspect `desktop-00/01/03/04/05/06/08/09/11/12/13/14.png` individually because desktop had zero right-edge table overflows in `11-render-index.json` and spot-checks (`desktop-02/07/10.png`) confirmed clean wide-screen layout.
- External dictionary URLs were not fetched live (relying on `05-selected-families.xml`, `04-declarations.json`, and `15-links.json`).