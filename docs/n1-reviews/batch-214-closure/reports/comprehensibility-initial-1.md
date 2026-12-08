# B214 Independent Learner Comprehensibility & Scoped Coverage Review

- **Reviewer model:** Gemini 4 Neon (`gemini-4-neon`)
- **Candidate:** `05b54b300b61b80bfe1e8259706261d1b288e16d`
- **Parent:** `73b48cf3d57f01e5ac11acf8a65ef6be7a439ac4`
- **Content version:** `9043e0eba5a68911`
- **Overall summary:** 14 of 15 scopes are `CLEAN` on both comprehensibility and scoped coverage. 1 retained scope (`words/森.md`) is `NEEDS FIX` on comprehensibility (`CLEAN` on scoped coverage) due to an unexplained jump to the alternate N1 kanji `杜` (`鎮守の杜`, "shrine grove") in `## Meaning` before `杜` or the "shrine grove" sense is introduced.

---

## Per-Scope Verdicts (15 Scopes)

### New Full Scopes (10)

| Scope | Comprehensibility | Scoped Coverage | Notes |
| --- | --- | --- | --- |
| `kanji/杜.md` | CLEAN | CLEAN | Clearly contrasts `杜`/`森` in `鎮守の杜`, separates `杜仲茶` (`と`) from "grove"/"shut off", covers all metadata readings + `とじる`, all 3 distractors (`村, 柱, 仕`). |
| `kanji/柊.md` | CLEAN | CLEAN | Distinguishes holly olive vs English holly, explains `冬` as phonetic not seasonal, warns `ひいらぎ` vs `ひらぎ`, covers all metadata readings and all 3 distractors (`冬, 終, 杉`). |
| `kanji/柾.md` | CLEAN | CLEAN | Cleanly separates straight wood grain (`柾目 まさめ`) from the living shrub (`柾 まさき`), covers all metadata kun readings and all 3 distractors (`正, 証, 柱`). |
| `kanji/梧.md` | CLEAN | CLEAN | Explicitly warns against confusing `梧桐` (Chinese parasol tree) with `桐` (paulownia) and separates the tree sense from dated `抵梧` (`ていご`), covers both readings and all 3 distractors (`悟, 語, 桐`). |
| `kanji/椰.md` | CLEAN | CLEAN | Clearly prevents reading `椰子` as `やしし` by contrasting 1-kanji `椰` (`やし`) vs 2-kanji `椰子` (`や`+`し`), disambiguates English "palm" (plant vs hand), covers both readings and all 3 distractors (`柳, 郊, 邪`). |
| `words/杜仲茶.md` | CLEAN | CLEAN | 2 natural headword examples with full kana + translations; explains `杜仲 + 茶` split and warns not to translate `仲` as relationships; distinguishes `杜仲` (tree) vs `杜仲茶` (drink) and `お茶`/`紅茶`. |
| `words/柊.md` | CLEAN | CLEAN | 2 natural headword examples with full kana + translations; explains `ひいらぎ`/`ヒイラギ`/`ひらぎ`, distinguishes `西洋柊` (English holly) and the fish homophone; helpful `typing_hint`. |
| `words/柾.md` | CLEAN | CLEAN | 2 natural headword examples with full kana + translations; prevents splitting 1-kanji `まさき`, contrasts `正木`/`マサキ` and timber `柾`/`柾目` (`まさ`/`まさめ`); helpful `typing_hint`. |
| `words/抵梧.md` | CLEAN | CLEAN | 2 original legal-prose headword examples with full kana + translations; clearly flags dated/historical register and gives everyday modern alternative (`食い違い` / `金額が食い違っている`); contrasts `牴牾`, `矛盾`, `相違`; helpful `typing_hint`. |
| `words/椰子.md` | CLEAN | CLEAN | 2 natural headword examples with full kana + translations; explains `椰` (`や`) + `子` (`し`) without "child palm" confusion, contrasts `ヤシ`/`ココヤシ`/`ナツメヤシ` and `椰子の木` vs `椰子の実`; helpful `typing_hint`. |

