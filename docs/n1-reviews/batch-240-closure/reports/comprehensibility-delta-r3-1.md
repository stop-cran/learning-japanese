Snapshot: c7413dddc70027ccc3cd87da6c906fac3ea5d995
Model: Gemini 4 Neon (gemini-4-neon)

## Check of the Changed Passage and Renders (`kanji/勺.md`)

- **On the page:** The only change from r2 to r3 (`08-article-delta.diff`, `r2-r3.diff`, `09-revision-bindings.json`) is adding JMdict entry ID `1229610` (`汲む`, read `くむ`, verified in `jmdict-entries.xml`) to the single `Metadata:` line of `kanji/勺.md`: `entries 1324100 and 1627980.` becomes `entries 1229610, 1324100 and 1627980.` This matches the card's existing note directing learners to `[汲む](../words/汲む.md)` for the everyday verb `くむ`, stays unobtrusive at the bottom of `Notes`, and introduces no learner-facing confusion or readability regression.
- **In the renders:** Both `mobile-02.png` (390px) and `desktop-02.png` (1280px), captured at content version `695d362adbef3ffd`, render the updated `Metadata:` line cleanly with normal wrapping, intact links, and no layout or overflow issues.

## Verdicts by Path (15 Scopes)

| Path | Comprehensibility | Scoped Coverage | Basis |
| --- | --- | --- | --- |
| `kanji/勺.md` | CLEAN | CLEAN | Changed in r3 (Metadata line); re-verified |
| `kanji/只.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/只今.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/一勺.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/ただ.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `kanji/一.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `kanji/今.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/さっき.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/すぐに.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/まもなく.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/今.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/先程.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/早速.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/現在.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |
| `words/直.md` | CLEAN | CLEAN | Unchanged from r2 (`09-revision-bindings.json`); carried forward from delta-r2 |

## New Actionable Findings

None.

## Optional Suggestions

None.

## Read and Visual Coverage

**Files directly read in full (all under `<writer-files>\`):**
- `b240-c7413dddc700-blind\shared-read-list.json`
- `b240-c7413dddc700-blind\01-snapshot.json`
- `b240-c7413dddc700-blind\02-articles-01.txt`
- `b240-c7413dddc700-blind\02-articles-02.txt`
- `b240-c7413dddc700-blind\02-articles-03.txt`
- `b240-c7413dddc700-blind\02-articles-04.txt`
- `b240-c7413dddc700-blind\02-articles-05.txt`
- `b240-c7413dddc700-blind\03-retained.diff`
- `b240-c7413dddc700-blind\04-declarations.json`
- `b240-c7413dddc700-blind\05-relevant-families-01.xml`
- `b240-c7413dddc700-blind\05-relevant-families-02.xml`
- `b240-c7413dddc700-blind\06-publisher-evidence.json` (lines 1–400, 401–800, 801–1250; complete file)
- `b240-c7413dddc700-blind\08-article-delta.diff`
- `b240-c7413dddc700-blind\09-revision-bindings.json`
- `b240-c7413dddc700-delta-evidence\revision-sources.json`
- `b240-c7413dddc700-delta-evidence\jmdict-entries.xml`
- `b240-c7413dddc700-delta-evidence\r2-r3.diff`

**Rendered r3 images directly inspected (2 of 2 requested):**
- `b240-c7413dddc700-render\mobile-02.png` (`kanji/勺.md`)
- `b240-c7413dddc700-render\desktop-02.png` (`kanji/勺.md`)

## Limits (Own Checks vs. Supplied Evidence)

- **Own checks:** Direct read of all 13 r3 blind-packet files, all 3 r3 delta-evidence files (`revision-sources.json`, `jmdict-entries.xml`, `r2-r3.diff`), and both mobile and desktop r3 renders of `kanji/勺.md`. Confirmed `08-article-delta.diff` and `r2-r3.diff` contain only the `1229610` Metadata addition and `09-revision-bindings.json` lists the other 14 scopes as unchanged from r2.
- **Supplied evidence (not independently re-run):** Coordinator-reported byte-identity of the ledger and Type outputs to r2, absence of changes to titles, tags, readings, examples, links, exclusions, typing declarations, or stroke data outside the blind packet, r3 render sweep of all 15 scopes with no overflow/table/anchor failures, and r3 link check (119 local references resolved, 23 external references HTTP 200).
- **Render scope:** Captures are local browser renders of Python-Markdown HTML, not native Android WebView/device renders; renders of the 14 unchanged scopes were not re-viewed at r3.