Independent, blind, read-only comprehensibility and scoped-coverage review of B220 R2 (`917b2683e8e3d40f7eab352d2355cd5214b8abcf`, parent `e198cf6f6601d66f92a2116a839fca03f93248ff`) for an English-speaking learner.

### 12-Row Verdict Table

| Path | Scope | Comprehensibility | Scoped Coverage |
| --- | --- | --- | --- |
| `kanji/玲.md` | Full | CLEAN | CLEAN |
| `kanji/琉.md` | Full | CLEAN | CLEAN |
| `kanji/琢.md` | Full | CLEAN | CLEAN |
| `kanji/琳.md` | Full | CLEAN | CLEAN |
| `words/白玲.md` | Full | CLEAN | CLEAN |
| `words/琉球.md` | Full | CLEAN | CLEAN |
| `words/琢磨.md` | Full | CLEAN | CLEAN |
| `words/琳派.md` | Full | CLEAN | CLEAN |
| `kanji/派.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/球.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/白.md` | Changed passages & direct interactions | CLEAN | CLEAN |
| `kanji/磨.md` | Changed passages & direct interactions | CLEAN | CLEAN |

### Actionable Issues
None (`0` `NEEDS FIX` findings).

### Facet Assessment Summary
- **Translations & meanings:** All 8 new articles and 4 retained additions use clear, idiomatic English. Non-literal proper-name/title compositions (`白玲`, `琉球`, `琳派`) are explicitly flagged as memory aids or historical/personal-name derivations rather than literal glosses.
- **Readings & quiz boundaries:** Practiced vs. recognition-only readings are explicitly separated in both front matter and prose (`玲`: `レイ`; `琉`: practices `リュウ`, recognizes `ル` with `琉璃`→`瑠璃` warning; `琢`: practices `タク`, recognizes `みが.く` with `琢く`→`磨く` warning; `琳`: `リン`, noting `琳派` `りんぱ` vs. `光琳派` `こうりんは`). All 4 retained kanji additions place the new compound in the matching on-reading row with inline kana and concise English gloss.
- **Example contrasts (issue #60 comment `7058679348` point 4):** Each new word article provides two distinct, natural, non-quotation examples with full kana readings and clear English translations:
  - `words/白玲.md`: winning four games to become Hakurei (`白玲となる`) vs. defending the title for three consecutive terms (`白玲のタイトルを…守った`).
  - `words/琉球.md`: historical kingdom trade (`琉球王国`) vs. modern travel/cuisine (`琉球料理`).
  - `words/琢磨.md`: literal gem polishing (`原石を…琢磨する`) vs. figurative skill honing (`技を琢磨した`).
  - `words/琳派.md`: decorative gold/silver screens (`琳派の屏風`) vs. painters transmitting the style (`琳派の画家たち`).
- **Boundaries among similar forms:** Visual/phonetic look-alikes (`令/冷/伶/鈴`, `流/硫/理`, `豚/逐/塚`, `林/森/琴/玲`), rare spellings (`琉璃`/`瑠璃`, `琢く`/`磨く`), semantic neighbors (`磨く/鍛錬/練習/上達`, `名人/女王/優勝`, `沖縄/琉球列島/琉球諸島`), and the katakana homophone `リンパ` ("lymph") are clearly distinguished in prose and reflected in `distractors`/`quiz_exclusions`.
- **Navigability & rendering:** Reciprocal kanji↔word links match `04-declarations.json` and `19-reciprocity.json`. Visually inspected desktop/mobile contact sheets and all 8 far-edge mobile table captures confirm legible wrapping, visible link affordances, and no clipped text at the far right edge when scrolled.

### Optional Suggestions (Non-blocking)
1. **`kanji/琳.md` ("Meaning and origin", passage `its examples include 琳琅 (りんろう)`):** Adding a short parenthetical gloss for `琳琅` (e.g., "beautiful gems; ringing of gems") would save an English learner a lookup.
2. **`words/琉球.md` ("Distinctive meaning", passage `made it 琉球藩 in 1872`):** Adding an inline reading `(りゅうきゅうはん)` would match the inline reading provided for `中山 (ちゅうざん)` in the same paragraph.
3. **`kanji/派.md` ("Notes", passage `In 立派 (りっぱ), ハ is pronounced ぱ after the small っ`):** Optionally note that `ハ` is also pronounced `ぱ` after `ん` in the newly linked `琳派 (りんぱ)` for symmetry (non-blocking since `りんぱ` is shown inline in the Readings table and explained on `words/琳派.md`).

### Evidence Basis (Directly Inspected vs. Recorded)
- **Directly read in full:** `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json` (1–200, 201–400, 401–604), `05-selected-families.xml`; public contract `docs/content-format.md` (lines 1–200) and GitHub issue #60 comment `7058679348`.
- **Visually inspected directly (actual screenshots seen):** `b220-917b2683e8e3-render/desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`, and all eight far-edge mobile table captures (`mobile-00-table-00.png` through `mobile-07-table-00.png`).
- **Accepted as recorded measured evidence:** `10-gates.json`, `11-render-index.json`, `15-links.json` (101 local links checked; all external URLs HTTP 200), `16-canonical-validator.txt` (`0 error(s)`), `19-reciprocity.json` (`0` failed directions), `21-word-examples.json`, `09-reverse-kanji.json`, `kanji-meaning-01.txt`, `gate-reading_exposure.txt`, and `b220-917b2683e8e3-render/results.json`.

### Limits
- Read-only review of the blind packet and browser-rendered captures (`Playwright headless Microsoft Edge`); not native Android handset, font, or scheduling acceptance.
- External reference pages (Kotobank, Kanjipedia, JSA, museum, J-STAGE) were not freshly fetched live; external reachability and publisher headings were taken from `04-declarations.json` and `15-links.json`.