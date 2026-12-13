Snapshot: 3854bd0e0c965b4deebee32a37d5f38088763315
Model: Gemini 4 Neon (gemini-4-neon)

## Disposition of R1 Findings and Optional Suggestions

- **C1 (`kanji/只.md` — unglossed/unread `只管` and `シ`-row mismatch): resolved.**
  - *Evidence:* `Meaning and origin` now reads `as in [只今](../words/只今.md) (ただいま) and 只管 (ひたすら, "single-mindedly", a rare spelling read as a whole word)`. The `シ` row in `Readings` drops `只管` and cites `只管打坐 しかんたざ, "single-minded sitting meditation," a Sōtō Zen term, and the archaic 只今 しこん, "now," which 字通 gives with a line from a poem by Li Bai; the 只今 word card teaches the reading ただいま instead.` Verified in `02-articles-01.txt`, `08-article-delta.diff`, `mobile-03.png`, and `mobile-03-table-00.png`. The `シ` and `ただ` rows are now mutually consistent and match `words/只今.md`.
- **C2 (`words/一勺.md` — unread/unglossed literary titles `空華集` and `雁`, and `一杓` reading): resolved.**
  - *Evidence:* `Distinctive meaning` now reads `Its examples are from 空華集 (くうげしゅう), dated about 1359–68, and from Mori Ōgai's novel 雁 (がん, "wild goose"; 1911–13), where the word is written 一杓 and read いっしゃく.` Verified against `b240-r2-title-evidence.json` (Yamakawa *Nihonshi Shōjiten* `空華集くうげしゅう`; Digital Daijisen `がん【雁】 森鴎外の小説`), `06-publisher-evidence.json` (`Seisenban Nihon Kokugo Daijiten` ruby `一杓(イッシャク)`), `08-article-delta.diff`, `mobile-08.png`, and `desktop-08.png`. Both title sources are cited on the `Dictionary:` line.
- **C3 (`words/一勺.md` — non-transferable `いち` → `いっ` shortening note): resolved.**
  - *Evidence:* `How the kanji combine` now reads `Before k, s, t and p sounds, いち often shortens to いっ, with a small っ, as here and in 一斗 (いっと); compare 一合 (いちごう).` Verified in `02-articles-02.txt`, `08-article-delta.diff`, `mobile-08.png`, and `desktop-08.png`. Applying the stated rule to unsolved examples (`一升` いっしょう before `s`, `一歩` いっぽ before `p`, vs. `一合` いちごう before `g`) transfers cleanly.
- **C4 (`words/只今.md` — dense typing-alternatives paragraph and missing inline readings on phone): resolved.**
  - *Evidence:* `Synonyms and antonyms` now splits into a lead sentence, four time-sense bullets (`now`, `just now`, `right away`, `soon`) with inline readings for every kanji card (`今` いま, `現在` げんざい, `先程` さきほど, `早速` さっそく, `直` じき), a short direction/non-interchangeability paragraph, and a separate paragraph for the three excluded near-synonyms (`直ちに` ただちに, `もうすぐ`, `今に` いまに). Verified in `02-articles-02.txt`, `08-article-delta.diff`, `mobile-11.png`, and `desktop-11.png`; scans cleanly at 390px width.
- **Optional 1 (`kanji/勺.md` — explicitly note 1 合 ≈ 180 ml): optional (author decline accepted).**
  - *Evidence:* `kanji/勺.md` states `a tenth of a 合 (ごう), about 18 milliliters` and `words/一勺.md` reinforces the 1/10 ratio in its first example; a learner can infer ~180 ml directly without a comprehension gap.
- **Optional 2 (`words/只今.md` — clarify `"reasoning"` is a prompt tag on `直ちに`): resolved (adopted).**
  - *Evidence:* The exclusion paragraph now reads `because each prompt also shows something 只今 does not mean: 直ちに's prompt includes a "reasoning" tag, which points to its sense of a direct consequence; もうすぐ's title says "almost"; and 今に's says "even now".`

## Regression Check of All Changed Passages and Renders

- **`kanji/勺.md`:** Both correctness-review edits are clear and helpful: `"a pictograph of a ladle with something scooped into it"` concretely matches the dot inside `勹` and `06-publisher-evidence.json` (`物（...）をすくい入れたひしゃくの形にかたどる`); `"; JMdict marks that spelling as outdated"` after `[夕](夕.md), "evening"` warns learners not to use `夕` in modern writing and matches JMdict `1324100`. Renders cleanly in `mobile-02.png`.
- **`kanji/只.md`:** `"colloquially called ろは"` (replacing `"jokingly"`) is natural, fits the `"Shape mnemonic, from a slang word:"` lead-in, and matches Digital Daijisen's note that the word is called ろは colloquially. The `シ` and `ただ` reading-table rows are consistent with each other and with `Meaning and origin`, and wrap cleanly in `mobile-03.png` and `mobile-03-table-00.png`. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **`words/一勺.md`:** `"lists another sense of 一勺 first: one scoop of a ladle or dipper"` is clear and prepares learners who consult *Seisenban Nihon Kokugo Daijiten* for why the ladle-scoop sense precedes the unit senses. C2 and C3 edits read smoothly in `mobile-08.png` and `desktop-08.png`.
- **`words/只今.md`:** Grouped bullets, inline readings, direction note, and exclusion paragraph all read clearly on both 390px mobile (`mobile-11.png`) and 1280px desktop (`desktop-11.png`), with no visual crowding or broken links.
- **`words/ただ.md`:** Naming all four JMdict rare kanji forms (`只`, `唯`, `徒`, `但`) and noting that the dictionary especially associates `只` with free-of-charge and `但` with the conjunction is clear, concise, and aligns with `kanji/只.md`'s Notes (`但` and `徒` as rare spellings of `ただ`). Renders cleanly in `mobile-06.png`.

