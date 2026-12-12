Snapshot: 9a74cbf81320f539a4983677e2e48111010cec4f

Model: Gemini 4 Neon (gemini-4-neon)
Review scope: B235 R2 comprehensibility and scoped-coverage review (base `929b7783ccad87f4aac36b58698778c085eeb65a`, contentVersion `5b076f03e13a0c82`)

## Verdicts by path

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/遼.md` | Full new article | CLEAN | CLEAN |
| `kanji/邑.md` | Full new article | CLEAN | CLEAN |
| `kanji/郁.md` | Full new article | CLEAN | CLEAN |
| `kanji/銑.md` | Full new article | CLEAN | CLEAN |
| `kanji/錘.md` | Full new article | CLEAN | CLEAN |
| `words/遼遠.md` | Full new article | CLEAN | CLEAN |
| `words/都邑.md` | Full new article | CLEAN | CLEAN |
| `words/郁郁.md` | Full new article | CLEAN | CLEAN |
| `words/銑鉄.md` | Full new article | CLEAN | CLEAN |
| `words/紡錘形.md` | Full new article | CLEAN | CLEAN |
| `kanji/形.md` | Retained changes & direct interactions | CLEAN | CLEAN |
| `kanji/紡.md` | Retained changes & direct interactions | CLEAN | CLEAN |
| `kanji/遠.md` | Retained changes & direct interactions | CLEAN | CLEAN |
| `kanji/都.md` | Retained changes & direct interactions | CLEAN | CLEAN |
| `kanji/鉄.md` | Retained changes & direct interactions | CLEAN | CLEAN |

## Actionable findings

None.

## Review notes (key checks verified)

- **Reading allocation & withheld reading questions (`kanji/遼.md`, `kanji/邑.md`, `kanji/郁.md`, `kanji/銑.md`, `kanji/錘.md`):** Selected (`リョウ`, `イク`, `セン`), recognition-only (`邑` `ユウ`; `錘` `スイ`, `つむ`, `おもり`), and source-only (`邑` `むら`, with table intro note) readings match `04-declarations.json` and are clearly labeled for learners. Both `kanji/邑.md` (Kanjipedia `オウ` -> `おう`) and `kanji/錘.md` (字通 `ツイ` / Kanjipedia `スイ`→`ツイ` -> `つい`) clearly explain why the card has no reading question, that its readings are withheld from other cards' reading choices, and that the kanji remains in the meaning quiz.
- **Grammar, register, and everyday contrasts (`words/遼遠.md`, `words/郁郁.md`, `words/都邑.md`):** `遼遠` clearly covers noun/な-adjective use (`前途遼遠だ`, `前途遼遠な計画`), explains `なる` in `遼遠なる域土`, and contrasts with `遠い`/`はるか`. `郁郁` clearly explains `たる-adjective` and adverb-taking-`と` (`郁郁たる`, `郁郁と`, `郁郁とした`), gives Kanjipedia's examples, and contrasts with `いい香り`/`盛ん`. `都邑` clearly positions itself as a written recognition word beside `都会`, `都市`, `町`, and `村`.
- **`石打` context (`words/都邑.md`):** The Yanagita Kunio (`山の人生`) note clearly explains `石打` / `天狗の礫` and why both quoted literary fragments end in continuing forms (`起こり`, `設け`).
- **Technical and concrete explanations (`words/銑鉄.md`, `words/紡錘形.md`):** `銑鉄` gives an accessible explanation of blast-furnace pig iron (3–4% carbon, impurities, brittle, ~2% carbon boundary vs steel), clarifies `高炉`/`溶鉱炉` and `ずくてつ`/`ずく`, and specifies `せんてつ` for the reading exercise. `紡錘形` clearly describes both the shape and the spinning tool (`紡錘`) it is named after, notes `つむがた`, and specifies `ぼうすいけい` for the reading exercise.
- **Iteration mark and Type spelling task (`words/郁郁.md`, `-type-r2`):** `typing_hint: Repeat 郁 without 々` and the article prose accurately reflect the actual Type harness behavior (`郁郁` -> `Exact`, `いくいく`/`イクイク` -> `KanaOnly`, `郁々` -> `Wrong`). All five word targets behave as expected in both `installed-stdout.tsv` and `without-target-declarations-stdout.tsv`.
- **Look-alikes and exclusions:** Distractors (`遼`: 寮/療/僚; `邑`: 色/巴/肥; `郁`: 有/郡/郎; `銑`: 洗/銃/鋭; `錘`: 睡/郵/垂) and meaning-quiz exclusions are accurately explained in each kanji's Notes and aligned with `04-declarations.json`.
- **Retained kanji (`形`, `紡`, `遠`, `都`, `鉄`):** All five reciprocal additions to Readings, Common words, and Metadata/Sources match the new word cards and each retained card's local formatting.

## Optional suggestions (non-blocking)

1. **`words/郁郁.md`:** Both Kanjipedia examples illustrate adnominal forms (`郁郁とした梅林`, `郁郁たる文化`). Adding a brief glossed adverbial phrase with `郁郁と` (or noting how `郁郁と` modifies a verb like 香る) could make the adverbial `と` use even more concrete, though the current explanation is already clear.
2. **`kanji/都.md`:** In the Metadata line, `entries 1653850` uses plural `entries` for a single ID (compare `entry 1710680` in `kanji/形.md`). Purely cosmetic.
3. **`words/都邑.md`:** A two-word gloss for `tengu` (e.g., "a mountain goblin") could help learners unfamiliar with Japanese folklore, though the preceding explanation ("stones that fly from where nobody is") already makes the passage intelligible.

## Exact read and visual coverage

- **Shared blind packet (`-blind\`):** Read `shared-read-list.json` first, then all 11 listed files in exact order, one direct `view` per response:
  1. `01-snapshot.json`
  2. `02-articles-01.txt`
  3. `02-articles-02.txt`
  4. `02-articles-03.txt`
  5. `02-articles-04.txt`
  6. `02-articles-05.txt`
  7. `03-retained.diff`
  8. `04-declarations.json`
  9. `05-relevant-families-01.xml`
  10. `05-relevant-families-02.xml`
  11. `06-publisher-evidence.json` (lines 1–250, 251–550, 551–850, 851–EOF)
- **Type outputs (`-type-r2\`):** Read `installed-stdout.tsv` and `without-target-declarations-stdout.tsv` fully.
- **Render metadata (`-render\`):** Read `results.json` fully (lines 1–350, 351–700, 701–EOF).
- **Rendered images viewed directly (`-render\`):** 15 images total:
  - Contact sheets (4): `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`
  - All 10 kanji mobile table right-edge captures: `mobile-00-table-00.png` (`形`), `mobile-01-table-00.png` (`紡`), `mobile-02-table-00.png` (`遠`), `mobile-03-table-00.png` (`遼`), `mobile-04-table-00.png` (`邑`), `mobile-05-table-00.png` (`郁`), `mobile-06-table-00.png` (`都`), `mobile-07-table-00.png` (`鉄`), `mobile-08-table-00.png` (`銑`), `mobile-09-table-00.png` (`錘`)
  - Individual full-page capture (1): `desktop-09.png` (`kanji/錘.md`, inspected in full because its bottom was clipped in the `desktop-contact-2.png` thumbnail)

## Limits

- Visual inspection used local Playwright headless Microsoft Edge browser renders (`-render\`), not native Android WebView/device renders.
- Individual full-resolution single-page captures other than `desktop-09.png` were checked via the four contact sheets and all ten mobile table right-edge captures (no layout anomalies appeared in `results.json` or the contact sheets).
- External live dictionary web pages were not fetched; publisher evidence was verified against the pinned `05-relevant-families-*.xml` and `06-publisher-evidence.json` snapshots in the review packet.
- No Git commands, primary checkout access, edits, or subagents were used.