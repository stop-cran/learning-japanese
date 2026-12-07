## Snapshot
- Frozen snapshot: `bb68643ca658ebbc8b895b06778a4246c76bdfed`
- Base/selection: `5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873`
- Content version: `ae1dc7be3dcf87fb`
- Exact manifest SHA-256: `3002cfe46fe461768bac5ca29248061165655660195cdef96a5610906d06f0b5` (from `b210-mechanical-bb68643ca658\manifest-01.txt` and `native-type-report-01.txt`)

## Scope
- **Assigned facets:** Comprehensibility (blind, read-only) + separate Scoped coverage verdict. Correctness and Consistency remain UNASSIGNED.
- **Response model:** `gemini-4-neon` (Gemini 4 Neon, exposed in runtime `<model_information>`).
- **Packet & supplement files read:**
  - `b210-packet-bb68643ca658`: `snapshot.txt`, `inventory.json`, `comprehension-agent-01.txt`, `rubric-01.txt`, `review-contract-01.txt`, `n1-contract-01.txt`, `common-01.txt`, `common-02.txt`, `changed-01.txt`, `changed-02.txt`, `reused-01.txt`, `reused-02.txt`, `primary-01.txt`, `source-publisherObservations-01.txt`, `scope-readingDispositions-01.txt`.
  - `b210-mechanical-bb68643ca658`: `snapshot.txt`, `manifest-01.txt`, `render-locations-01.txt`, `render-locations-02.txt`, `render-layout-facts-01.txt`, `render-layout-facts-02.txt`, `native-type-report-01.txt`.
  - `b210-author-v2-render`: `results.json` (complete).
- **Actual browser captures visually inspected (47/47 individual PNGs; contact sheets not used as substitutes):**
  - Desktop (1280px, 18/18): `desktop-00.png` through `desktop-17.png`
  - Mobile (390px, 18/18): `mobile-00.png` through `mobile-17.png`
  - Mobile right-scrolled table edges (390px, 11/11): `mobile-00-table-00.png` through `mobile-10-table-00.png`
  - **Visual inspection summary:** All 47 captures bind `ae1dc7be3dcf87fb`. All reading-table rows/labels align cleanly; Japanese glyphs (including `疌`, `攴`, `攵`, `阝`, `惇`, `敦`, `捷`, `捺`, `斐`, `於`) are crisp with no tofu or clipping; prose and lists wrap cleanly at 390px; all 11 mobile kanji reading tables scroll horizontally to a fully reachable, unclipped right edge.

## Verdicts (18 Article Scopes)

| # | Article | Kind | Comprehensibility | Scoped coverage |
|---|---|---|---|---|
| 00 | `kanji/名.md` | retained | CLEAN | CLEAN |
| 01 | `kanji/押.md` | retained | CLEAN | CLEAN |
| 02 | `kanji/捷.md` | new | CLEAN | CLEAN |
| 03 | `kanji/捺.md` | new | CLEAN | CLEAN |
| 04 | `kanji/敏.md` | retained | CLEAN | CLEAN |
| 05 | `kanji/敦.md` | new | CLEAN | CLEAN |
| 06 | `kanji/斐.md` | new | CLEAN | CLEAN |
| 07 | `kanji/於.md` | new | CLEAN | CLEAN |
| 08 | `kanji/正.md` | retained | CLEAN | CLEAN |
| 09 | `kanji/然.md` | retained | CLEAN | CLEAN |
| 10 | `kanji/義.md` | retained | MINOR | CLEAN |
| 11 | `words/惇厚.md` | retained | CLEAN | CLEAN |
| 12 | `words/押す.md` | retained | MINOR | CLEAN |
| 13 | `words/押捺.md` | new | CLEAN | CLEAN |
| 14 | `words/敏捷.md` | new | CLEAN | CLEAN |
| 15 | `words/斐然.md` | new | CLEAN | CLEAN |
| 16 | `words/正義の名において.md` | new | CLEAN | CLEAN |
| 17 | `words/速い.md` | retained | CLEAN | CLEAN |

*(Correctness and Consistency: UNASSIGNED.)*

## Findings

### 1. MINOR — Comprehensibility — `words/押す.md:45`
- **Issue:** The newly added Typing quiz note on this N5 card introduces the unfamiliar N1 compound `[押捺](押捺.md)` without inline kana: `**Typing quiz:** 押す is also accepted for [押捺](押捺.md)'s "affixing a seal" clue...`
- **Learning impact:** An English-speaking N5 learner encounters an unfamiliar N1 compound with no pronunciation on the card and cannot read it without clicking away (unlike `引く (ひく)`, `押さえる (おさえる)`, and `打つ (うつ)` earlier on the same card).
- **Remedy:** Add `(おうなつ)` on first mention, e.g. `押す is also accepted for the "affixing a seal" clue of [押捺](押捺.md) (おうなつ), using the seal-stamping sense above.`
- **Evidence:** `changed-01.txt:165-171` (`words/押す.md:45`); `comprehension-agent-01.txt` (unfamiliar words outside the reading table require kana).
- **Confidence:** High.

### 2. MINOR — Comprehensibility — `kanji/義.md:53` (direct interaction with added `kanji/義.md:49`)
- **Issue:** `正義の名において` was added to `## Common words` (`kanji/義.md:49`), and a new `## Readings` paragraph explains `正義 (せいぎ)`, but the first `## Notes` bullet (`kanji/義.md:53`) still states: `The other kanji in the common words are 主, "master, principal," in 主義, 意, "meaning, intention," in 意義, 務, "duties," in 義務 and 講, "lecture; association," in 講義.`
- **Learning impact:** The note claims to enumerate the other kanji in the common words immediately below `## Common words`, but omits `正` and `名` from the newly added fifth entry `正義の名において`, creating a direct list-vs-note mismatch for a learner reading straight through the card.
- **Remedy:** Either extend `kanji/義.md:53` to include `正` ("correct, proper") and `名` ("name") in `正義の名において`, or narrow its opening to `In the four two-kanji compounds, the other kanji are...`.
- **Evidence:** `changed-01.txt:130-145` (`kanji/義.md:49,53`).
- **Confidence:** High.

## Optional
- None. All 9 new articles cleanly handle attachment/form/register (`する` + `に` for `押捺`; `な`/`に`/noun for `敏捷`; `たる`/`と`/`として` + honest mention example + `章 = あや` for `斐然`; mixed-reading breakdown, `於て` vs `於いて` split, and rare-form nuance for `正義の名において`), source-only vs practiced readings, and visible Type-clue boundaries (`惇厚`, `押捺`/`押す`, `正義の名において`).

## Limits
- Browser captures render GFM + local CSS in headless Edge at 1280×900 and 390×844; this provides browser layout/wrapping/table-reachability evidence only, not native Android WebView/Compose or physical-device font verification.
- Visible Type/reading clue boundaries were checked as learner teaching against `native-type-report-01.txt` metadata; native Android app/quiz runtime correctness is not certified from prose alone.
- Author rationales, author scores, and peer facet reports were withheld for blind review; `CLEAN` means no actionable Comprehensibility or Scoped coverage defect was established within the reviewed scope, not exhaustive certification.