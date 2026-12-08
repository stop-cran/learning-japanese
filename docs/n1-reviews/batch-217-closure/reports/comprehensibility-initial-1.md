# Batch 217 Learner-Comprehensibility & Scoped-Coverage Review

Candidate: `d3cf673ae41850635f48687b1e1e2a22f104ef97` (parent `ed78ce679a5b9bc2709b61c77770e6be6894be78`, contentVersion `35a7b86a3d21c979`).

## Per-Path Status (All 16 Paths)

| Path | Comprehension | Scoped Coverage |
| --- | --- | --- |
| `kanji/洲.md` | CLEAN | CLEAN |
| `kanji/洵.md` | CLEAN | CLEAN |
| `kanji/洸.md` | CLEAN | CLEAN |
| `kanji/浩.md` | CLEAN | CLEAN |
| `kanji/淳.md` | CLEAN | CLEAN |
| `words/五大洲.md` | CLEAN | CLEAN |
| `words/洵美.md` | CLEAN | CLEAN |
| `words/洸洋.md` | CLEAN | CLEAN |
| `words/浩然.md` | CLEAN | CLEAN |
| `words/淳良.md` | CLEAN | CLEAN |
| `kanji/五.md` | CLEAN | CLEAN |
| `kanji/大.md` | CLEAN | CLEAN |
| `kanji/洋.md` | CLEAN | CLEAN |
| `kanji/然.md` | CLEAN | CLEAN |
| `kanji/美.md` | CLEAN | CLEAN |
| `kanji/良.md` | CLEAN | CLEAN |

## Actionable Findings

None.

- **Reading/kanji allocations (new kanji):** All five quiz only the primary attested on-reading (`シュウ`, `ジュン`, `コウ`, `コウ`, `ジュン`) with `quizKunyomi: []`, while transparently classifying source-only and recognition readings in the Readings tables (including warning learners against inferring a verb `洵ぶ` from `の.ぶ`, explaining Kanjipedia's `おお.きい` okurigana boundary on `浩`, distinguishing `ス` in `中洲` as kun in Kanjipedia/Daijisen vs on in KANJIDIC2, and clarifying `あつい` on `淳` as warmhearted rather than hot).
- **Two examples per new word:** All five new word articles provide two distinct, natural, accurately glossed Japanese examples with exact kana readings that actively teach the headword in contrasting uses (`五大洲`: book title vs `五大洲別`; `洵美`: `洵美なる風景` vs `洵美なるもの`; `洸洋`: `洸洋たる湖` vs `洸洋たる思想`; `浩然`: `浩然たる意気` vs `浩然たる安楽`; `淳良`: `淳良さが` vs `淳良な人柄`), with beginner-friendly notes on grammatical particles/suffixes (`冊`, `別`, `なる`, `たる`, `さ`, `な`).
- **Word Type hints & spelling distinctions:** Each new word's `typing_hint` clearly specifies the requested kanji spelling (`氵`, `氵 beside 旬`, `Both have 氵; the first has 光`, `Two kanji; first has 氵 and 告`, `氵 beside 享`), separating the requested spelling from valid alternate dictionary forms (`五大州`, `潢洋`, `醇良`, `純良`) and homophones (`準備`, `公然`) without leaking the answer.
- **Retained kanji edits (`五`, `大`, `洋`, `然`, `美`, `良`):** Each edit cleanly integrates its new batch-217 word with accurate reading, register cue (`rare, literary` / `literary`), and helpful contrast (notably `大` contrasting `だい` in `五大洲` vs `たい` in `大陸`).

## Optional Notes (Non-Blocking)

1. **`words/浩然.md` (Dictionary line):** The Kotobank link for `浩然の気` uses slug `https://kotobank.jp/word/浩然-62538` rather than the canonical `浩然の気-62538` shown in `04-declarations.json`. Recorded link check (`15-links.json`) shows HTTP 200 (Kotobank routes by ID), so it does not break navigation; aligning the slug is purely optional.
2. **`words/洸洋.md` (Meaning):** JMdict entry 1875800 includes a tertiary gloss "incoherent" alongside "unfathomable" and "great expanse of water." Omitting "incoherent" in favor of Digital Daijisen / Seisenban NKD's water-expanse and far-reaching-thought senses is pedagogically sound for beginners; no change needed unless you want to mention the rare sprawl sense.
3. **`kanji/洸.md` (Metadata line):** Body text cites *Shin Jigen* for the phonetic element, while Metadata lists KANJIDIC2, Kanjipedia, Digital Daijisen/Jitsū, and JMdict (same pattern on `kanji/淳.md`). Non-blocking for learner comprehension.

## Disclosure of What Was Read, Viewed, Accepted as Recorded, and Limits

- **Files read directly in full (`b217-d3cf673ae418-blind`):** `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json` (lines 1–909 across three bounded reads), `05-selected-families.xml`, `18-preselection-controls.json`, plus supporting packet files `11-render-index.json`, `21-word-examples.json`, `21-print-source-bindings.json`, `08-type-installed.tsv`, `15-links.json`, `10-gates.json`, `gate-lint.txt`, and `19-reciprocity.json`.
- **Supplement files read directly in full (`b217-d3cf673ae418-source-supplement`):** `00-binding.json`, `01-extra-jmdict.xml` (entry `1588880`, `大きい`).
- **Render captures directly inspected (`b217-d3cf673ae418-render`):**
  - `desktop-03.png` (`kanji/洲.md`): Heading, metadata bar, prose, 3-column Readings table, bullets, Notes, and Metadata links render cleanly with no clipping or awkward wrapping.
  - `mobile-03.png` & `mobile-03-table-00.png` (`kanji/洲.md`): Body wraps cleanly on mobile; the Readings table scrolls horizontally, and the right-edge capture shows the full "Typical words" column intact with no right-edge truncation.
  - `mobile-06-table-00.png` (`kanji/浩.md`): Right-edge Readings table view renders all three rows completely with clean wrapping and intact links.
  - `mobile-09-table-00.png` (`kanji/美.md`): Retained kanji Readings table edit (`洵美 じゅんび — truly beautiful (rare, literary)`) wraps cleanly in the `ビ` row with no clipping.
  - `desktop-11.png` (`words/五大洲.md`), `mobile-12.png` (`words/洵美.md`), `mobile-15.png` (`words/淳良.md`): Word headings, example bullets, bolding/italics, section dividers, and links render cleanly on both desktop and mobile viewports.
- **Accepted as recorded:** External URL HTTP 200 reachability (`15-links.json`), reciprocity counts (`19-reciprocity.json`), exact-match publisher example screen (`21-word-examples.json`), historical print-region hash bindings (`21-print-source-bindings.json`), finite JVM Type-quiz matrix (`08-type-installed.tsv`), and preselection reading-option trials (`18-preselection-controls.json`). Note: `gate-lint.txt` recorded 17 schema/tag errors (e.g., `phonetic` key / `phonetic-compound` tag on the 5 new kanji and pre-existing metadata reading rows on retained `然`/`美`/`良`), which fall outside this learner-comprehension/scoped-coverage facet.
- **Evidence limitations:** Local Python-Markdown desktop/mobile renders were inspected (8 of 43 PNG captures, selected across new kanji, retained kanji table edit, right-edge mobile tables, and new words); they do not verify native Android WebView/Compose rendering, device fonts, or live SRS scheduling. External publisher pages and NDL historical scans were not re-fetched live.