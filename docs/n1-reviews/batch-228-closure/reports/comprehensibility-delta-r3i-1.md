# B228 R3i Delta Recheck Report — Comprehensibility & Scoped Coverage

- **Candidate (R3i):** `17c7ba3653052e4d4db4e0873a12e57cee19c1d9` (manifest SHA256 `a2efd0995dc892739b0e9558450f41dc0767d1ebe3e4f24522d5504b02f9849e`, `contentVersion` `017f7451335a9a96`)
- **Parents:** R3 `bc669082f1fd76e3474f3a43a5c1a89263829474`, upstream main `1f28e392cd8bb3b4847e9f674c5342191e0ea2d7`
- **Prior reviewed revision:** `faa310468199832517e3ebea93b96c1a352ad23b` (R2i)
- **Selection base:** `7db53a24dc9c4f243af9ab7f7a32b38c02bfcff4`
- **Model:** Gemini 4 Neon (`gemini-4-neon`)

## 1. Verdict Table (All 13 Scoped Paths)

| Path | Comprehensibility | Scoped Coverage |
|---|---|---|
| `kanji/肇.md` | CLEAN | CLEAN |
| `kanji/胤.md` | CLEAN | CLEAN |
| `kanji/脩.md` | CLEAN | CLEAN |
| `kanji/脹.md` | CLEAN | CLEAN |
| `words/肇国.md` | CLEAN | CLEAN |
| `words/落胤.md` | CLEAN | CLEAN |
| `words/束脩.md` | CLEAN | CLEAN |
| `words/膨張.md` | CLEAN | CLEAN |
| `kanji/国.md` | CLEAN | CLEAN |
| `kanji/張.md` | CLEAN | CLEAN |
| `kanji/束.md` | CLEAN | CLEAN |
| `kanji/膨.md` | CLEAN | CLEAN |
| `kanji/落.md` | CLEAN | CLEAN |

All 13 paths are **CLEAN** for both comprehensibility and scoped coverage.

## 2. Assessment of R3i Rewrites & Regression Check

- **`words/肇国.md:35`:** Replaced the full quoted Kanjipedia definition (founding or establishing a country for the first time) with `which defines it as founding a country for the first time.` [Publisher text paraphrased for redistribution.]
  - Clear, natural English for an English-speaking beginner. It preserves the sense conveyed by the removed Kanjipedia quote, and the rest of the card (`Meaning`, `How the kanji combine`, `Synonyms and antonyms`) already teaches the founding sense, formal register, and contrast with `建国`. No unread or unglossed Japanese remains. Renders cleanly in `desktop-10.png` and `mobile-10.png`.
- **`words/落胤.md:16`:** Replaced the full quoted Kanjipedia definition (a child a man of high rank had by a woman other than his lawful wife, also called おとしだね) with `Kanjipedia's definition names both conditions and describes the mother as 「正妻以外の女性」 (せいさいいがいのじょせい).` [Publisher text paraphrased for redistribution.]
  - Clear to an English-speaking beginner. Both conditions of `落胤` (father of **high rank**, mother other than his lawful wife) are explicitly taught in the preceding sentence and confirmed here. The retained short clause `「正妻以外の女性」` is given its complete kana reading `(せいさいいがいのじょせい)` and maps directly onto `"a woman other than his lawful wife"` immediately before it. The synonym `落とし胤 (おとしだね)` remains taught in `How the kanji combine`. Renders cleanly in `desktop-12.png` and `mobile-12.png`.
- **Regression & integration check:** `08-article-delta.diff`, `09-revision-bindings.json`, and `06c-integration.json` confirm that only `words/肇国.md` and `words/落胤.md` changed from R2i (`faa31046`), and the upstream main merge (`1f28e392`) touched none of the 13 scoped paths. `b228-r3i-quote-scan.json` confirms zero long quotes remain (`candidateLong: []`), and `b228-r3i-revision-comparison.json` confirms byte-identical Type outputs (`41` shared cases, `0` changed grades/hints) and unchanged literal reading TSV.

## 3. Reconciliation of Prior R1 / R2i Items

1. **R1 Medium finding — `kanji/胤.md` Notes (`"a single 幺 beside 月"`):** **resolved** (fixed in R2i; unchanged in R3i).
2. **R1 Optional 1 — `kanji/脩.md` Notes (`修理` gloss):** **resolved (optional)** (applied in R2i; unchanged in R3i).
3. **R1 Optional 2 — Japanese Kanjipedia quotes in `words/落胤.md` Meaning and `words/肇国.md` Metadata:** **resolved** (accepted as optional/not applied in R2i; now resolved in R3i via English paraphrase in `words/肇国.md:35` and shortened, read/glossed clause in `words/落胤.md:16`).
4. **R1 Optional 3 — `膨` in `kanji/張.md` Notes bullet 1:** **resolved (optional)** (applied in R2i; unchanged in R3i).

## 4. Findings

None.

## 5. Optional Items

None.

## 6. Exact Files and Images Read

### Blind packet (`<writer-files>\b228-17c7ba365305-blind\`)
1. `shared-read-list.json`
2. `01-snapshot.json`
3. `02-articles-01.txt`
4. `02-articles-02.txt`
5. `02-articles-03.txt`
6. `02-articles-04.txt`
7. `02-articles-05.txt`
8. `03-retained.diff`
9. `04-declarations.json`
10. `05-relevant-families-01.xml`
11. `05-relevant-families-02.xml`
12. `06-publisher-evidence.json`
13. `06c-integration.json`
14. `08-article-delta.diff`
15. `09-revision-bindings.json`

### Additional R3i receipts (`<writer-files>\`)
16. `b228-r3i-quote-scan.json`
17. `b228-r3i-revision-comparison.json`

### Render results & captures (`<writer-files>\b228-17c7ba365305-render\`)
18. `results.json`
19. `desktop-10.png` (`words/肇国.md`)
20. `mobile-10.png` (`words/肇国.md`)
21. `desktop-12.png` (`words/落胤.md`)
22. `mobile-12.png` (`words/落胤.md`)

## 7. Limits

- Visual captures are local Playwright headless Microsoft Edge captures (`Python-Markdown with tables/toc/fenced_code; local responsive CSS`), not live Android device rendering.
- In R3i, only the two changed pages (`words/肇国.md` and `words/落胤.md`) had their desktop and mobile renders visually re-inspected; the other 11 paths were verified byte-unchanged from R2i via `09-revision-bindings.json` (previously visually inspected in R1 and R2i).
- R3i Type and literal-reading parity was verified via `b228-r3i-revision-comparison.json` (`typeOutputByteIdentical: true`, `completeLiteralReadingTSVUnchanged: true`) rather than re-reading raw TSVs.
- Strictly read-only review; no external URLs fetched, no Git commands run, no app execution.