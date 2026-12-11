Snapshot: 295c43bb6b69ec2d906e9cdbc71de3750c582078
Reviewer model: Gemini 4 Neon (gemini-4-neon)
Scope: B230 R1 independent read-only comprehensibility and scoped-coverage review (base 3be75931523c3e62bef4453ab4e756b8294b34ea)

## Verdicts by Path

| Path | Comprehensibility | Scoped coverage |
| --- | --- | --- |
| `kanji/茅.md` | CLEAN | CLEAN |
| `kanji/茜.md` | CLEAN | CLEAN |
| `kanji/莞.md` | CLEAN | CLEAN |
| `kanji/菖.md` | CLEAN | CLEAN |
| `kanji/菫.md` | CLEAN | CLEAN |
| `words/茅.md` | CLEAN | CLEAN |
| `words/茜.md` | CLEAN | CLEAN |
| `words/莞爾.md` | CLEAN | CLEAN |
| `words/石菖.md` | CLEAN | CLEAN |
| `words/菫.md` | CLEAN | CLEAN |
| `kanji/爾.md` (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/石.md` (changed passages & direct interactions) | CLEAN | CLEAN |

## Actionable Findings

None.

- **Reading allocation & source-only vs practiced forms:** Cards with no practiced reading (`茅`, `茜`, `菫`) clearly mark their table examples as recognition-only (`Recognition example(s), not a reading question on this card`) and explain in Notes why the quiz omits reading questions (distractor collision with `ち`, `あか`, and `くさ` respectively) while retaining meaning quizzes and reading metadata. `莞` (`カン`) and `菖` (`ショウ`) clearly practice their selected on-readings via `莞爾` and `石菖`, and all `source-only` rows (`茅` ミョウ, `茜` セン, `莞` い) are accurately labeled.
- **Examples, translations & contrasts:** All ten original example sentences across the five new word articles are natural, match their headwords/compounds, and have accurate hiragana readings and English translations. All kanji distractors (`茅`: 矛/芽/茂; `茜`: 西/苗/茶; `莞`: 完/院/荒; `菖`: 昌/唱/菓; `菫`: 勤/謹/菜) are explicitly contrasted in the prose.
- **Actual spelling task:** Verified against `-type-r1\installed-stdout.tsv` and `without-target-declarations-stdout.tsv`. All five new words require exact kanji input (`KanaOnly` for kana inputs), homophone `typing_hint` fields on `words/茅.md` (`Not 蚊帳, a mosquito net`) and `words/莞爾.md` (`Not 漢字 or 感じ`) align with the Type responses, and `words/茅.md` explicitly instructs learners in prose to write the grass word with `茅` rather than `萱`.
- **Retained articles:** Changes to `kanji/爾.md` (adding `莞爾` to `ジ`, Common words, Notes explaining 爾 as a state-marking helper character, and JMdict `2172650`) and `kanji/石.md` (adding `石菖` to `セキ`, Common words, Notes, and JMdict `2416110`) integrate cleanly with existing wording and formatting.
- **Visual layout:** All 31 local browser captures render cleanly with readable typography, working link styling, no clipping, and clean horizontal scrolling on mobile tables.

## Optional Suggestions (Non-blocking)

1. **`words/茅.md` (`typing_hint`):** Because the article introduces alternate spelling `萱` and the Type quiz scores `萱` as `Wrong`, consider noting `萱` in `typing_hint` (e.g., `Use 茅, not 萱 or 蚊帳`) so the reminder is visible during the spelling prompt itself, in addition to the existing prose instruction.
2. **`kanji/菫.md` (reading annotations):** In *Meaning and origin*, `墨壺` could include its reading `(すみつぼ)`. In *Readings*, `菫花色 キンカショク` uses katakana while adjacent table examples use hiragana (`きんせいせき`); hiragana would be slightly more uniform for learners.
3. **`words/莞爾.md` (grammar label):** In *Distinctive meaning*, "taru adjective" is immediately explained in plain English (`used with として or と before the verb`), which makes it comprehensible as written; glossing or dropping the grammatical label is optional.

## Exact Read and Visual Coverage

- **Shared read list (read fully in order, one direct `view` per turn):**
  - `-blind\shared-read-list.json`
  - `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `02-articles-04.txt`, `03-retained.diff`, `04-declarations.json`, `05-relevant-families-01.xml`, `05-relevant-families-02.xml`, `06-publisher-evidence.json` (read in 3 ranges: 1–200, 201–450, 451–EOF)
- **Additional packet files read:**
  - `-blind\07-strokes.json`
  - `-type-r1\installed-stdout.tsv`
  - `-type-r1\without-target-declarations-stdout.tsv`
  - `-render\results.json`
- **Visual captures inspected directly (31/31):**
  - `desktop-00.png` through `desktop-11.png` (all 12 articles)
  - `mobile-00.png` through `mobile-11.png` (all 12 articles)
  - `mobile-00-table-00.png` through `mobile-06-table-00.png` (all 7 mobile table right-edge captures)

## Limits

- Read-only review of the provided B230 R1 packet (`295c43bb6b69ec2d906e9cdbc71de3750c582078`); no Git inspection, primary checkout access, live dictionary fetches, or command execution performed.
- Visual inspection covers local Playwright/Edge browser captures (`-render`), not native Android rendering or interactive quiz behavior on device.
- Retained articles (`kanji/爾.md`, `kanji/石.md`) were evaluated only on changed passages and direct interactions with B230 additions.