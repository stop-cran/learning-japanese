Snapshot: 0fd8178ab3f4903f843f7ad8f78c5eb2c6ee7d3c
Model: Gemini 4 Neon (gemini-4-neon)
Reviewer: Comprehensibility and scoped-coverage delta recheck (B238 r2 -> r4)
Tree: 9adb20264770d5376470892e899cfd0a7b6a4eff (base: 314cc2cd46f49b45232bf99576754ff68a822d41; prior reviewed revision: r2 d1a4767a8cb91308aa8c3de32746fa8db4d2a09b)

## Verdicts

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/黎.md` | Full new article (changed in r4) | CLEAN | CLEAN |
| `kanji/黛.md` | Full new article (changed in r4) | CLEAN | CLEAN |
| `words/黎明.md` | Full new article (changed in r4) | CLEAN | CLEAN |
| `words/翠黛.md` | Full new article (changed in r4) | CLEAN | CLEAN |
| `kanji/明.md` | Retained (unchanged from r2) | CLEAN | CLEAN |
| `kanji/翠.md` | Retained (changed in r4) | CLEAN | CLEAN |

## Disposition of R2 optional suggestions

- **Optional 1 (`kanji/黛.md`, gloss `青黛` and optional obsolete note)**: Accepted. Adding `"blue eyebrow ink"` after `青黛 (せいたい)` resolves the missing inline gloss cleanly, and keeping the obsolete-sense detail on `words/翠黛.md` rather than adding it to `kanji/黛.md`'s Daijisen summary keeps the kanji paragraph concise and easy to scan on a phone.
- **Optional 2 (`words/黎明.md`, readings for `夜明け` and `明け方` at first mention)**: Accepted; applied cleanly.
- **Optional 3 (`kanji/翠.md`, broaden `"in the gemstone name"`)**: Accepted; naming `"in 翠玉 and 翠黛"` is precise and matches the two compounds taught on the card.

## Check of changed passages (r2 -> r4)

- **`kanji/黎.md` (Meaning and origin, paragraph 3)**:
  - New wording: `"...an older sound-bearing component read リ or レイ, written with 禾 on the left and 勿 on the right; in 黎 the 勿 is shortened to 勹 with one stroke inside."`
  - Followable without the rare glyph `𥝢` (U+25762): Yes. Looking directly at `黎` on the mobile render (`mobile-02.png`), the learner sees `禾` at the top left and `勹` with a single diagonal stroke inside at the top right (one stroke fewer than `勿`). Describing `勿` shortened to `勹` with one stroke inside is concrete, accurate, and clearer than r2's vague `"shortened right-hand part"`. All characters (`黍`, `禾`, `勿`, `勹`, `黎`) render crisply and wrap cleanly on 390px mobile (`mobile-02.png`).
- **`kanji/黛.md` (Meaning and origin, paragraph 1)**:
  - `青黛 (せいたい), "blue eyebrow ink,"` now sits in parallel with `粉黛 (ふんたい), "face powder and eyebrow ink,"` without crowding the paragraph. Wraps cleanly on `mobile-03.png`.
- **`words/黎明.md` (Meaning, paragraph 1)**:
  - `夜明け (よあけ) and 明け方 (あけがた)` now carry readings at first mention, saving phone readers from scrolling down to Synonyms and antonyms. Wraps cleanly on `mobile-05.png`.
- **`words/翠黛.md` (Distinctive meaning & Dictionary line)**:
  - Changing `"written texts"` to `"literary works"` and adding `"the poetry anthology"` before `新撰朗詠集 (しんせんろうえいしゅう, early twelfth century)` immediately tells an English-speaking learner what kind of work is cited and clarifies the literary register. The new `[新撰朗詠集]` link renders cleanly in the Dictionary line on `mobile-04.png`.
- **`kanji/翠.md` (retained; Meaning and origin, paragraph 2)**:
  - `"Read 翠 as スイ in 翠玉 and 翠黛, not as the modern reading ソツ of 卒."` aligns the paragraph with both compounds in the Readings table and Common words directly below. Wraps cleanly on `mobile-01.png`, with no table regression (`mobile-01-table-00.png`).
- **`kanji/明.md` (retained)**:
  - Verified byte-identical to r2 (`c1d84627d828824ef8360d3c4196c6515bd8f07c1a4b27826a068ad3f55799b6` in `01-snapshot.json` and listed under `unchanged` in `09-revision-bindings.json`); no regression.

## Actionable findings

None.

## Optional suggestions

None.

## Exact material read

Read in full (one direct `view` per response, in required order):
1. `b238-0fd8178ab3f4-blind\shared-read-list.json`
2. `b238-0fd8178ab3f4-blind\01-snapshot.json`
3. `b238-0fd8178ab3f4-blind\02-articles-01.txt` (`kanji/黎.md`, `kanji/黛.md`)
4. `b238-0fd8178ab3f4-blind\02-articles-02.txt` (`words/黎明.md`, `words/翠黛.md`, `kanji/明.md`)
5. `b238-0fd8178ab3f4-blind\02-articles-03.txt` (`kanji/翠.md`)
6. `b238-0fd8178ab3f4-blind\03-retained.diff`
7. `b238-0fd8178ab3f4-blind\04-declarations.json`
8. `b238-0fd8178ab3f4-blind\05-relevant-families-01.xml`
9. `b238-0fd8178ab3f4-blind\06-publisher-evidence.json` (read in 3 ranges: lines 1–200, 201–450, 451–EOF)
10. `b238-0fd8178ab3f4-blind\08-article-delta.diff`
11. `b238-0fd8178ab3f4-blind\09-revision-bindings.json`
12. `b238-0fd8178ab3f4-delta-evidence\revision-sources.json`
13. `b238-0fd8178ab3f4-render\results.json`

## Exact visual coverage

Directly viewed 10 r4 image captures in `b238-0fd8178ab3f4-render\`:
- Contact sheets: `desktop-contact-1.png`, `mobile-contact-1.png`
- Full mobile page captures for all 5 changed scopes: `mobile-01.png` (`kanji/翠.md`), `mobile-02.png` (`kanji/黎.md`), `mobile-03.png` (`kanji/黛.md`), `mobile-04.png` (`words/翠黛.md`), `mobile-05.png` (`words/黎明.md`)
- Mobile reading-table right-edge captures for all 3 changed kanji scopes: `mobile-01-table-00.png` (`kanji/翠.md`), `mobile-02-table-00.png` (`kanji/黎.md`), `mobile-03-table-00.png` (`kanji/黛.md`)

All viewed captures rendered cleanly on 390px mobile viewports (`documentWidth: 390`, intact horizontal-scroll tables, readable wrapping, working link styling).

## Limits

- **Supplied evidence vs. own checks**:
  - Own direct checks: full text of all 6 r4 articles, the r2->r4 delta diff, the retained diff, declarations, JMdict excerpts, publisher evidence, `revision-sources.json`, `results.json`, both r4 contact sheets, all 5 changed mobile page captures, and all 3 changed mobile reading-table right-edge captures.
  - Supplied by coordinator (not independently re-run or re-read in r4): Type witness comparison (`b238-r4-revision-comparison.json` / `b238-r4-revision-allowed.json`, noted as byte-identical to r2 because no front matter, reading selection, title, typing hint, distractor, exclusion, or stroke data changed) and the raw downloaded HTML/glyph image files.
- **Visual scope**: Local Playwright headless Microsoft Edge renders with local responsive CSS, not native Android WebView or physical phone rendering. Individual full-size desktop screenshots (`desktop-01.png`–`desktop-05.png`) were inspected via `desktop-contact-1.png` rather than opened separately, keeping within the 10-image viewing limit.
- **Live web pages**: No live external dictionary URLs were fetched; source verification relied on the pinned excerpts in `05-relevant-families-01.xml`, `06-publisher-evidence.json`, and `revision-sources.json`.