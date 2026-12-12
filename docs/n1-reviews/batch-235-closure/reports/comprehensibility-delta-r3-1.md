Snapshot: 2082185e3ef578a18e740e98d86f69454aa8dec6
Model: Gemini 4 Neon (gemini-4-neon)

## B235 R3 Delta Recheck — Comprehensibility & Scoped Coverage

### Reconciliation of R2 Optional Items
1. **Optional 1 (`words/郁郁.md` — adverbial `郁郁と` example): Withdrawn (decline accepted).** The captured dictionaries contain no modern adverbial `郁郁と` example (only classical 16th-century examples in *Seisenban Nihon Kokugo Daijiten*). Keeping the grammar labels and `郁郁とした` is better for learner clarity than inventing a modern collocation or quoting a classical sentence.
2. **Optional 2 (`kanji/都.md` — plural `entries 1653850`): Resolved.** Updated to `entry 1653850`.
3. **Optional 3 (`words/都邑.md` — brief gloss for `tengu`): Resolved.** Added `(a tengu is a red-faced, long-nosed goblin said to live deep in the mountains)` in Meaning (matching JMdict 1438850) and `, and entry 1438850 (天狗) for the tengu` in the Dictionary line.

### Changed Passages & Render Regression Check (6 changed scopes, 9 unchanged)
- **`kanji/邑.md` (Notes):** Adding `even though it is a reading of 邑` clarifies why offering `おう` as a wrong choice is a collision; improves comprehensibility. Clean in `desktop-04.png` and `mobile-04.png`.
- **`kanji/錘.md` (Notes):** Adding `even though it is a reading of 錘` likewise makes the withheld-question explanation self-contained. Clean in `desktop-09.png` and `mobile-09.png`.
- **`kanji/銑.md` (Meaning and origin):** `the ancient Chinese dictionary *Shuowen Jiezi* (説文解字, せつもんかいじ)` reads naturally, preserves italics and readings, and matches house wording. Clean in `desktop-08.png` and `mobile-08.png`.
- **`kanji/都.md` (Notes / Metadata):** `entry 1653850` fixes singular agreement with no side effects. Clean in `desktop-06.png` and `mobile-06.png`.
- **`words/遼遠.md` (Distinctive meaning):** `Apart from their own short examples with 前途遼遠, the dictionaries quote 遼遠 from written works` resolves the tension with the card's first two short dictionary examples and reads clearly. Clean in `desktop-11.png` and `mobile-11.png`.
- **`words/都邑.md` (Meaning, Dictionary line):** The parenthetical gloss makes `"the tengu's pebbles"` immediately accessible without breaking sentence flow, and the JMdict 1438850 citation is clear. Clean in `desktop-13.png` and `mobile-13.png`.
- **Unchanged scopes (9 paths):** Confirmed byte-identical to R2 in `09-revision-bindings.json` and `08-article-delta.diff`, with unchanged front matter, reading selection, titles, typing hints, and declarations in `04-declarations.json`.

### Verdicts (All 15 Paths)
| Path | Status vs R2 | Comprehensibility | Scoped Coverage |
|---|---|---|---|
| `kanji/遼.md` | Unchanged | CLEAN | CLEAN |
| `kanji/邑.md` | Changed | CLEAN | CLEAN |
| `kanji/郁.md` | Unchanged | CLEAN | CLEAN |
| `kanji/銑.md` | Changed | CLEAN | CLEAN |
| `kanji/錘.md` | Changed | CLEAN | CLEAN |
| `words/遼遠.md` | Changed | CLEAN | CLEAN |
| `words/都邑.md` | Changed | CLEAN | CLEAN |
| `words/郁郁.md` | Unchanged | CLEAN | CLEAN |
| `words/銑鉄.md` | Unchanged | CLEAN | CLEAN |
| `words/紡錘形.md` | Unchanged | CLEAN | CLEAN |
| `kanji/形.md` (retained) | Unchanged | CLEAN | CLEAN |
| `kanji/紡.md` (retained) | Unchanged | CLEAN | CLEAN |
| `kanji/遠.md` (retained) | Unchanged | CLEAN | CLEAN |
| `kanji/都.md` (retained) | Changed | CLEAN | CLEAN |
| `kanji/鉄.md` (retained) | Unchanged | CLEAN | CLEAN |

### Actionable Findings
None.

### Optional Suggestions
None.

### Exact Material Read, Images Viewed, and Limits
- **Blind packet (`b235-2082185e3ef5-blind\`):** `shared-read-list.json`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `02-articles-04.txt`, `02-articles-05.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json`, `08-article-delta.diff`, `09-revision-bindings.json`.
- **Delta evidence (`b235-2082185e3ef5-delta-evidence\`):** `revision-sources.json`.
- **Render metadata (`b235-2082185e3ef5-render\`):** `results.json`.
- **Rendered images viewed (`b235-2082185e3ef5-render\`, 16 images directly inspected one per call):** `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`, `desktop-04.png`, `desktop-06.png`, `desktop-08.png`, `desktop-09.png`, `desktop-11.png`, `desktop-13.png`, `mobile-04.png`, `mobile-06.png`, `mobile-08.png`, `mobile-09.png`, `mobile-11.png`, `mobile-13.png`.
- **Limits:** Local browser captures (Python-Markdown with local responsive CSS in Playwright headless Microsoft Edge), not native Android app rendering; read-only review with no Git, shell commands, edits, or external fetches.