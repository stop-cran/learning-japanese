B227 R1 Comprehensibility & Scoped-Coverage Review
Model: Gemini 4 Neon (`gemini-4-neon`)
Commit: `2d6bd0ed3f260534bbbe9cd26d3593fe0b7ce47f` (base `d9f6ea3c7ac9b117e00784a333bde172c56fbc0d`)

### Verdicts by Path

| Path | Scope | Comprehensibility | Scoped Coverage |
| --- | --- | --- | --- |
| `kanji/緋.md` | Full new article | CLEAN | CLEAN |
| `kanji/翔.md` | Full new article | CLEAN | CLEAN |
| `kanji/翠.md` | Full new article | CLEAN | CLEAN |
| `words/緋色.md` | Full new article | CLEAN | CLEAN |
| `words/飛翔.md` | Full new article | CLEAN | CLEAN |
| `words/翠玉.md` | Full new article | CLEAN | CLEAN |
| `kanji/玉.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/色.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/飛.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |

### Actionable Findings

None.

### Summary Assessment

- **New kanji cards (`緋`, `翔`, `翠`)**: Each card clearly distinguishes its practiced on-reading (`quizOnyomi` = `ヒ` / `ショウ` / `スイ`, `quizKunyomi: []`) from its `kun, source-only` readings, explains historical sound components (`非`, `羊`, `卒`) without misleading learners about modern readings or meanings, contrasts all three visual distractors directly in Notes, and prevents common allocation errors (`ひ + いろ`, `翔` as the second sound in `飛翔`, whole-word `翡翠 (かわせみ)` vs single-character `翠`).
- **New word cards (`緋色`, `飛翔`, `翠玉`)**: Natural, accurate example sentences with matching kana readings and clear English translations; practical grammar and usage contrasts (`緋色の布` vs `赤い布`; `飛翔を` as object vs `湖の上を` path with `飛翔する`; `飛翔` vs booking a flight; `翠玉` vs `エメラルド`, `碧玉`, and `翡翠`). Type-mode responses in `-type-r1\installed-stdout.tsv` confirm exact grading and show that `翠玉`'s `typing_hint: 羽 on the first kanji` cleanly disambiguates `翠玉` from `エメラルド` and `翡翠`.
- **Retained kanji cards (`玉`, `色`, `飛`)**: All changed passages (`Readings`, `Common words`, `Notes`, `Metadata`) cleanly integrate reciprocal links and reading allocations (`翠玉` -> `すい + ぎょく` with `碧玉` contrast; `緋色` -> `ひ + いろ` tying directly into the existing `茶色` note; `飛翔` -> `ひ + しょう`) without disturbing surrounding prose or layout.
- **Visual/render check**: All 9 desktop captures, 9 mobile captures, and 6 mobile table right-edge captures render cleanly with zero horizontal document overflow (`documentWidth: 390` on mobile, `1280` on desktop), readable tables, and no clipping or formatting breakage.

### Optional Suggestions (Non-blocking)

1. **`kanji/翔.md` (`Readings` table, `かけ.る` row)**: Naming the ichidan spelling (`翔ける`) in `"JMdict also records an ichidan flying verb"` would make the godan (`翔る` / `翔った`) vs. ichidan distinction slightly more concrete for learners who encounter `翔ける`.
2. **`words/緋色.md` (frontmatter)**: Frontmatter uses `type: kango` and `tags: [kango, noun, color]` while the body accurately explains that `緋色` (`ひ・いろ`) is a mixed on+kun reading. This is not rendered in the article body and causes no learner confusion, but is worth noting if the deck's tag taxonomy distinguishes mixed-reading compounds.

### Exact Read & Visual Coverage

- **Blind packet** (`b227-2d6bd0ed3f26-blind\`): `shared-read-list.json`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json` (all read fully in listed order, one direct `view` call per response).
- **Type responses** (`b227-2d6bd0ed3f26-type-r1\`): `installed-stdout.tsv`, `without-target-declarations-stdout.tsv`.
- **Rendered evidence** (`b227-2d6bd0ed3f26-render\`): `results.json`; all 9 desktop screenshots (`desktop-00.png`..`desktop-08.png`), all 9 mobile screenshots (`mobile-00.png`..`mobile-08.png`), and all 6 mobile table right-edge screenshots (`mobile-00-table-00.png`..`mobile-05-table-00.png`), viewed directly one per turn.

### Limits

- Read-only review limited to the provided B227 R1 blind packet, Type TSV outputs, and local Playwright/Edge Python-Markdown browser captures (not native Android app rendering or live quiz UI).
- Target files of outbound links outside the nine in-scope articles (e.g., `../words/赤.md`, `../words/駆ける.md`, `../words/緑.md`, `../words/飛ぶ.md`, `../words/飛行.md`, `../words/碧玉.md`, `../words/宝石.md`, and distractor/component kanji pages) were not inspected; link existence and content outside the nine scopes are unverified here.
- Frontmatter schema/tag conventions (such as `type: kango` for mixed-reading `緋色`) were not checked against repository-wide guidelines outside the blind packet.