B225 learner-comprehensibility and scoped-coverage review — candidate `7dbdbcc4e1866039f723198e2ab0ee53ef93707a` (base `e105985fc291b5b7f8740833c74b04b5185becee`). Read-only blind review; no publication authorization is implied.

### Per-article verdicts

| Path | Comprehensibility | Scoped coverage | Notes |
| --- | --- | --- | --- |
| `kanji/笙.md` | CLEAN | CLEAN | Clear description of the shō and court-music context; tested (`ショウ`) vs source-only (`ソウ`, `ふえ`) readings clearly separated, including the warning that `ふえ` in `笙の笛` belongs to `笛` and `そう` is not conversational `そう`. |
| `kanji/紗.md` | CLEAN | CLEAN | Clear fiber-vs-weave distinction (`寒冷紗` can be cotton); tested (`サ`, `シャ`) vs source-only (`うすぎぬ`) clearly stated inline; sharp `砂` contrast. |
| `kanji/紘.md` | CLEAN | CLEAN | Clear redirect from cap-tie origin to "farthest reaches" for `八紘`; all three source-only kun readings explained with spelling cautions (`大綱`, `綱`, `つなぐ`/`繋ぐ`); `厷` renders legibly (`desktop-06.png`). |
| `kanji/紬.md` | CLEAN | CLEAN | Clear fabric-vs-garment (`紬の着物`) distinction; tested (`つむぎ`) vs source-only (`チュウ`, `つむ.ぐ`) clearly separated; `紬ぐ` vs `紡ぐ` well explained. |
| `kanji/絃.md` | CLEAN | CLEAN | Clear `絃` vs `弦` explanation, explicitly stating the linked word card uses `弦楽`; tested (`ゲン`) vs source-only (`いと`) and Kanjipedia `つる` cleanly distinguished. |
| `words/笙の笛.md` | CLEAN | CLEAN | Natural original examples with full kana; hybrid `しょう・の・ふえ` breakdown is clear; typing expectations (`笙の笛` Exact, `しょうのふえ` KanaOnly, `そうのふえ` not accepted, hint `Two kanji joined by の`) match `08-type-installed.tsv`. |
| `words/薄紗.md` | CLEAN | CLEAN | Clear cloth-vs-spiderweb clarification for *gossamer*; natural examples; explicit `さ` vs `しゃ` contrast with `寒冷紗`; matches `08-type-installed.tsv`. |
| `words/寒冷紗.md` | CLEAN | CLEAN | Helpful warning against literal "cheesecloth" and "cold-only" misreadings; natural examples; material distinction (cotton/nylon vs silk) is clear; matches `08-type-installed.tsv`. |
| `words/八紘.md` | CLEAN | CLEAN | Clear spatial image, historical register warning (`世界` for ordinary conversation), `はっ` gemination note, `八荒` synonym + typing cue (`糸 on the second character`), and balanced `八紘一宇` historical note; matches `08-type-installed.tsv`. |
| `words/紬.md` | CLEAN | CLEAN | Clear explanation of plain-woven textured silk; natural examples; single-kanji spelling note (no trailing `ぎ`) and `紬` vs `紡ぐ`/`紡ぎ` warning match `08-type-installed.tsv`. |
| `kanji/八.md` | CLEAN | CLEAN | Changed `ハツ` row clearly explains geminated `はっ` for `八紘` and wraps cleanly on mobile (`mobile-00-table-00.png`); Common words and Metadata additions fit existing text. |
| `kanji/冷.md` | CLEAN | CLEAN | Readings intro line properly updated to include `レイ` alongside the three kun readings; `寒冷紗` added cleanly in Readings, Common words, and Metadata. |
| `kanji/寒.md` | CLEAN | CLEAN | `寒冷紗` added cleanly to `カン` row, Common words, and Metadata with no conflict in existing text. |
| `kanji/笛.md` | NEEDS FIX | NEEDS FIX | Adding `[笙の笛](../words/笙の笛.md)` on lines 34 and 43 leaves stale singular "linked word" prose on lines 38 and 47 that directly contradicts the newly linked compound. See Finding 1. |
| `kanji/薄.md` | CLEAN | CLEAN | `薄紗` added cleanly to `ハク` row, Common words, and Metadata in the file's existing dash style with no conflict in existing text. |
| `words/弦楽.md` | CLEAN | CLEAN | Added `typing_hint: 弓 on the first character` and updated Distinctive meaning clearly explain `弦楽` vs `絃楽` (`弓` vs `糸` in `[絃](../kanji/絃.md)`), matching `08-type-installed.tsv`. |

