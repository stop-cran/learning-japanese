Independent blind comprehensibility and scoped-coverage review of B221 candidate `57917d87b9f66f9daca8555d5c309eb2fed81c4f` (public parent `69ee4e1e514ab7d26cf12b79098e50eb833f67d4`).

### 11-Row Verdict Table

| Path | Comprehensibility | Scoped Coverage | Basis |
| --- | --- | --- | --- |
| `kanji/瑞.md` | CLEAN | CLEAN | Full article read (`02-articles-01.txt`); `desktop-03.png`, `mobile-03.png`, `mobile-03-table-00.png` viewed directly. |
| `kanji/瑳.md` | CLEAN | CLEAN | Full article read (`02-articles-01.txt`); `mobile-04.png`, `mobile-04-table-00.png` viewed directly. |
| `kanji/瑶.md` | CLEAN | CLEAN | Full article read (`02-articles-01.txt`); `mobile-05.png`, `mobile-05-table-00.png` viewed directly. |
| `words/瑞宝章.md` | CLEAN | CLEAN | Full article read (`02-articles-01.txt`); `mobile-09.png` viewed directly. |
| `words/瑞々しい.md` | CLEAN | CLEAN | Full article read (`02-articles-01.txt`); `mobile-08.png` viewed directly. |
| `words/切瑳.md` | CLEAN | CLEAN | Full article read (`02-articles-02.txt`); `mobile-07.png` viewed directly. |
| `words/瑶池.md` | CLEAN | CLEAN | Full article read (`02-articles-02.txt`); `mobile-10.png` viewed directly. |
| `kanji/切.md` | CLEAN | CLEAN | Full article (`02-articles-02.txt`) and diff (`03-retained.diff`) read; `mobile-00-table-00.png` viewed directly. |
| `kanji/宝.md` | CLEAN | CLEAN | Full article (`02-articles-02.txt`) and diff (`03-retained.diff`) read; `mobile-01-table-00.png` viewed directly. |
| `kanji/池.md` | CLEAN | CLEAN | Full article (`02-articles-02.txt`) and diff (`03-retained.diff`) read; `mobile-02-table-00.png` viewed directly. |
| `kanji/章.md` | CLEAN | CLEAN | Full article (`02-articles-02.txt`) and diff (`03-retained.diff`) read; `mobile-06-table-00.png` viewed directly. |

### Actionable Issues

None. All 11 paths meet the comprehensibility and scoped-coverage criteria for an English-speaking learner under `00-readme.txt` and issue 60 comment `7058679348` point 4.

### Facet Assessment

- **Translations & readings:** All English glosses are accurate, idiomatic, and aligned with `05-selected-families.xml` and `04-declarations.json`. Every new kanji card clearly separates quizzed readings from recognition-only (`スイ` on `瑞`) and source-only readings (`しるし` on `瑞`, `みが.く` on `瑳`, `たま` on `瑶`), explains notation that can trip English learners (`みず-` affix hyphen, `々` repetition in `瑞々しい`, `セツ` → `せっ` before `さ` in `切瑳`, Grade 9 name-use status), and gives full hiragana readings for every word example. All eight example sentences across the four new words match their parenthetical readings syllable-for-syllable.
- **Example contrasts:** Each new word provides two distinct, natural contexts matching issue 60 comment `7058679348` point 4:
  - `words/瑞宝章.md`: personal receipt for long public service vs. historical classification as a Meiji-era decoration.
  - `words/瑞々しい.md`: fresh crisp vegetables (kanji spelling `瑞々しい`) vs. youthful glowing skin (usual kana spelling `みずみずしい`, explicitly noted so learners do not mistake it for a different adjective), plus i-adjective inflections.
  - `words/切瑳.md`: studying under a teacher (`切瑳を重ねた`) vs. daily efforts bearing fruit (`日々の切瑳が実を結んだ`), with `切瑳する` stated as the verb form.
  - `words/瑶池.md`: general legend of immortals living there vs. the story of the king meeting the Queen Mother of the West (`西王母`).
