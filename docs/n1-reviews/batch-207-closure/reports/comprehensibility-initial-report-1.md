## Snapshot
- Signed commit: `832e38bf973109d7bbac23b803214bafc272ffe8` (unpublished)
- Base: `b9228b49c381aa1ddbd9478e49e4d9996cbe5420`
- Content version: `494c5621c64b6a0a`

## Scope
- Assigned facets: **COMPREHENSIBILITY** (primary) and **SCOPED COVERAGE** (assessed separately). Unassigned facets (correctness, consistency/quiz safety) are not reviewed or certified.
- Articles reviewed:
  - 11 complete new articles (`common-01.txt`, `common-02.txt`, plus `kanji-嵩.md` for line verification): `kanji/尭.md`, `kanji/峻.md`, `kanji/嵩.md`, `kanji/嶺.md`, `kanji/巌.md`, `words/分水嶺.md`, `words/尭尭.md`, `words/峻別.md`, `words/嵩.md`, `words/嵩む.md`, `words/巌壁.md`.
  - 6 retained articles (`reused-01.txt`, diffed via `changed-ignore-cr-01.txt`), reviewed for their changed passages and interactions with surrounding teaching only (unchanged teaching is not recertified): `kanji/分.md`, `kanji/別.md`, `kanji/壁.md`, `kanji/水.md`, `words/岩.md`, `words/峰.md`.
- Supporting packet files read in full: `snapshot.txt`, `rubric-01.txt`, `comprehension-agent-01.txt`, `format-01.txt`, `frozen-01.txt`, `primary-01.txt`, `dictionary-index-01.txt`, `source-publisherObservations-01.txt` (carried author observations, not fresh web retrieval); mechanical supplement `snapshot.txt` and `render-locations-01.txt`.
- Omitted packet files: remaining 139 non-primary dictionary family entries (`families-*.txt`), 97 comparison articles (`comparison-*.txt`), unfiltered metadata catalogs (`catalog-*.txt`), and mechanical test/harness logs (outside assigned comprehensibility/scoped-coverage review).
- Images actually inspected (14 of 44, mobile `390x844` GFM/headless-Edge captures):
  - `b207-author-v3-render\mobile-03.png` and `mobile-03-table-00.png` (`kanji/尭.md`)
  - `b207-author-v3-render\mobile-04.png` and `mobile-04-table-00.png` (`kanji/峻.md`)
  - `b207-author-v3-render\mobile-05.png` and `mobile-05-table-00.png` (`kanji/嵩.md`)
  - `b207-author-final-render\mobile-00.png` and `mobile-00-table-00.png` (`kanji/嶺.md`)
  - `b207-author-v3-render\mobile-07.png` and `mobile-07-table-00.png` (`kanji/巌.md`)
  - `b207-author-v3-render\mobile-02.png` and `mobile-02-table-00.png` (`kanji/壁.md`)
  - `b207-author-v3-render\mobile-10.png` (`words/尭尭.md`)
  - `b207-author-v3-render\mobile-11.png` (`words/岩.md`)
  - Omitted: all 17 desktop `1280x900` captures, mobile captures for `kanji/分.md`, `kanji/別.md`, `kanji/水.md` (no table changes), and mobile captures for the remaining 9 word articles (no tables).
- Evidence provenance: fresh local reads of all 17 Markdown articles, frozen KANJIDIC2 metadata (`frozen-01.txt`), primary JMdict entries (`primary-01.txt`), and 14 rendered PNGs; carried evidence for `source-publisherObservations-01.txt` (KanjiPedia/Daijisen/字通 paraphrases, no fresh web fetch).
- Execution/response model exposed to reviewer: `Gemini 4 Neon` (model ID `gemini-4-neon`, exposed in runtime `<model_information>`).

## Verdicts
Unassigned facets (correctness, consistency/quiz safety) are intentionally omitted.

