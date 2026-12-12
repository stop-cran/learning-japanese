Snapshot: 3cd7535f5e9e4034009e0940f75f41b3a73ccaed
Reviewer model: Gemini 4 Neon (gemini-4-neon)
Scope: Independent read-only comprehensibility and scoped-coverage review of B236 R2 (base b4c3a210c112314c51c0a3b18c2c7bb7c4770ee7).

## Verdicts by Path

### Full New Articles (10)
| Path | Comprehensibility | Scoped coverage |
| --- | --- | --- |
| `kanji/阿.md` | CLEAN | CLEAN |
| `kanji/霞.md` | CLEAN | CLEAN |
| `kanji/靖.md` | CLEAN | CLEAN |
| `kanji/鞠.md` | CLEAN | CLEAN |
| `kanji/頌.md` | CLEAN | CLEAN |
| `words/阿鼻叫喚.md` | CLEAN | CLEAN |
| `words/霞.md` | CLEAN | CLEAN |
| `words/靖国神社.md` | CLEAN | CLEAN |
| `words/手鞠.md` | CLEAN | CLEAN |
| `words/頌春.md` | CLEAN | CLEAN |

### Retained Kanji — Changed Passages & Direct Interactions Only (9)
| Path | Comprehensibility | Scoped coverage |
| --- | --- | --- |
| `kanji/叫.md` | CLEAN | CLEAN |
| `kanji/喚.md` | CLEAN | CLEAN |
| `kanji/国.md` | CLEAN | CLEAN |
| `kanji/手.md` | CLEAN | CLEAN |
| `kanji/春.md` | CLEAN | CLEAN |
| `kanji/毬.md` | CLEAN | CLEAN |
| `kanji/社.md` | CLEAN | CLEAN |
| `kanji/神.md` | CLEAN | CLEAN |
| `kanji/鼻.md` | CLEAN | CLEAN |

## Actionable Findings

None. All 19 paths are clear, accurate, and appropriately scoped for English-speaking learners.