### Actionable finding

1. **`kanji/笛.md` — Stale singular "linked word" prose contradicts newly added `笙の笛` link**
   - **Severity:** Medium
   - **Lines:** `kanji/笛.md` lines 34, 38, 43, 47 (direct interaction with `03-retained.diff` additions at lines 34 and 43)
   - **Claim:** Line 38 states "Practice selects ふえ, the reading of the linked word article." and line 47 states "笛 is a single-kanji word, so the linked word has no other kanji. In the examples above, 汽 supplies キ, 警 supplies ケイ and 口 supplies くち."
   - **Learner impact:** Immediately after reading `[笙の笛](../words/笙の笛.md)` in `## Readings` (line 34) and `## Common words` (line 43), the learner is told there is only one linked word article and that "the linked word has no other kanji," contradicting the two-kanji `笙の笛` link directly above it and omitting which character supplies `しょう` in `笙の笛`.
   - **Remedy:** Update line 38 to plural ("the linked word articles" or "the linked word articles `[笛]` and `[笙の笛]`") and update line 47 so it accurately distinguishes the single-kanji word `笛` from the newly linked `笙の笛` (where `[笙](笙.md)` supplies `しょう` and `笛` supplies `ふえ`).
   - **Concrete evidence:** `03-retained.diff` adds `[笙の笛](../words/笙の笛.md) しょうのふえ — shō mouth organ` to `kanji/笛.md` lines 34 and 43; inspected `kanji/笛.md` in full in `02-articles-04.txt` and worktree `kanji\笛.md` lines 34, 38, 43, 47.
   - **Confidence:** High.

### Optional comments (non-blocking)

- `[Optional comment]` `kanji/紗.md` and `kanji/絃.md` omit the top-of-table legend `**Source-only** means explained for recognition, not asked in this card's quiz.` that appears in `kanji/笙.md`, `kanji/紘.md`, and `kanji/紬.md`, because each has only one source-only row and states "Recognize this reading; the quiz practices …" inline. This is clear to learners as written; unifying the legend is optional.

### Inspection provenance and limits

- **Model:** Gemini 4 Neon (`gemini-4-neon`).
- **Directly inspected packet and worktree files:** `shared-read-list.json`, all 11 files in serial order (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt` through `02-articles-04.txt`, `03-retained.diff`, `04-declarations.json` in exact chunks 1–220, 221–440, 441–660, 661–880, 881–1058, `05-selected-families.xml`, `23-citation-declarations.json`, `17-changes-from-prior.diff`), plus `11-render-index.json`, `08-type-installed.tsv`, `21-word-examples.json`, `15-links.json`, `22-rare-glyphs.json`, `kanji-reading-01.txt`, `words-reading-01.txt`, and worktree `kanji\笛.md`.
- **Directly inspected screenshots (`b225-7dbdbcc4e186-render`):** `desktop-03.png` (`kanji/笙.md`), `desktop-06.png` (`kanji/紘.md`), `desktop-10.png` (`words/八紘.md`), `mobile-03.png` (`kanji/笙.md`), `mobile-13.png` (`words/笙の笛.md`), and mobile table far-edge captures `mobile-00-table-00.png` (`kanji/八.md`), `mobile-03-table-00.png` (`kanji/笙.md`), `mobile-04-table-00.png` (`kanji/笛.md`), `mobile-05-table-00.png` (`kanji/紗.md`), `mobile-06-table-00.png` (`kanji/紘.md`), `mobile-07-table-00.png` (`kanji/紬.md`), and `mobile-08-table-00.png` (`kanji/絃.md`). All 12 rendered cleanly with readable typography, no clipping, and legible glyphs (including `厷`).
- **Accepted only as packet records (not independently re-fetched or opened):** External Kotobank, Kanjipedia, Weblio, and Joyo PDF pages (accepted via recorded headings/hashes in `04-declarations.json`, `15-links.json`, `21-word-examples.json`, `23-citation-declarations.json`); the remaining uninspected desktop/mobile screenshots and contact sheets; other gate/harness files not opened.
- **Limits:** Visual inspection covers local Python-Markdown + Edge captures only, not live Android WebView/handset rendering or font fallback. Only changed passages and direct interactions were evaluated for the six retained articles.