### Retained Scopes — Edited Passages & Direct Interactions Only (5)

| Scope | Comprehensibility | Scoped Coverage | Notes |
| --- | --- | --- | --- |
| `kanji/仲.md` | CLEAN | CLEAN | Appended `[杜仲茶](../words/杜仲茶.md) とちゅうちゃ - tea made from hardy rubber tree leaves` to `チュウ` row and JMdict `2153390` to Metadata; matches existing style, no clash with prose, wraps cleanly in mobile table edge. |
| `kanji/子.md` | CLEAN | CLEAN | Appended `; [椰子](../words/椰子.md) やし — palm tree` to `シ` row and `1568330` to Metadata; aligns with existing "Chinese-derived nominal ending" explanation, wraps cleanly in mobile table edge. |
| `kanji/抵.md` | CLEAN | CLEAN | Appended `; [抵梧](../words/抵梧.md) ていご — discrepancy (dated)` to `テイ` row and `2572440` to Metadata; explicitly preserves `(dated)` register warning, wraps cleanly in mobile table edge. |
| `kanji/茶.md` | CLEAN | CLEAN | Appended `; [杜仲茶](../words/杜仲茶.md) とちゅうちゃ — tea made from hardy rubber tree leaves` to `チャ` row and `2153390` to Metadata; matches existing style, wraps cleanly in mobile table edge. |
| `words/森.md` | **NEEDS FIX** | CLEAN | `typing_hint`, `## How the kanji combine` addition, and Source update are clear and cover JMdict `1362490` sense 2 (`shrine grove`) and `杜`, but the new second example in `## Meaning` introduces `鎮守の杜` ("shrine grove") before `## Meaning` mentions either `杜` or the shrine-grove sense. See Actionable Defect #1. |

---

## Actionable Defects

### Defect 1 — `words/森.md` (Comprehensibility: NEEDS FIX)

- **Passage:** `words/森.md`, `## Meaning` — opening paragraph (`森 is a forest or a wooded area with many trees. It is an ordinary noun; 森の + noun links something to the forest.`) followed immediately by the newly added second example (`鎮守の杜から鳥の声が聞こえます。 (ちんじゅのもりからとりのこえがきこえます。) — I can hear birds calling from the shrine grove.`).
- **Learner consequence:** `words/森.md` is a JLPT N4 article titled `# 森 (もり) — forest`. In `## Meaning`, the prose defines only `森` as a forest/wooded area and never mentions either a "shrine grove" sense or the alternate kanji `杜`. Immediately below, the second example omits `森` completely and uses the unfamiliar N1 kanji `杜` (`鎮守の杜`) glossed as "shrine grove." A beginner reading top-to-bottom is left wondering why `森` disappeared and why `杜` is read `もり` until they reach the second paragraph of `## How the kanji combine`.
- **Proposed fix:** Add one short sentence to the `## Meaning` intro before the examples introducing the second sense and alternate spelling (for example: `It can also refer to a shrine grove, often spelled 杜.`).
- **Evidence:** Direct read of `02-articles-03.txt` (`words/森.md`), `03-retained.diff`, `04-declarations.json` (binding `words/森.md` to JMdict `1362490` sense 2), and direct pixel inspection of `mobile-13.png`.
- **Confidence:** High.

---

## Optional Suggestions (Non-Blocking)

1. **`kanji/杜.md` (`## Notes`):** The sentence `The name-use classification does not turn the tree or grove into a person's name.` refers to a classification that is not mentioned in the visible body (`grade-9` is frontmatter-only, confirmed in `desktop-03.png` and `mobile-03.png`). Introducing it explicitly as in `kanji/柊.md` (`杜 is a name-use kanji, but…`) would read more naturally for beginners.
2. **`kanji/柾.md` (`## Readings`):** `There is no on reading in the frozen metadata.` uses internal pipeline phrasing ("frozen metadata"); wording like `KANJIDIC2 lists no on reading for 柾.` (as in `kanji/抵.md`) is friendlier to learners.
3. **`kanji/椰.md` (`## Readings`, `mobile-07.png`):** In the local 390px HTML preview, the paragraph immediately below the Readings table (`The two spellings name the same plant…`) sits flush against the table's bottom border (cosmetic/renderer-dependent).

