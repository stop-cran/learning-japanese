Independent blind comprehensibility & scoped-coverage revision review — B213 N1 learner cards (R4)
Candidate: `e29d14d523cbbde8f6595f49473e4020bd0ee887` | Sole public parent: `e6cb20c88e65f8cbd538fbaeb01b2650e186e90e` | contentVersion: `4b430f00826cd690`
Packet inventory SHA256: `c68de782b8b4498f8155f687575ac75829652210c549280b69d0d4891d2285b5`
Model: `gemini-4-neon` (Gemini 4 Neon)

### Per-Article Verdicts (Comprehensibility vs. Scoped Coverage)

| Article | Scope | Comprehensibility | Scoped Coverage |
|---|---|---|---|
| `kanji/暉.md` | Full (new) | CLEAN | CLEAN |
| `kanji/暢.md` | Full (new) | CLEAN | CLEAN |
| `kanji/曙.md` | Full (new) | CLEAN | CLEAN |
| `kanji/朋.md` | Full (new) | CLEAN | CLEAN |
| `kanji/朔.md` | Full (new) | CLEAN | CLEAN |
| `words/夕暉.md` | Full (new) | CLEAN | CLEAN |
| `words/流暢.md` | Full (new) | CLEAN | CLEAN |
| `words/曙.md` | Full (new) | CLEAN | CLEAN |
| `words/朋党.md` | Full (new — added in R3/R4) | CLEAN | CLEAN |
| `words/朔望.md` | Full (new) | CLEAN | CLEAN |
| `kanji/党.md` | Retained diff/interaction | CLEAN | CLEAN |
| `kanji/友.md` | Retained diff/interaction | CLEAN | CLEAN |
| `kanji/夕.md` | Retained diff/interaction | CLEAN | CLEAN |
| `kanji/望.md` | Retained diff/interaction | CLEAN | CLEAN |
| `kanji/流.md` | Retained diff/interaction | CLEAN | CLEAN |
| `words/友.md` | Retained diff/interaction | CLEAN | CLEAN |
| `words/暁.md` | Retained diff/interaction | CLEAN | CLEAN |

### Actionable Findings
None. All 17 article scopes pass comprehensibility and scoped-coverage checks on R4.

### Independent Review of New `words/朋党.md` & Revised `kanji/朋.md` / `kanji/党.md`
- **`words/朋党.md`:** Clear, well-structured, beginner-accessible explanation of `朋党 (ほうとう)` ("faction; clique"). Both example sentences (`官僚たちは朋党を結んだ。`, `朝廷では、二つの朋党が対立していた。`) model the headword with full kana readings and natural historical-court context while `Distinctive meaning` clarifies the concept is not limited to imperial courts. `How the kanji combine` cleanly links `[朋](../kanji/朋.md)` (ほう) and `[党](../kanji/党.md)` (とう), notes the two-月 visual shape, and warns against `ともとう`. `Synonyms and antonyms` crisply contrasts `[派閥](派閥.md)`, `[派](派.md)`, and `[政党](政党.md)`; `08-type-installed.tsv` confirms `派閥` is accepted as `Exact` (matching gloss) so omitting `typing_hint` is appropriate. Visually verified clean on both 390px (`mobile-14.png`) and 1280px (`desktop-14.png`).
- **`kanji/朋.md`:** Updated cleanly to quiz `ホウ` (`quizOnyomi: [ホウ]`, `quizKunyomi: []`) backed by `[朋党](../words/朋党.md)`, with `とも` clearly labeled `kun (recognition)` backed by `[朋](../words/友.md)`. Both reciprocal links wrap cleanly in `Common words`, and the paragraph under `Readings` clearly contrasts `ほう` (in `朋党`), `とも` (in the *Analects* passage), and Kanjipedia's `なかま` (`[仲間](../words/仲間.md)`). Visually verified in `mobile-06.png` and `desktop-06.png`.
- **`kanji/党.md`:** Retained diff cleanly surfaces `[朋党](../words/朋党.md) ほうとう` in `Common words` with the helpful nuance ("a group united by shared interests, not necessarily a political party") and adds JMdict entry `1517120` to `Metadata`. Visually verified in `mobile-00.png`.

