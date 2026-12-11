Snapshot: a870776226caada6fad347052cb1a1ea1fd79057
Reviewer model: Gemini 4 Neon (gemini-4-neon)
Review scope: B231 R1 independent read-only comprehensibility and scoped-coverage review (base `b3024d7ec3f3d5b2a1b3d9cb1ef75f6383d67131`, contentVersion `ecfaabb7a0f97946`)

## Per-path verdicts (19 paths)

### Full new articles (13)
| Path | Comprehensibility | Scoped coverage |
| --- | --- | --- |
| `kanji/萌.md` | CLEAN | CLEAN |
| `kanji/萩.md` | CLEAN | CLEAN |
| `kanji/葵.md` | CLEAN | CLEAN |
| `kanji/蒼.md` | CLEAN | CLEAN |
| `kanji/蓮.md` | CLEAN | CLEAN |
| `words/萌芽.md` | NEEDS FIX | CLEAN |
| `words/萌える.md` | CLEAN | CLEAN |
| `words/秋萩.md` | CLEAN | CLEAN |
| `words/葵.md` | CLEAN | CLEAN |
| `words/山葵.md` | CLEAN | CLEAN |
| `words/蒼白.md` | CLEAN | CLEAN |
| `words/蓮.md` | CLEAN | CLEAN |
| `words/蓮華.md` | CLEAN | CLEAN |

### Retained articles — changed passages & direct interactions only (6)
| Path | Comprehensibility | Scoped coverage |
| --- | --- | --- |
| `kanji/山.md` | CLEAN | CLEAN |
| `kanji/白.md` | CLEAN | CLEAN |
| `kanji/秋.md` | CLEAN | CLEAN |
| `kanji/芽.md` | CLEAN | CLEAN |
| `kanji/華.md` | CLEAN | CLEAN |
| `words/芙蓉.md` | CLEAN | CLEAN |

## Actionable findings

### 1. `words/萌芽.md` — Missing particle `が` in example sentence kana reading
- **Passage:** Under `## Meaning`, second bullet:
  `- この時代には、すでに民主主義の萌芽が見られる。 (このじだいには、すでにみんしゅしゅぎのほうがみられる。) — The first signs of democracy can already be seen in this period.`
- **Learning impact:** The Japanese sentence contains `萌芽が見られる` (`ほうが` + subject particle `が` + `みられる`), but the parenthetical reading omits the particle `が` (`ほうがみられる` instead of `ほうががみられる`). An English-speaking learner reading the kana gloss alongside the kanji can misread `萌芽` as `ほう` (treating the single `が` as the particle) or misread the clause grammar as missing `が`.
- **Evidence:** `02-articles-03.txt` (`words/萌芽.md`, `## Meaning`, bullet 2) and rendered captures `desktop-14.png` / `mobile-14.png`; JMdict entry 1603340 (`05-relevant-families-01.xml`) confirms `萌芽` is read `ほうが`.
- **Remedy:** Change `(このじだいには、すでにみんしゅしゅぎのほうがみられる。)` to `(このじだいには、すでにみんしゅしゅぎのほうががみられる。)`.
- **Severity:** Medium
- **Confidence:** High

## Optional suggestions (non-blocking)
- `words/萌芽.md`: `邦画` is an existing deck card (`installed-stdout.tsv` shows `邦画` present) and could be linked in `## Distinctive meaning` (`[邦画](邦画.md)`) for consistency with `[燃える](燃える.md)` in `words/萌える.md` and `[青い](青い.md)` in `words/葵.md`. Similarly, adding a brief spelling-exercise sentence ("In the spelling exercise, write 萌芽...") would match the other seven new word articles (`typing_hint: Not 邦画 or 方が` already covers the actual Type prompt).
- `words/蓮.md`: `斜` is an existing deck card (`installed-stdout.tsv` shows `斜` present) and could optionally be linked in `## Distinctive meaning` (`[斜](斜.md)`).

## Exact read and visual coverage
- **Shared read list (read in exact order, one direct view per response, full contents):**
  - `-blind\shared-read-list.json`
  - `01-snapshot.json`
  - `02-articles-01.txt` (`kanji/萌.md`, `kanji/萩.md`)
  - `02-articles-02.txt` (`kanji/葵.md`, `kanji/蒼.md`)
  - `02-articles-03.txt` (`kanji/蓮.md`, `words/萌芽.md`, `words/萌える.md`)
  - `02-articles-04.txt` (`words/秋萩.md`, `words/葵.md`, `words/山葵.md`, `words/蒼白.md`)
  - `02-articles-05.txt` (`words/蓮.md`, `words/蓮華.md`, `kanji/山.md`, `kanji/白.md`)
  - `02-articles-06.txt` (`kanji/秋.md`, `kanji/芽.md`, `kanji/華.md`)
  - `02-articles-07.txt` (`words/芙蓉.md`)
  - `03-retained.diff`
  - `04-declarations.json`
  - `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `05-relevant-families-03.xml`
  - `06-publisher-evidence.json` (lines 1–250, 251–550, 551–EOF)
- **Type-response evidence consulted:**
  - `-type-r1\installed-stdout.tsv`
  - `-type-r1\without-target-declarations-stdout.tsv`
- **Render metadata & visual captures inspected directly:**
  - `-render\results.json` (lines 1–400, 401–850, 851–EOF)
  - Desktop captures: `desktop-00.png` through `desktop-18.png` (all 19)
  - Mobile captures: `mobile-00.png` through `mobile-18.png` (all 19)
  - Mobile table right-edge captures: `mobile-00-table-00.png` through `mobile-09-table-00.png` (all 10)
  - Visual finding: all 19 articles render cleanly on desktop and mobile viewports with intact links, headings, lists, and scrollable kanji reading tables; no layout or clipping defects observed.

## Limits
- Rendered captures are local Playwright/Edge HTML renders (Python-Markdown with local responsive CSS), not native Android WebView or physical phone renders.
- Review is read-only against the B231 R1 blind packet (`a870776226caada6fad347052cb1a1ea1fd79057`); no Git commands, live external dictionary fetches, or runtime Android quiz executions were performed.
- On the 6 retained articles (`kanji/山.md`, `kanji/白.md`, `kanji/秋.md`, `kanji/芽.md`, `kanji/華.md`, `words/芙蓉.md`), only changed passages and direct interactions with B231 were judged.