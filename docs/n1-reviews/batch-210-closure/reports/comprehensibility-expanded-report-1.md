## Snapshot
- Frozen snapshot: `8e681945b0c762b3504be9428eb998f1834bc587` (unpublished)
- Integrated base: `1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359`
- Selection base: `5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873`
- Content version: `8a2225bdb5d1b89f`
- Exact manifest SHA-256: `db4da3b809aa1ac5edeab1a0a8d21e6b1e9bbbb0041f1d4615f3bb7d1946b0d4` (verified in `b210-mechanical-8e681945b0c7\native-type-report-01.txt`)

## Scope
- **Assigned facets:** Comprehensibility + separate Scoped coverage verdict (read-only, strictly serial). Correctness and Consistency remain UNASSIGNED.
- **Exposed response model:** `gemini-4-neon` (Gemini 4 Neon, exposed in runtime `<model_information>`).
- **Fresh source/packet reads (`8e681945b0c7` / `8a2225bdb5d1b89f`):**
  - `b210-packet-8e681945b0c7`: `snapshot.txt`, `inventory.json` (lines 1–200 + directory listing), `revision-from-initial-01.txt`, `revision-from-initial-02.txt` (complete whole-scope diff from `bb68643ca658`, covering all 10 new/changed articles), `primary-01.txt` (complete 8 primary JMdict families including `1180480` 押印 and `1459700` 捺印), `source-publisherObservations-01.txt` (including `reviewSealPeers`), `reused-01.txt` (lines 1–80, full `kanji/印.md`).
  - `b210-mechanical-8e681945b0c7`: `snapshot.txt`, `native-type-report-01.txt` (lines 1–200, target metadata for all seal peers and changed words).
  - `b210-author-v3-render`: `results.json` (lines 1–120).
- **Carried source reads (`bb68643ca658` / `ae1dc7be3dcf87fb`, unchanged in `revision-from-initial-*`):**
  - 11 unchanged articles: `kanji/名.md`, `kanji/捷.md`, `kanji/敏.md`, `kanji/斐.md`, `kanji/於.md`, `kanji/正.md`, `kanji/然.md`, `words/惇厚.md`, `words/敏捷.md`, `words/斐然.md`, `words/正義の名において.md`; plus unchanged rubric/contract/disposition files (`comprehension-agent-01.txt`, `rubric-01.txt`, `review-contract-01.txt`, `n1-contract-01.txt`, `scope-readingDispositions-01.txt`).
- **Fresh pixel inspection (`b210-author-v3-render`, `8a2225bdb5d1b89f`) — 25/54 individual PNGs covering all 10 new/changed articles (no contact sheets used):**
  - Desktop 1280px (10): `desktop-00.png` (印), `desktop-02.png` (押), `desktop-04.png` (捺), `desktop-06.png` (敦), `desktop-11.png` (義), `desktop-13.png` (押す), `desktop-14.png` (押印), `desktop-15.png` (押捺), `desktop-16.png` (捺印), `desktop-20.png` (速い).
  - Mobile 390px (10): `mobile-00.png`, `mobile-02.png`, `mobile-04.png`, `mobile-06.png`, `mobile-11.png`, `mobile-13.png`, `mobile-14.png`, `mobile-15.png`, `mobile-16.png`, `mobile-20.png`.
  - Mobile table-right-edge 390px (5): `mobile-00-table-00.png`, `mobile-02-table-00.png`, `mobile-04-table-00.png`, `mobile-06-table-00.png`, `mobile-11-table-00.png`.
  - **Visual result:** All 25 captures bind `8a2225bdb5d1b89f`; kanji reading-table rows/labels align cleanly; all 5 changed/new kanji mobile right edges are fully reachable with no clipping; Japanese glyphs (including `卩`, `崇`, `捺`, `印`, `押`) are crisp; prose wraps cleanly at 390px.
- **Carried pixel inspection (`b210-author-v2-render`, `ae1dc7be3dcf87fb`) — 11 unchanged articles:**
  - Carried from `ae1dc7be3dcf87fb` (29 individual PNGs: 11 desktop, 11 mobile, 7 mobile table-right-edge for `名`, `捷`, `敏`, `斐`, `於`, `正`, `然`, `惇厚`, `敏捷`, `斐然`, `正義の名において`). The 29 corresponding `8a2225bdb5d1b89f` re-renders of those 11 unchanged articles were not re-opened.

## Reconciliation of Earlier Findings (`bb68643ca658` → `8e681945b0c7`)
1. **Earlier Finding #1 (`words/押す.md:45`, missing inline kana on `[押捺](押捺.md)` on N5 card): RESOLVED.**
   - Updated line (`words/押す.md:45`) now supplies inline kana for all three unfamiliar compounds: `[押捺](押捺.md) (おうなつ), [押印](押印.md) (おういん), and [捺印](捺印.md) (なついん)`, and preserves the one-way Type-quiz asymmetry cleanly. No regression.