---

## Evidence Ledger (Direct Reads & Pixels vs. Index/Derived Evidence)

### Direct File & CLI Reads (all serial, 1 tool call per turn)
- Blind packet (`b214-05b54b300b61-blind`): `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `08-type-installed.tsv`, `10-gates.json`, `11-render-index.json`, `15-links.json`, `16-canonical-validator.txt`, `gate-lint.txt`, `gate-reading_exposure.txt`, `kanji-reading-01.txt`.
- Published agreement: `stop-cran/learning-japanese#60` comment `7058679348` via `gh api`.

### Direct Pixel Inspections (`b214-05b54b300b61-render`, 21 PNGs, all serial 1 call per turn)
- **New kanji 390px mobile + scrolled Readings-table right edge (10):** `mobile-03.png`, `mobile-03-table-00.png` (`kanji/杜.md`); `mobile-04.png`, `mobile-04-table-00.png` (`kanji/柊.md`); `mobile-05.png`, `mobile-05-table-00.png` (`kanji/柾.md`); `mobile-06.png`, `mobile-06-table-00.png` (`kanji/梧.md`); `mobile-07.png`, `mobile-07-table-00.png` (`kanji/椰.md`).
  - *Observed pixels:* All 5 kanji pages wrap prose cleanly at 390px; Readings tables overflow horizontally as scrollable containers, and all 5 right-edge captures show the `Typical words` column wrapping cleanly with no clipped text.
- **New words + retained `words/森.md` 390px mobile (6):** `mobile-09.png` (`words/抵梧.md`), `mobile-10.png` (`words/杜仲茶.md`), `mobile-11.png` (`words/柊.md`), `mobile-12.png` (`words/柾.md`), `mobile-13.png` (`words/森.md`), `mobile-14.png` (`words/椰子.md`).
  - *Observed pixels:* All 6 word pages render cleanly at 390px with no horizontal overflow or clipping.
- **Retained kanji edited Readings-table right-edge captures (4):** `mobile-00-table-00.png` (`kanji/仲.md`), `mobile-01-table-00.png` (`kanji/子.md`), `mobile-02-table-00.png` (`kanji/抵.md`), `mobile-08-table-00.png` (`kanji/茶.md`).
  - *Observed pixels:* All 4 appended word links and glosses wrap cleanly inside `Typical words` with no clipping.
- **Desktop spot-check (1):** `desktop-03.png` (`kanji/杜.md`) — renders cleanly with full table width and no overflow.

### Documentation / Index / Unverified Limits
- **No native Android device verification:** Preview screenshots are local Python-Markdown HTML captures (`local layout, not Android`), not native Android WebView/Compose renders.
- **Uninspected captures:** Desktop captures other than `desktop-03.png` (`desktop-00..02`, `04..14`) and full-page mobile captures for the 4 retained kanji (`mobile-00`, `01`, `02`, `08`) were not pixel-inspected; their existence and zero desktop `rightEdge` flags come from `11-render-index.json`, not direct pixel inspection.
- **External source content:** External dictionary/NDL pages (Kanjipedia, Kotobank/Digital Daijisen, NDL scans) were not fetched in this comprehensibility/scoped-coverage review; external HTTP 200 status is derived from `15-links.json`, and selected-family JMdict senses from `05-selected-families.xml`.
- **Retained corpus boundary:** Unchanged lines of `kanji/仲.md`, `kanji/子.md`, `kanji/抵.md`, `kanji/茶.md`, and `words/森.md` outside B214's edited passages and direct interactions were not audited.