Key verified points across the batch:
- **Reading allocation & zero-reading-question cards**: Selected (`阿` ア, `霞` かすみ, `頌` ショウ), recognition-only (`阿` おもね.る; `霞` カ, かす.む; `靖` セイ; `鞠` キク, まり; `頌` ジュ), and source-only readings match `04-declarations.json` and are labeled clearly. `kanji/靖.md` explains why it has no reading question (`やす` in `靖国神社` is outside KANJIDIC2 and `靖国` has two valid readings, `せいこく` and `やすくに`). `kanji/鞠.md` explains why its reading question is withheld (trial collisions with dictionary/name readings such as `しらべる` and `つぐ`, plus `球`'s irregular `まり` reading) and clarifies that in `鞠躬如` (`きっきゅうじょ`), `きゅう` belongs to `躬`.
- **阿 and 阿鼻叫喚 / 鼻**: `kanji/阿.md` clearly separates 阿's semantic uses (nook, flatter, affectionate prefix, Sanskrit *a*, Africa, Awa), phonetic ateji use, katakana ア origin, and name readings. Both `words/阿鼻叫喚.md` and the updated `kanji/鼻.md` explicitly state that `阿鼻` transcribes Sanskrit *avīci* so `鼻` does not mean "nose." `words/阿鼻叫喚.md` covers the Buddhist two-hell background, high-intensity register (disasters/war), humorous hyperbolic use, and natural translations of the Kanjipedia and Digital Daijisen examples (glossing `巷` and `化す`).
- **霞**: `kanji/霞.md` and `words/霞.md` distinguish `霞` (spring haze/poetic kigo, `たなびく`, `春霞`, `霞を食う`, usually written in kana, `翳む`/`翳み` for dim sight) from `霧` (autumn kigo; meteorological visibility < 1 km), `靄` (`もや`, farther visibility), and `もやもや`, and include a clear spelling cue (`雨` over `叚`).
- **靖国神社**: `words/靖国神社.md` introduces the shrine factually (location, 1869/1879 history, festivals, cherry blossoms, mixed yutōyomi reading and `wago` categorization, `靖国` `やすくに`/`せいこく`, `護国神社`, `招魂社`) and covers its news/political context neutrally with source attribution.
- **手鞠**: `words/手鞠.md` explains the craft/game, cultural history, alternate spellings (`手毬`, `手まり`), and aligns directly with the `typing_hint: Write 鞠, not 毬` verified in `-type-r2\installed-stdout.tsv` (where `手毬` and `手まり` evaluate as `Wrong` with the hint displayed).
- **頌春**: `words/頌春.md` clearly frames `頌春` as a written New Year's card greeting (explaining `春` = New Year, non-jōyō `頌`), contrasts written greetings (`賀春`, `迎春`, `賀正`, `謹賀新年`) with spoken `明けましておめでとうございます`, and uses idiomatic examples.
- **Look-alikes & exclusions**: All five new kanji cards explain their look-alikes (`阿/河/何/附`, `霞/暇/震/霊`, `靖/清/晴/請`, `鞠/菊/靴/革`, `頌/訟/頒/項`) and meaning-quiz exclusions clearly.
- **Retained kanji edits**: All nine retained kanji diffs (`叫`, `喚`, `国`, `手`, `春`, `毬`, `社`, `神`, `鼻`) integrate the new word links and metadata cleanly without contradicting surrounding text or breaking style.
- **Type responses & layout**: `-type-r2\installed-stdout.tsv` and `without-target-declarations-stdout.tsv` confirm exact/kana-only/wrong behavior for all five new words. Rendered desktop/mobile contact sheets and mobile reading-table right-edge captures show clean typography, links, wrapping, and no clipping or broken tables.

## Optional Suggestions

None.

## Exact Read and Visual Coverage

- **Blind packet files read in exact `shared-read-list.json` order (one direct `view` per turn)**:
  - `-blind\shared-read-list.json`
  - `01-snapshot.json`
  - `02-articles-01.txt` through `02-articles-07.txt`
  - `03-retained.diff`
  - `04-declarations.json`
  - `05-relevant-families-01.xml` through `05-relevant-families-03.xml`
  - `06-publisher-evidence.json` (full file across lines 1–250, 251–550, 551–850, 851–EOF)
- **Additional packet files read**:
  - `-render\results.json` (full file across lines 1–400, 401–850, 851–EOF)
  - `-type-r2\installed-stdout.tsv`
  - `-type-r2\without-target-declarations-stdout.tsv`
- **Images inspected directly (12 PNGs)**:
  - Contact sheets: `desktop-contact-1.png`, `desktop-contact-2.png`, `desktop-contact-3.png`, `mobile-contact-1.png`, `mobile-contact-2.png`, `mobile-contact-3.png`
  - Mobile reading-table right-edge captures: `mobile-08-table-00.png` (`kanji/阿.md`), `mobile-09-table-00.png` (`kanji/霞.md`), `mobile-10-table-00.png` (`kanji/靖.md`), `mobile-11-table-00.png` (`kanji/鞠.md`), `mobile-12-table-00.png` (`kanji/頌.md`), `mobile-13-table-00.png` (`kanji/鼻.md`)

## Limits

- Visual captures are local Playwright headless Microsoft Edge renders of Python-Markdown output, not native Android app screenshots.
- Individual full-size page captures (`desktop-00.png`–`desktop-18.png`, `mobile-00.png`–`mobile-18.png`) and retained-kanji table captures `mobile-00-table-00.png`–`mobile-07-table-00.png` were not opened separately; all 19 pages were inspected via the six contact sheets and the five new kanji plus `鼻` via mobile table right-edge captures.
- External dictionary URLs were checked against the frozen JMdict/KANJIDIC2 extracts and captured publisher evidence in the packet rather than live web fetches.