### Disposition of Prior R2 Findings
1. **R2 Finding #1 (`words/夕暉.md` — Moderate):** **RESOLVED.** Opening line reiterates `夕暉 (せっき)`; first example now models the headword reading (`Literary description: 夕暉が山を照らす。 (せっきがやまをてらす。)`); historical *Taiheiki* `せきき` reading is moved cleanly to `Distinctive meaning` with consistent kana (`**せっき**` / `**せきき**`) and explicit note that the mountain sentence illustrates the headword rather than quoting *Taiheiki*. Verified in `mobile-11.png` and `desktop-11.png`.
2. **R2 Finding #2 (`kanji/友.md`, `kanji/望.md`, `kanji/流.md` — Moderate):** **RESOLVED.** All three retained kanji cards now surface their reciprocal links (`[友](../words/友.md)`, `[朔望](../words/朔望.md)` with `here 望 is the **full moon**, not a wish`, and `[流暢](../words/流暢.md)` with `here it is the words, not water, that flow`) in `Common words`, fully visible and unclipped on 390px. Verified in `mobile-01.png`, `mobile-08.png`, and `mobile-09.png`.
3. **R2 Finding #3 (`kanji/夕.md` — Minor):** **RESOLVED.** Moved the `[夕暉](../words/夕暉.md) (せっき)` link, `rare literary` register cue, and `せっ` / small `っ` explanation into the wrapping paragraph above the `Readings` table and shortened the table cell to `sunset rays (rare)`. Verified in `mobile-02.png`.
4. **R2 Finding #4 (`kanji/暉.md`, `kanji/暢.md`, `kanji/曙.md`, `kanji/朋.md`, `kanji/朔.md` — Minor):** **RESOLVED.** All five new kanji cards moved their multi-sentence okurigana/register/comparison notes and secondary links (`[輝く]`, `[伸びる]`, `[光]`, `[仲間]`, `[一日]`) out of column 3 of the `Readings` table into a cleanly wrapping paragraph immediately below the table, with compact table cells. Verified in `mobile-03.png` through `mobile-07.png`.

### Optional Refinements (Non-Blocking)
- None required. In 390px local Markdown previews, the 3-column `Readings` tables still register a minor right-edge overflow in `11-render-index.json`, trimming only the short gloss tail of column 3; however, because every reciprocal link, secondary link, register warning, okurigana note, and semantic distinction is now presented in wrapping prose or `Common words` outside the table, no learner-facing information is lost.

### Files & Actual Pixels Directly Inspected (R4)
- **Packet files (in place via direct `view`):** `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `17-since-prior.diff`, `22-since-r3.diff`, `08-type-installed.tsv`, `11-render-index.json`, `15-links.json`.
- **Rendered R4 PNGs (in `b213-e29d14d523cb-render`, 15 images whose pixels were directly viewed):**
  - Mobile 390px (12): `mobile-00.png` (`kanji/党.md`), `mobile-01.png` (`kanji/友.md`), `mobile-02.png` (`kanji/夕.md`), `mobile-03.png` (`kanji/暉.md`), `mobile-04.png` (`kanji/暢.md`), `mobile-05.png` (`kanji/曙.md`), `mobile-06.png` (`kanji/朋.md`), `mobile-07.png` (`kanji/朔.md`), `mobile-08.png` (`kanji/望.md`), `mobile-09.png` (`kanji/流.md`), `mobile-11.png` (`words/夕暉.md`), `mobile-14.png` (`words/朋党.md`).
  - Desktop 1280px (3): `desktop-06.png` (`kanji/朋.md`), `desktop-11.png` (`words/夕暉.md`), `desktop-14.png` (`words/朋党.md`).

### Coverage Limits
- Local Python-Markdown/Edge previews (1280px / 390px CSS px) are not native Android/device acceptance.
- Did not view the 5 unchanged-layout word mobile captures (`mobile-10/12/13/15/16.png`, unchanged in body layout since R2 where they were inspected, only dictionary-citation text adjusted on `曙`/`朔望`/`流暢`), the 14 remaining desktop captures (all zero-overflow in `11-render-index.json`), or the right-edge table crops (all moved guidance/links were verified directly inside the main 390px viewport captures).
- External dictionary URLs were not fetched live (relying on `05-selected-families.xml`, `04-declarations.json`, and `15-links.json`).