| Article | Scope | COMPREHENSIBILITY | SCOPED COVERAGE |
| --- | --- | --- | --- |
| `kanji/尭.md` | Full new | CLEAN | CLEAN |
| `kanji/峻.md` | Full new | CLEAN | CLEAN |
| `kanji/嵩.md` | Full new | NEEDS FIX | CLEAN |
| `kanji/嶺.md` | Full new | CLEAN | CLEAN |
| `kanji/巌.md` | Full new | CLEAN | CLEAN |
| `words/分水嶺.md` | Full new | CLEAN | CLEAN |
| `words/尭尭.md` | Full new | CLEAN | CLEAN |
| `words/峻別.md` | Full new | CLEAN | CLEAN |
| `words/嵩.md` | Full new | CLEAN | CLEAN |
| `words/嵩む.md` | Full new | CLEAN | CLEAN |
| `words/巌壁.md` | Full new | CLEAN | CLEAN |
| `kanji/分.md` | Retained diff only | CLEAN | CLEAN |
| `kanji/別.md` | Retained diff only | CLEAN | CLEAN |
| `kanji/壁.md` | Retained diff only | CLEAN | CLEAN |
| `kanji/水.md` | Retained diff only | CLEAN | CLEAN |
| `words/岩.md` | Retained diff only | CLEAN | CLEAN |
| `words/峰.md` | Retained diff only | CLEAN | CLEAN |

## Findings

1. **Minor | COMPREHENSIBILITY | `kanji/嵩.md:48`**
   - **Claim & learning impact:** `The source's "grow worse" association can fit unwelcome increases, such as growing debt. It does not make "become worse" the translation of every occurrence of 嵩.` Neither `"grow worse"` nor an antecedent for `"The source's"` appears anywhere earlier in the article (it refers back to backend KANJIDIC2 `meanings: ["be aggravated", "grow worse", "grow bulky", "swell"]` in `frozen-01.txt`, while the body has cited both KanjiPedia and JMdict). An English-speaking learner reading the card on a phone sees a dangling internal reference to an unshown gloss and cannot tell which dictionary says `"grow worse"` or why it is being qualified.
   - **Remedy:** Make the note self-contained by naming the dictionary context explicitly, e.g.: `Some kanji dictionaries (such as KANJIDIC2) also gloss 嵩 as "grow worse," which fits unwelcome increases like growing debt; that does not make "become worse" the translation of every occurrence of 嵩.`
   - **Evidence:** Direct read of `kanji/嵩.md` (lines 1–52, via `common-01.txt` and `kanji-嵩.md`) and `frozen-01.txt` (sourceRow 292).
   - **Confidence:** High.

## Optional
- `kanji/尭.md:25`: Names `堯` as a "meaning-and-sound compound" of `兀` and `垚` without identifying `垚` as the sound component (noted in `source-publisherObservations-01.txt`). Clarifying `sound component 垚` would align the sentence with `meaning-and-sound compound`.
- `kanji/嶺.md:25`: Adding `(リョウ)` after `[領](領.md)` would immediately show learners why `嶺` carries the source-only on reading `リョウ` while `分水嶺` uses `レイ`.
- `kanji/峻.md:33`: `search-only spelling` is JMdict terminology (`sK`); although the following sentence makes the practical rule clear, a brief plain-English gloss (e.g., `listed only for lookup`) could help lower-level readers.

## Limits
- Consequential unresolved questions: none within COMPREHENSIBILITY or SCOPED COVERAGE.
- Rendering scope: Inspected 14 of 44 headless-Edge/GFM PNGs (all 5 new kanji cards + `kanji/壁.md` with their mobile table-right-edge captures, plus `words/尭尭.md` and `words/岩.md`). All inspected mobile tables wrap cleanly and retain row alignment across the horizontal scroll, and no text is clipped. Desktop captures and the remaining 11 mobile captures were not visually inspected; headless Edge + GFM CSS does not certify Android reader rendering, device fonts, or accessibility.
- Source scope: Publisher observations (`source-publisherObservations-01.txt`) were treated as carried evidence without fresh web retrieval; 139 non-primary dictionary families and 97 comparison articles were not read in full because no comprehensibility or scoped-coverage issue required them.
- Unassigned facets: Correctness, quiz safety, manifest/archive integrity, and cross-corpus consistency were not reviewed.