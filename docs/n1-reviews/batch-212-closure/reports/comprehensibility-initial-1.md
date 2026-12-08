B212 Blind R1 Comprehensibility & Scoped-Coverage Review
Candidate: `bac2bbe339968548cf51a8fd91299f343bec41f3` (base `55bedc330a7a29e254e796ed8a055145e7449ea9`)
Response model: `gemini-4-neon` (Gemini 4 Neon)

### Per-article verdicts

| Article | Scope | Comprehensibility (assigned facet) | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/晋.md` | Full | CLEAN | CLEAN |
| `kanji/智.md` | Full | NEEDS FIX | CLEAN |
| `words/西晋.md` | Full | CLEAN | CLEAN |
| `kanji/西.md` | Changed passages + direct interactions | CLEAN | CLEAN |
| `words/叡知.md` | Changed passages + direct interactions | CLEAN | CLEAN |

### Findings

1. **`kanji/智.md:42` — Internal pipeline jargon in learner-facing Notes (Comprehensibility: NEEDS FIX)**
   - **Location:** `kanji/智.md`, line 42 (`## Notes`): `"The frozen character entry has no kun readings."`
   - **Learner impact:** An English-speaking learner reading the card sees `"frozen character entry"` with no context for what `"frozen"` means in the app (unlike the `Metadata:` footer at line 44, where `"frozen 2026-11-02"` explicitly qualifies the KANJIDIC2 snapshot). It reads as leaked authoring/pipeline jargon or a locked UI state.
   - **Remedy:** Replace with plain learner-facing wording, e.g. `"KANJIDIC2 lists no kun readings for 智."` (consistent with `kanji/叡.md`) or `"This card teaches no kun readings."`
   - **Evidence:** Direct read of `kanji/智.md:42,44` in `02-articles.txt`, compared against `kanji/晋.md:42,44` and `kanji/叡.md:33` (`06-dependencies.txt`).
   - **Confidence:** High.

### Article-by-article assessment

- **`kanji/晋.md` (CLEAN / CLEAN)**
  - Immediately separates the "go forward" sense (`晋山 (しんざん)`) from the Chinese state/dynasty name *Jin* (`晋 (しん)`) and explicitly guards against misreading `西晋` as "advance west" (lines 23–25).
  - Reading allocation is clear and complete: `シン` is quizzed and anchored by `[西晋](../words/西晋.md) せいしん` with explicit sound attribution (`晋 supplies しん`, line 31); `すす.む` is marked `kun, source-only`, cites Kanjipedia's `晋む (すすむ)`, and redirects learners to `[進む](../words/進む.md)` for everyday progress (matching `words/進む.md`'s work-progress example, line 32).
  - `西晋` is an appropriate navigable support from the small 9-entry untagged `晋` family (`07-family-index.json`, `families-*.xml`), contrasted with `東晋 (とうしん)` (line 36). Visual comparisons cover all three distractors (`普`, `並`, `曹`) with concrete stroke/shape cues (line 40), and Grade 9 is explained clearly (line 42).
  - Pixels (`desktop-00.png`, `mobile-00.png`, `mobile-00-table-00.png`): legible, clean wrapping at 390px, right-edge table crop unclipped.

- **`kanji/智.md` (NEEDS FIX / CLEAN)**
  - Meaning, shape mnemonic (`知` over `日`-shaped box, clarifying it is not a sun etymology, line 26), reading decomposition (`[叡](叡.md) supplies えい; 智 supplies ち in **this spelling**. In 叡知 it is 知 that writes ち.`, line 32), and spelling-variant guidance (`叡智` vs headword `叡知` vs `英知`, lines 24, 36) are clear and prevent learner confusion when following the `[叡智](../words/叡知.md)` link.
  - Notes distinguish `智` vs `知` (`知る`), give concrete visual cues for all three distractors (`短`, `矢`, `医`, line 40), and clarify that Kanjipedia's `ちえ`/`さとい` are not readings for `叡智` (line 42).
  - Scoped coverage is CLEAN: the single KANJIDIC2 reading `チ` is covered via the reused `words/叡知.md` support (no `智` spelling in the 95-family set carries a JMdict priority tag; `families-*.xml`), with clear bidirectional navigation and spelling guidance. Only the `"frozen character entry"` phrasing at line 42 needs fixing for comprehensibility.
  - Pixels (`desktop-01.png`, `mobile-01.png`, `mobile-01-table-00.png`): legible, clean wrapping, right-edge table crop unclipped.

