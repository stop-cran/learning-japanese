Independent Comprehensibility & Scoped-Coverage Review — B228 R1
Candidate: `70bf8e161a9f0e37cb444b3ff32950fefe55e9bd` (base `7db53a24dc9c4f243af9ab7f7a32b38c02bfcff4`)
Reviewer model: Gemini 4 Neon (`gemini-4-neon`)

## Verdicts by Path (13)

### New articles (full review)
| Path | Comprehensibility | Scoped Coverage |
| --- | --- | --- |
| `kanji/肇.md` | CLEAN | CLEAN |
| `kanji/胤.md` | NEEDS FIX | CLEAN |
| `kanji/脩.md` | CLEAN | CLEAN |
| `kanji/脹.md` | CLEAN | CLEAN |
| `words/肇国.md` | CLEAN | CLEAN |
| `words/落胤.md` | CLEAN | CLEAN |
| `words/束脩.md` | CLEAN | CLEAN |
| `words/膨張.md` | CLEAN | CLEAN |

### Retained articles (changed passages & direct interactions only)
| Path | Comprehensibility | Scoped Coverage |
| --- | --- | --- |
| `kanji/国.md` | CLEAN | CLEAN |
| `kanji/張.md` | CLEAN | CLEAN |
| `kanji/束.md` | CLEAN | CLEAN |
| `kanji/膨.md` | CLEAN | CLEAN |
| `kanji/落.md` | CLEAN | CLEAN |

---

## Actionable Findings

### 1. `kanji/胤.md` — Incorrect spatial description of `幺` relative to `月`
- **Passage:** `## Notes`, paragraph 1:
  > `In 胤, look for a single 幺 beside 月, framed by a stroke on each side.`
- **Learning impact:** Tells an English-speaking learner to look for `幺` placed horizontally beside `月`, which directly contradicts the actual glyph and misguides visual recognition and look-alike discrimination (against `胃`, `幽`, `胸`).
- **Evidence:** Direct inspection of the rendered glyph `胤` (U+80E4) in `desktop-04.png` and `mobile-04.png` confirms `幺` is stacked vertically **above** `月`, framed by `丿` on the left and `乚` on the right.
- **Remedy:** Change `"a single 幺 beside 月"` to `"a single 幺 above 月"` (or `"a single 幺 stacked above 月"`).
- **Severity:** Medium
- **Confidence:** High

---

## Optional Suggestions (Non-blocking)

1. **`kanji/脩.md` (`## Notes`):** `"Type 修 for 修める and 修理, and 脩 for 束脩."` — adding reading and gloss for `修理` (`修理 しゅうり, "repair"`) would make the note self-contained for learners unfamiliar with `修理`.
2. **`words/落胤.md` (`## Meaning`) & `words/肇国.md` (Metadata):** Both include verbatim Japanese Kanjipedia definitions (for 落胤, a child a man of high rank had by a woman other than his lawful wife, also called おとしだね; for 肇国, founding or establishing a country for the first time) without inline translations. [Publisher text paraphrased for redistribution; the reviewer's original report repeated both definitions verbatim.] Both are already paraphrased nearby, so comprehension is not blocked, but adding a brief gloss or keeping raw Japanese quotes in metadata would read more cleanly for English-speaking learners.
3. **`kanji/張.md` (`## Notes`, bullet 1):** Lists partner kanji for `主張`, `出張`, `威張る`, `拡張`, and `緊張` without adding `膨` for the newly added `膨張` (already linked and glossed in `## Readings`, so coverage is complete).

---

## Read & Visual Coverage

- **Blind packet (read in exact order, full contents):**
  - `-blind\shared-read-list.json`
  - `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `02-articles-04.txt`, `02-articles-05.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json`
  - Additional blind files read: `07-strokes.json`, `family-index.json`
- **Type quiz evidence read:**
  - `-type-r1\installed-stdout.tsv`
  - `-type-r1\without-target-declarations-stdout.tsv`
  - Verified actual Type grading and `typing_hint` alignment for `肇国`, `落胤`, `束脩`, and `膨張` (including `膨脹` -> `Wrong` with hint `弓 in the second kanji, not 月`, and `束修` -> `Wrong` with hint `second kanji has 月, not 彡`).
- **Visual inspection:**
  - `-render\results.json`
  - All 13 desktop captures: `desktop-00.png` through `desktop-12.png`
  - All 13 mobile captures: `mobile-00.png` through `mobile-12.png`
  - All 9 scrolled mobile table captures: `mobile-00-table-00.png` through `mobile-08-table-00.png`
  - No layout breakage, clipped cells, broken headings, or horizontal overflow beyond the scrollable table containers observed.

## Limits

- Read-only review of the B228 R1 blind packet, Type output TSVs, and local Playwright/Edge browser captures (`Python-Markdown` + local CSS); not native Android rendering or device testing.
- External dictionary URLs linked in metadata were not fetched live; dictionary verification relied on the pinned JMdict XMLs, `family-index.json`, `04-declarations.json`, and `06-publisher-evidence.json` in the packet.
- Retained articles (`国`, `張`, `束`, `膨`, `落`) were judged strictly on their changed passages and direct interactions with B228 additions.