2. **Earlier Finding #2 (`kanji/義.md:53`, `## Notes` bullet 1 claiming to list "The other kanji in the common words" while omitting `正` and `名` from newly added `正義の名において`): RESOLVED.**
   - Updated line (`kanji/義.md:53`) now reads `Other kanji in these examples include [主](主.md), ...`, removing the exhaustive claim and eliminating the list-vs-note mismatch. No regression.

## Verdicts (21 Article Scopes)

| # | Article | Kind | Source / Pixel basis | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| 00 | `kanji/印.md` | retained (new delta) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 01 | `kanji/名.md` | retained (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 02 | `kanji/押.md` | retained (changed) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 03 | `kanji/捷.md` | new (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 04 | `kanji/捺.md` | new (changed) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 05 | `kanji/敏.md` | retained (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 06 | `kanji/敦.md` | new (changed) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 07 | `kanji/斐.md` | new (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 08 | `kanji/於.md` | new (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 09 | `kanji/正.md` | retained (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 10 | `kanji/然.md` | retained (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 11 | `kanji/義.md` | retained (changed) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 12 | `words/惇厚.md` | retained (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 13 | `words/押す.md` | retained (changed) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 14 | `words/押印.md` | new (fresh peer) | Fresh `8e681945b0c7` | NEEDS FIX | CLEAN |
| 15 | `words/押捺.md` | new (changed) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 16 | `words/捺印.md` | new (fresh peer) | Fresh `8e681945b0c7` | CLEAN | CLEAN |
| 17 | `words/敏捷.md` | new (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 18 | `words/斐然.md` | new (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 19 | `words/正義の名において.md` | new (unchanged) | Carried `bb68643ca658` | CLEAN | CLEAN |
| 20 | `words/速い.md` | retained (changed) | Fresh `8e681945b0c7` | CLEAN | CLEAN |

*(Correctness and Consistency: UNASSIGNED.)*

## Findings

### 1. MINOR — Comprehensibility — `words/押印.md:35`
- **Exact claim:** `The dictionary example includes signing, so do not teach that 押印 excludes a handwritten signature.`
- **Learning impact:** "do not teach" is author/curriculum-instruction voice leaked into a learner-facing card. An English-speaking learner reading the card is studying Japanese, not authoring or teaching a lesson, so the phrasing reads as an internal review note rather than direct usage guidance.
- **Remedy:** Recast in learner-facing voice, e.g.: `The dictionary example includes signing, so do not assume that 押印 excludes a handwritten signature.` (or `The dictionary example includes signing; 押印 does not exclude a handwritten signature.`).
- **Evidence:** `revision-from-initial-01.txt` (`words/押印.md:35`); `b210-author-v3-render\mobile-14.png` (visible in rendered `## Distinctive meaning`).
- **Confidence:** High.

## Optional
- None. Both fresh seal peers (`押印`, `捺印`) and the updated `押捺` and `速い` cards clearly teach attachment (`する`, `に`, `て`), pronunciation (`オウ + イン` long vowel; `ナツ + イン`), action vs implement (`判子`) vs resulting mark (`印`) vs mental impression (`印象`), `押なつ` spelling vs `If using なつ, write 捺` Type cue, and `速` Type cue without overclaiming.

## Limits
- **Renderer scope:** Captures render GFM + local CSS in headless Edge at 1280×900 and 390×844; this provides browser layout, wrapping, glyph, and table-reachability evidence only, not native Android WebView/Compose or physical-device font verification.
- **Runtime harness image window:** All 25 fresh `8a2225bdb5d1b89f` captures were opened and inspected serially as each arrived; because the chat runtime retains only a rolling window of the most recent image payloads in serialized context (evicting earlier images with a 10-image limit placeholder), the final 7 captures (`mobile-14.png`, `desktop-15.png`, `mobile-15.png`, `desktop-16.png`, `mobile-16.png`, `desktop-20.png`, `mobile-20.png`) remain attached in active context at report time.
- **Carried unchanged scope:** The 11 articles with empty diffs in `revision-from-initial-*` carry their `bb68643ca658` / `ae1dc7be3dcf87fb` text and pixel coverage rather than a redundant fresh re-read of the 29 unchanged `8a2225bdb5d1b89f` re-renders.
- **Type report boundary:** Visible Type cues were reviewed as learner teaching against `native-type-report-01.txt` metadata; native Android runtime/quiz correctness is not certified from prose alone.
- **Blindness / certification:** Peer facet reports and author adjudication remain withheld; `CLEAN` means no actionable Comprehensibility or Scoped coverage defect was established within the reviewed scope, not exhaustive certification.