- **`words/西晋.md` (CLEAN / CLEAN)**
  - Clearly defines Western Jin as the earlier period of China's Jin dynasty and frames practical reading/museum context (line 15).
  - Both example sentences (lines 17–18) have accurate, complete kana readings (`はくぶつかんで、せいしんのじだいにつくられたつぼをみた。`; `ねんぴょうには、せいしんのあとにとうしんがのっている。`), natural Japanese, and faithful English translations that reinforce period vs. place and the `西晋` → `東晋` sequence.
  - Kanji breakdown links `[西](../kanji/西.md)` (セイ) and `[晋](../kanji/晋.md)` (シン), separates Japanese `せいしん` from English *Western Jin*, and explains `晋` vs. traditional `晉` alongside `typing_hint: 晋` (lines 8, 22–24; consistent with `08-type.txt`).
  - Synonyms/antonyms and Distinctive meaning clearly distinguish `晋`, `西晋`, and `東晋` (successive periods/capitals `洛陽 (らくよう)` and `建康 (けんこう)`, not western China or antonyms, lines 28, 32).
  - Pixels (`desktop-04.png`, `mobile-04.png`): clean and legible at both viewports.

- **`kanji/西.md` (changed passages + direct interactions: CLEAN / CLEAN)**
  - Added `[西晋](../words/西晋.md) せいしん (Western Jin)` to the `セイ` row (line 28), `- [西晋](../words/西晋.md) せいしん — Western Jin, a period of Chinese history` to `## Common words` (line 38), and scoped JMdict metadata (line 46). Reading allocation (`セイ`), concise English gloss for N5 readers, and reciprocal link are clear and consistent with the surrounding card.
  - **Inherited pre-existing defect (out of scope, not a B212 regression):** untouched line 29 (`| サイ | on | 関西 かんさい, 西日本 にしにほん, 西国 さいごく |`) places kun-reading `西日本 にしにほん` in the `サイ` on-reading row; verified unchanged in `03-retained.diff`.
  - Pixels (`desktop-02.png`, `mobile-02.png`, `mobile-02-table-00.png`): clean; the added `西晋 せいしん (Western Jin)` wraps naturally and is unclipped in the mobile right-edge table crop.

- **`words/叡知.md` (changed passages + direct interactions: CLEAN / CLEAN)**
  - Added paragraph at line 27 under `## How the kanji combine` links `[智](../kanji/智.md)`, explains `智`'s meaning and `ち` reading in `叡智`, and states that this card's typing prompt expects `叡知` (with `知` at the end), aligning cleanly with `typing_hint` (line 8), `## Meaning` (line 17), `## Distinctive meaning` (line 37), `kanji/智.md`, and `08-type.txt`.
  - Pixels (`desktop-03.png`, `mobile-03.png`): clean and legible at both viewports.

### Unassigned facets (not adjudicated here)
- Schema/frontmatter lint and tag contracts (note: `gate-lint.txt` reports exit 1 with errors on `phonetic-compound` tags in `kanji/晋.md` and `kanji/智.md` and unknown key `phonetic` in `kanji/智.md`, plus a warning on `kanji/智.md` -> `叡知`).
- Primary-source/etymology verification against external publisher pages, stroke JSON geometry, and quiz-pool/distractor/selector safety mechanics.

### Actual reads, carried evidence, and limitations
- **Fresh text/data reads (blind packet `b212-bac2bbe33996-blind`):** `00-readme.txt`, `01-snapshot.json`, `02-articles.txt` (all 5 articles complete), `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `06-dependencies.txt`, `07-family-index.json`, `08-type.txt`, `12-gate-exits.json`, `13-render.json`, `gate-audit.txt`, `gate-grammar.txt`, `gate-lint.txt`, `gate-reading_exposure.txt`, plus `grep` over `families-01.xml`..`families-03.xml` for `ke_pri` and `晋`/`智` headwords.
- **Fresh pixel reads (`b212-bac2bbe33996-render`):** all 13 captures inspected directly — `desktop-00.png`..`desktop-04.png`, `mobile-00.png`..`mobile-04.png`, `mobile-00-table-00.png`, `mobile-01-table-00.png`, `mobile-02-table-00.png`.
- **Carried evidence:** None from prior rounds; packet gate/typing witness files (`08-type.txt`, `12-gate-exits.json`, `gate-*.txt`) were read as supplied rather than re-executed.
- **Limitations:** Render captures are local Python-Markdown + Playwright headless Edge previews, not native Android UI or physical device runs. External publisher URLs were not live-fetched in this pass. No publisher entries or examples were copied.