## Verdicts by Path (15 Scopes)

| Path | Comprehensibility | Scoped Coverage | Basis |
| --- | --- | --- | --- |
| `kanji/勺.md` | CLEAN | CLEAN | Changed in r2; re-verified |
| `kanji/只.md` | CLEAN | CLEAN | Changed in r2; C1 resolved, re-verified |
| `words/只今.md` | CLEAN | CLEAN | Changed in r2; C4 & Opt 2 resolved, re-verified |
| `words/一勺.md` | CLEAN | CLEAN | Changed in r2; C2 & C3 resolved, re-verified |
| `words/ただ.md` | CLEAN | CLEAN | Changed in r2; re-verified |
| `kanji/一.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `kanji/今.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/さっき.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/すぐに.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/まもなく.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/今.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/先程.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/早速.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/現在.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |
| `words/直.md` | CLEAN | CLEAN | Unchanged from r1 (`09-revision-bindings.json`); carried forward |

## New Actionable Findings

None.

## Optional Suggestions

None.

## Read and Visual Coverage

**Files directly read in full (all under `<writer-files>\`):**
- `b240-3854bd0e0c96-blind\shared-read-list.json`
- `b240-3854bd0e0c96-blind\01-snapshot.json`
- `b240-3854bd0e0c96-blind\02-articles-01.txt`
- `b240-3854bd0e0c96-blind\02-articles-02.txt`
- `b240-3854bd0e0c96-blind\02-articles-03.txt`
- `b240-3854bd0e0c96-blind\02-articles-04.txt`
- `b240-3854bd0e0c96-blind\02-articles-05.txt`
- `b240-3854bd0e0c96-blind\03-retained.diff`
- `b240-3854bd0e0c96-blind\04-declarations.json`
- `b240-3854bd0e0c96-blind\05-relevant-families-01.xml`
- `b240-3854bd0e0c96-blind\05-relevant-families-02.xml`
- `b240-3854bd0e0c96-blind\06-publisher-evidence.json` (lines 1–400, 401–800, 801–1250; complete file)
- `b240-3854bd0e0c96-blind\08-article-delta.diff`
- `b240-3854bd0e0c96-blind\09-revision-bindings.json`
- `b240-r2-title-evidence.json`
- `b240-3854bd0e0c96-render\results.json`

**Rendered R2 images directly inspected (8 of 8 requested changed-scope captures):**
- `b240-3854bd0e0c96-render\mobile-11.png` (`words/只今.md`)
- `b240-3854bd0e0c96-render\mobile-08.png` (`words/一勺.md`)
- `b240-3854bd0e0c96-render\mobile-03-table-00.png` (`kanji/只.md` reading-table right edge)
- `b240-3854bd0e0c96-render\mobile-03.png` (`kanji/只.md`)
- `b240-3854bd0e0c96-render\mobile-02.png` (`kanji/勺.md`)
- `b240-3854bd0e0c96-render\mobile-06.png` (`words/ただ.md`)
- `b240-3854bd0e0c96-render\desktop-11.png` (`words/只今.md`)
- `b240-3854bd0e0c96-render\desktop-08.png` (`words/一勺.md`)

## Limits (Own Checks vs. Supplied Evidence)

- **Own checks:** Direct read of all 13 r2 blind-packet files, `b240-r2-title-evidence.json`, `b240-3854bd0e0c96-render\results.json`, and 8 r2 rendered PNGs covering all 5 changed scopes; cross-checked all r1→r2 diffs in `08-article-delta.diff` and unchanged-scope bindings in `09-revision-bindings.json`.
- **Supplied evidence (not independently re-run):** Coordinator-reported r2 link check (119 local references resolved, 23 external references HTTP 200), byte-identity of r1 and r2 Type stdout files, and absence of changes to titles, tags, reading selections, quiz readings, distractors, exclusions, typing alternatives, or stroke data outside the blind packet.
- **Render scope:** Captures are local Playwright headless Edge renders of Python-Markdown HTML (`results.json`), not native Android WebView/device renders; desktop renders for `kanji/勺.md`, `kanji/只.md`, and `words/ただ.md` and contact sheets were not viewed because their mobile renders and `results.json` metrics were directly checked.