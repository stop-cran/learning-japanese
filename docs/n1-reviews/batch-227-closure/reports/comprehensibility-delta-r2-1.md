B227 R2 private comprehensibility and scoped-coverage recheck (not acceptance of delivery)

Candidate: `69cb08e3642560efc44fcd7fdfa9a89a3b400125`
Base: `d9f6ea3c7ac9b117e00784a333bde172c56fbc0d`
Prior R1: `2d6bd0ed3f260534bbbe9cd26d3593fe0b7ce47f`
Model: Gemini 4 Neon (`gemini-4-neon`)

## Per-path verdicts

| Path | Scope | Comprehensibility | Scoped coverage | Visual basis |
|---|---|---|---|---|
| `kanji/緋.md` | Full (revised in R2) | CLEAN | CLEAN | Fresh R2 (`desktop-01`, `mobile-01`, `mobile-01-table-00`) |
| `kanji/翔.md` | Full (revised in R2) | CLEAN | CLEAN | Fresh R2 (`desktop-02`, `mobile-02`, `mobile-02-table-00`) |
| `kanji/翠.md` | Full (revised in R2) | CLEAN | CLEAN | Fresh R2 (`desktop-03`, `mobile-03`, `mobile-03-table-00`) |
| `words/緋色.md` | Full (revised in R2) | CLEAN | CLEAN | Fresh R2 (`desktop-06`, `mobile-06`) |
| `words/翠玉.md` | Full (revised in R2) | CLEAN | CLEAN | Fresh R2 (`desktop-07`, `mobile-07`) |
| `words/飛翔.md` | Full (revised in R2) | CLEAN | CLEAN | Fresh R2 (`desktop-08`, `mobile-08`) |
| `kanji/玉.md` | Changed passages/interactions (unchanged from R1) | CLEAN | CLEAN | Carried from R1 (`desktop-00`, `mobile-00`, `mobile-00-table-00`) |
| `kanji/色.md` | Changed passages/interactions (unchanged from R1) | CLEAN | CLEAN | Carried from R1 (`desktop-04`, `mobile-04`, `mobile-04-table-00`) |
| `kanji/飛.md` | Changed passages/interactions (unchanged from R1) | CLEAN | CLEAN | Carried from R1 (`desktop-05`, `mobile-05`, `mobile-05-table-00`) |

## Disposition of R1 findings and suggestions
- **Actionable R1 findings**: None (0 in R1; 0 in R2).
- **R1 Optional Suggestion #1 (`kanji/翔.md`, `かけ.る` row — naming `翔ける`)**: **Resolved / Adopted.** R2 updates the row to `"JMdict also lists an ichidan flying verb, written 翔ける or 翔る."`, matching JMdict `2872558` and removing spelling ambiguity for learners.
- **R1 Optional Suggestion #2 (`words/緋色.md`, `type: kango` / `tags: [kango, noun, color]` vs mixed on+kun body explanation)**: **Resolved / Withdrawn as compliant.** `06b-source-exhibits.json` (`docs/content-format.md` at base `d9f6ea3c7ac9b117e00784a333bde172c56fbc0d`) explicitly specifies: *"Mixed on+kun words (e.g. 円高 えんだか) have no type of their own: use kango for an on-first compound and say in the body that it is mixed (jūbakoyomi)."* `words/緋色.md` conforms to that rule and explains the mixed `ひ` (on) + `いろ` (kun) reading clearly in the body.

## Review of R1→R2 revisions and regressions
- **Regressions**: None in wording, word choice, spelling hints, or rendered layout.
- `kanji/緋.md`: Adding `"緋 (ひ) can also name scarlet on its own."`, tightening `"In 緋色, read 緋 as ひ, not あけ."`, and changing `あか` from `"a deep red"` to `"a vivid red"` (aligned with Kanjipedia `鮮やかな赤色`) all improve precision and learner clarity.
- `kanji/翔.md`: Explicitly naming `翔ける` or `翔る` alongside `翔った (かけった)` cleanly distinguishes the godan and ichidan variants without overwhelming the table cell.
- `kanji/翠.md`: Clarifying kana preference (`カワセミ`) and whole-word reading for `翡翠 (かわせみ)`, plus adding the `Notes` paragraph contrasting `翡翠 (ひすい)` = **jade** (and noting `ひすい` can also name the bird, so context matters) with JMdict `2869691`, materially helps learners avoid emerald/jade confusion.
- `words/緋色.md`: Adding `typing_hint: ～色` and the `Distinctive meaning` note (`"緋 (ひ) can also mean “scarlet” by itself. In this card's spelling exercise, write the compound ending in 色: 緋色."`, citing JMdict `2857752`) cleanly disambiguates the spelling target from single-kanji `緋` without leaking `緋`.
- `words/飛翔.md`: Revising `"when saying **what flies**"` to `"or add する to use it as a verb: 鳥が飛翔する (とりがひしょうする), “a bird soars.”"` gives a concrete, immediately usable verb frame.
- `words/翠玉.md`: Adding `"A written label can use エメラルド too."`, revising Example 1 to `"この指輪の説明には「翠玉」と書いてある。 (このゆびわのせつめいには「すいぎょく」とかいてある。) — The description of this ring says “emerald.”"`, and citing GSJ specimen `M14677` removes any implication that written labels use only `翠玉`. Kana and kanji match accurately.
- **Visual layout**: All 6 revised desktop captures (`documentWidth: 1280`, `maxScroll: 0`), 6 revised mobile captures (`documentWidth: 390`), and 3 mobile right-edge table captures (`01, 02, 03`; `width: 358`, `scrollWidth: 609`, `maxScroll: 251`) render cleanly with no clipping, overlap, broken links, or malformed Markdown.

## Material limits
- Local Playwright/Edge browser captures only (`contentVersion: 25cd072f2b4ea883`), not Android WebView/device rendering.
- No R2 Type-runner output (`-type-r2`) was provided, so runtime rendering/behavior of the new `typing_hint: ～色` on `words/緋色.md` was verified from frontmatter, declarations, and body text only (not observed in a fresh R2 Type run).
- Unchanged retained pages (`kanji/玉.md`, `kanji/色.md`, `kanji/飛.md`) were verified byte-identical to R1 via `01-snapshot.json` and `09-revision-bindings.json`; their visual checks are carried from R1 rather than re-viewed in R2.
- Read-only inspection of the provided blind packet and render artifacts only (no Git, primary checkout, commands, or external checks).

## Precise viewed extent
- Blind packet (`b227-69cb08e36425-blind\`): `shared-read-list.json` plus all 13 listed files read fully in order (`01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json`, `06b-source-exhibits.json`, `06c-integration.json`, `08-article-delta.diff`, `09-revision-bindings.json`).
- Render artifacts (`b227-69cb08e36425-render\`): `results.json` plus all 15 revised captures directly viewed (`desktop-01.png`, `desktop-02.png`, `desktop-03.png`, `desktop-06.png`, `desktop-07.png`, `desktop-08.png`, `mobile-01.png`, `mobile-01-table-00.png`, `mobile-02.png`, `mobile-02-table-00.png`, `mobile-03.png`, `mobile-03-table-00.png`, `mobile-06.png`, `mobile-07.png`, `mobile-08.png`).
- Carried R1 visual basis for unchanged retained files (`b227-2d6bd0ed3f26-render\`): `desktop-00/04/05.png`, `mobile-00/04/05.png`, `mobile-00/04/05-table-00.png`.