- **Boundaries among similar forms:** Strong and explicit throughout: `瑞` vs. `端`/`瑠`/`環` and `印` (しるし); `瑳` vs. `磋` (王 vs. 石, including `切瑳`/`切磋` equal spellings vs. `切磋琢磨` usually with `磋`), `差`/`佐`/`理`, and `磨`/`研`; `瑶` vs. older 14-stroke `瑤` (explicitly directing learners to the 13-stroke form), `揺`/`謡`/`理`, and ordinary `玉`; `瑞宝章` vs. `勲章`/`表彰`/`賞`; `瑞々しい` vs. `若々しい`/`新鮮`/`生き生き`/`つやつや`; `切瑳` vs. `努力`/`励む`/`琢磨`/`磨く` and `切磋琢磨`; `瑶池` vs. ordinary `池`, `仙人`, `神話`.
- **Retained kanji interactions & navigability:** All four retained kanji diffs (`kanji/切.md`, `kanji/宝.md`, `kanji/池.md`, `kanji/章.md`) match each card's existing punctuation style, preserve all existing readings/notes, and update Notes on `kanji/宝.md` ("compounds 宝石 and 瑞宝章") and `kanji/池.md` ("inside 電池 and 瑶池") to stay consistent with their Readings tables. All 8 required reciprocal kanji↔word links are present in both directions.
- **Visual renders (directly observed):** All 15 inspected captures (`desktop-03.png`, `mobile-03.png`, `mobile-03-table-00.png`, `mobile-04.png`, `mobile-04-table-00.png`, `mobile-05.png`, `mobile-05-table-00.png`, `mobile-07.png`, `mobile-08.png`, `mobile-09.png`, `mobile-10.png`, `mobile-00-table-00.png`, `mobile-01-table-00.png`, `mobile-02-table-00.png`, `mobile-06-table-00.png`) render cleanly with no clipped prose, broken Markdown, or malformed links. On mobile, kanji Readings tables horizontally scroll as expected, and all 7 far-edge table views (`mobile-00-table-00.png` through `mobile-06-table-00.png`) show the complete `Typical words` cells with readable wrapping.

### Optional Suggestions (Non-Blocking)

1. `words/瑶池.md` (Meaning examples): Both English translations use the pinyin name "Yaochi" for `瑶池` (`ようち`). Context makes the reference clear, though a brief parenthetical on first mention (e.g., `Yaochi (the jade pond)`) could help English readers unfamiliar with Chinese pinyin connect "Yaochi" to `ようち` immediately.
2. `words/切瑳.md` (Meaning examples): The prose notes `切瑳する is the verb`, while both examples use `切瑳` as a noun (`切瑳を重ねた`, `日々の切瑳が実を結んだ`). Showing one `切瑳する` use in a future revision would illustrate the suru-verb usage directly, though the current pair is already clear and natural.

### Direct Checks vs. Measured Evidence & Limits

- **Directly read/checked:** All 9 files in `shared-read-list.json` (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `03-retained.diff`, `04-declarations.json` in ranges 1–200, 201–400, 401–604, `05-selected-families.xml`, `17-since-initial-review.diff`, `17-since-r2-review.diff`); issue 60 comment `7058679348` fetched freshly via `gh api`; 15 render PNGs visually inspected as listed above.
- **Accepted as recorded (not freshly rerun):** `10-gates.json`, `11-render-index.json`, `15-links.json` (87 local links and 15 external URLs HTTP 200), `16-canonical-validator.txt` (`0 error(s)`), `19-reciprocity.json` (`directionsFailed: []`, `requiredAbsent: []`), `21-word-examples.json` (0 exact-sentence matches on the 4 named Kotobank pages), `gate-grammar.txt`.
- **Limits:** Desktop renders other than `desktop-03.png` and full-page mobile views for the 4 retained kanji (`mobile-00.png`, `mobile-01.png`, `mobile-02.png`, `mobile-06.png`) were not individually opened beyond their far-edge table captures (which cover the changed Readings rows); local HTML renders are not Android handset, font, or scheduling acceptance. External dictionary pages (Kotobank, Kanjipedia, Cabinet Office) were not freshly fetched during this comprehensibility pass.