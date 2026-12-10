# B226 R2 Independent Comprehensibility & Scoped-Coverage Recheck

- **Candidate (R2):** `a3d56db525c7bd2747eb52b9c1c073c7b858a2dd` (prior R1 `1b3cedc5c03d73153f8608a3e15dfb76f86a7c01`, base `468eb52041cfa4993cc5e3484f0af4cb5d51b4e2`, contentVersion `16dc537d98cf7060`)
- **Scope:** Independent recheck of R1 comprehensibility finding and all six scoped verdicts. Read-only; no publication.
- **Model:** Gemini 4 Neon (`gemini-4-neon`)

## Per-Path Verdicts (R2)

| Path | Scope | R1→R2 Status | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- | --- |
| `kanji/綺.md` | New (full) | Changed | **CLEAN** | **CLEAN** |
| `kanji/綾.md` | New (full) | Changed | **CLEAN** | **CLEAN** |
| `words/綾織り.md` | New (full) | Byte-identical | **CLEAN** | **CLEAN** |
| `kanji/織.md` | Retained (changed passages & direct interactions) | Byte-identical | **CLEAN** | **CLEAN** |
| `kanji/麗.md` | Retained (changed passages & direct interactions) | Byte-identical | **CLEAN** | **CLEAN** |
| `words/きれい.md` | Retained (changed passages & direct interactions) | Changed | **CLEAN** | **CLEAN** |

---

## Disposition of R1 Actionable Finding

- **R1 Finding 1 (`words/きれい.md` — missing `typing_hint` and typing-task guidance):** **RESOLVED.**
  - `words/きれい.md` now declares `typing_hint: hiragana` in YAML frontmatter (matching `にわたって`, `ぜひ`, `ぜひとも`) and adds explicit prose in `## How the kanji combine`: *"For this card's typing exercise, use **hiragana**: 綺麗 and 奇麗 are valid spellings, but the exercise asks for きれい."*
  - Verified in `b226-a3d56db525c7-type-r2/installed-stdout.tsv`: `きれい` now emits `hiragana` in the hint column (`きれい	きれい	Exact	Exact	Exact	きれい	hiragana	present`; `綺麗` and `奇麗` are `Wrong` with `hiragana` displayed; `without-target-declarations-stdout.tsv` shows `-` when target declarations are absent).
  - Verified in `desktop-04.png` and `mobile-04.png`: the new sentence renders cleanly and legibly on both desktop and mobile.

## Assessment of R1→R2 Changes & New Issues

- **New actionable issues:** **None.**
- **`kanji/綺.md` (changed):** Moving the `[紙](紙.md)` / `[級](級.md)` visual contrast from `## Meaning and origin` into `## Notes` alongside `[綾](綾.md)` / `[陵](陵.md)` improves flow and keeps visual-distractor guidance grouped in one place. `desktop-00.png`, `mobile-00.png`, and `mobile-00-table-00.png` render cleanly with no clipping or layout defects.
- **`kanji/綾.md` (changed):** Separating `[稜](稜.md)` (mnemonic in `## Meaning and origin`) from `[陵](陵.md)` (distractor comparison in `## Notes`), clarifying `綾子 (りんず)` as *"a smooth silk satin that can be plain or patterned"*, adding `also written 言葉のあや` on `言葉の綾`, and updating `Metadata` (`Digital Daijisen, 綸子／綾子` and JMdict `1929820`) all improve clarity and source alignment. Removing redundant `綺` from `綾`'s `quiz_exclusions` leaves `uniquePairCount` at `21` (`綺` still excludes `綾`) with no learner-facing impact. `desktop-01.png`, `mobile-01.png`, and `mobile-01-table-00.png` render cleanly.
- **`words/綾織り.md`, `kanji/織.md`, `kanji/麗.md` (unchanged):** Confirmed byte-identical via `01-snapshot.json` SHA-256 `articleBindings` and `09-revision-bindings.json`. No adverse interactions with the R2 edits to `綺`, `綾`, or `きれい`.

## Remaining Optional Items (Non-Blocking)

- `kanji/綺.md`:
  1. `[奇](奇.md)` in `## Meaning and origin` remains unglossed right before `Do not translate 綺麗 as “strange beauty.”` (adding “strange” would make the warning self-contained for learners unfamiliar with `奇`).
  2. `Kanjipedia heads 綺 (あや)` in the `あや` reading row still uses lexicographical shorthand (“heads” vs “lists”).
- (R1's optional comment on `kanji/綾.md`'s `綾子 (りんず)` gloss was addressed in R2 by adding `that can be plain or patterned`.)

---

## Evidence Re-Read in R2 vs Carried from R1

- **Directly re-read in R2 (serial direct `view`, one tool per response):**
  - R2 blind packet (`b226-a3d56db525c7-blind`): `shared-read-list.json` and all 10 listed files in order (`01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `06-publisher-evidence.json`, `08-article-delta.diff`, `09-revision-bindings.json`).
  - R2 typing outputs (`b226-a3d56db525c7-type-r2`): `installed-stdout.tsv`, `without-target-declarations-stdout.tsv`.
  - R2 renders (`b226-a3d56db525c7-render`, 8 PNGs for the 3 changed pages): `desktop-00.png`, `mobile-00.png`, `mobile-00-table-00.png` (`kanji/綺.md`); `desktop-01.png`, `mobile-01.png`, `mobile-01-table-00.png` (`kanji/綾.md`); `desktop-04.png`, `mobile-04.png` (`words/きれい.md`).
- **Carried from R1 (byte-identical articles):**
  - Renders for `kanji/織.md` (`desktop-02.png`, `mobile-02.png`, `mobile-02-table-00.png`), `kanji/麗.md` (`desktop-03.png`, `mobile-03.png`, `mobile-03-table-00.png`), and `words/綾織り.md` (`desktop-05.png`, `mobile-05.png`), all inspected directly in R1 against matching SHA-256 `articleBindings`.
  - External publisher URLs remain evaluated from `05-relevant-families-01.xml` and `06-publisher-evidence.json` rather than live web fetches.

## Limits
- Local Edge captures (`Python-Markdown tables/toc; local layout, not Android`), not a live Android device/phone.
- No Git or primary checkout access; no other reviews or writer rationale read.
- Retained files (`kanji/織.md`, `kanji/麗.md`, `words/きれい.md`) scoped to changed passages and direct interactions with B226.