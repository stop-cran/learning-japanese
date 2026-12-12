Snapshot: a4f584ffc1bde27c3be4d705d3015ba09f09c8d6

**Reviewer model:** Gemini 4 Neon (`gemini-4-neon`)
**Review scope:** Independent, read-only comprehensibility and scoped-coverage review of B232 R2 (base `6735099a5976ee409abd097dccb1c2ccdbb5d859`).

## Verdicts by path

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/蔦.md` | Full new article | CLEAN | CLEAN |
| `kanji/蕉.md` | Full new article | CLEAN | CLEAN |
| `kanji/蕗.md` | Full new article | CLEAN | CLEAN |
| `kanji/蘭.md` | Full new article | CLEAN | CLEAN |
| `kanji/衿.md` | Full new article | CLEAN | CLEAN |
| `words/蔦.md` | Full new article | CLEAN | CLEAN |
| `words/芭蕉.md` | Full new article | CLEAN | CLEAN |
| `words/蕗.md` | Full new article | CLEAN | CLEAN |
| `words/蘭学.md` | Full new article | CLEAN | CLEAN |
| `kanji/学.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `words/襟.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |

## Key review checks

- **Reading allocation (selected, recognition-only, source-only):** All five new kanji match `04-declarations.json` and `06-publisher-evidence.json`. Selected readings (`蔦` つた, `蕉` ショウ, `蕗` ふき), recognition-only examples (`蕗` ロ via 蕗草, `蘭` ラン/ラ via 蘭・蘭学・盂蘭盆, `衿` キン/えり via 開衿・衿（襟）), and source-only readings (`蔦` チョウ, `蕗` ル, `衿` コン) are clearly distinguished in the tables and prose.
- **Why `蘭` and `衿` have no reading question:** Both cards explain clearly in `Notes` why reading questions are withheld (`名義抄` gloss タク on `蘭` colliding with `卓`/`宅`/`沢`; `名義抄` and `字鏡集` gloss ツツム on `衿` colliding with `包`), confirm that meaning questions remain active and readings remain in card data, and on `蘭` also explain why there is no standalone `words/蘭.md` card (`卵` らん collision in zoology) and that ラン is practised through `蘭学`.
- **`衿`/`襟` alternate spelling & Type task:** `kanji/衿.md` clearly identifies `襟` as the usual spelling and links `[衿（襟）](../words/襟.md)`. On `words/襟.md`, the added `typing_hint: One kanji with 禁 on the right.` and matching guidance in `How the kanji combine` directly prevent IME confusion when `衿` is graded `Wrong` on the `襟` Type prompt (confirmed in `-type-r2\installed-stdout.tsv`).
- **Plant vs. poet senses of `芭蕉`:** Both `kanji/蕉.md` and `words/芭蕉.md` cover the Japanese banana plant and Matsuo Bashō (`松尾芭蕉`, `芭蕉庵`, `蕉風`, `蕉門`), contrast `バナナ` and `水芭蕉`, and warn against confusing `ばしょう` with `場所` (`ばしょ`).
- **Examples, translations, kana usage, look-alikes & spelling task:** All eight original example sentences across the four new word articles have accurate kana readings and natural English translations. Kana-usage notes (`蔦`, `芭蕉`, `蕗`, `阿蘭陀`/`オランダ`, `鈴蘭`) match JMdict. Look-alikes and exclusions are clearly motivated, and `-type-r2\installed-stdout.tsv` / `without-target-declarations-stdout.tsv` match the prose guidance.
- **Retained diffs:** `kanji/学.md` cleanly adds the reciprocal `蘭学` entry and JMdict citation; `words/襟.md` cleanly adds the `衿` cross-reference, `typing_hint`, and Digital Daijisen citation.

## Actionable findings

None (`0` `NEEDS FIX` findings).

## Optional suggestions

1. **`kanji/蕉.md` (`Notes`, look-alike wording for `集`):**
   - Passage: `[集](集.md), "gather," has the same top part, 隹, but 木 below it instead of 灬.`
   - Note: In `蕉`, the top component is `艹` (`隹` is the top part of `焦`, sitting under `艹`). Clarifying e.g. `has 隹 on top like 焦 (without 艹), and 木 below it instead of 灬` would remove a slight referent ambiguity for learners comparing `蕉` and `集` directly.
2. **`words/芭蕉.md` (`Meaning` & `Distinctive meaning`):**
   - The second example sentence in `Meaning` introduces `松尾芭蕉` before the poet sense is explained down in `Distinctive meaning`; adding a brief half-sentence in `Meaning` (or keeping the prose order as-is) would introduce the poet sense before its example.
   - Unlike `words/蔦.md`, `words/蕗.md`, and `words/蘭学.md`, `words/芭蕉.md` omits an explicit `In the spelling exercise, write 芭蕉.` sentence (not a blocker since `芭蕉` has no alternate kanji spelling and `ばしょう`/`バショウ` return `KanaOnly`).
3. **`kanji/学.md` (`Metadata`):**
   - `Additional word pair: ... entries 1383720 and 1549440.` uses singular `pair` for two entries; harmless, could be `pairs` if touched again.

## Read and visual coverage

- **Files read completely (in required order, one direct view per response):**
  - `-blind\shared-read-list.json`
  - `-blind\01-snapshot.json`
  - `-blind\02-articles-01.txt`
  - `-blind\02-articles-02.txt`
  - `-blind\02-articles-03.txt`
  - `-blind\02-articles-04.txt`
  - `-blind\03-retained.diff`
  - `-blind\04-declarations.json`
  - `-blind\05-relevant-families-01.xml`
  - `-blind\05-relevant-families-02.xml`
  - `-blind\06-publisher-evidence.json` (read in 3 ranges: 1–250, 251–550, 551–EOF)
- **Additional packet files read completely:**
  - `-render\results.json`
  - `-type-r2\installed-stdout.tsv`
  - `-type-r2\without-target-declarations-stdout.tsv`
  - `-blind\07-strokes.json`
- **Images viewed directly (12 images):**
  - Contact sheets covering all 11 desktop and 11 mobile pages: `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`
  - All 6 mobile kanji Readings-table right-edge captures: `mobile-00-table-00.png`, `mobile-01-table-00.png`, `mobile-02-table-00.png`, `mobile-03-table-00.png`, `mobile-04-table-00.png`, `mobile-05-table-00.png`
  - Full individual desktop captures inspected for dense/long Notes: `desktop-04.png` (`kanji/蘭.md`) and `desktop-05.png` (`kanji/衿.md`)
  - Individual full-resolution captures `desktop-00..03`, `desktop-06..10`, and `mobile-00..10` were inspected via the four contact sheets rather than opened individually. All viewed renders showed clean typography, wrapping, links, and table scrolling with no layout defects.

## Limits

- Visual inspection used local Playwright headless Microsoft Edge captures (`-render`), not native Android rendering or device testing.
- Review was read-only against the blind packet and did not inspect live repository files, Git history, or other reviewers' outputs.