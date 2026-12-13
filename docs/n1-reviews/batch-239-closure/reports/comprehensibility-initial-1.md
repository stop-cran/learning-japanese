Snapshot: 7319917ece33fd879383b69fce9aab3d56174344
Model: Gemini 4 Neon (gemini-4-neon)
Review role: Independent read-only comprehensibility and scoped-coverage review (B239 R4, tree 857527090fa18a3b3899d7715bfa1e902648da40, base 552bab5ec40907b5f043731c5e25b06347e92c80)

## Per-path verdicts

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/綜.md` | Full new article | CLEAN | CLEAN |
| `kanji/綸.md` | Full new article | CLEAN | CLEAN |
| `kanji/耀.md` | Full new article | CLEAN | CLEAN |
| `kanji/聡.md` | Full new article | CLEAN | CLEAN |
| `words/錯綜.md` | Full new article | CLEAN | CLEAN |
| `words/聡明.md` | Full new article | CLEAN | CLEAN |
| `words/経綸.md` | Full new article | CLEAN | CLEAN |
| `words/栄耀.md` | Full new article | CLEAN | CLEAN |
| `kanji/明.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/栄.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/経.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/錯.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |

## Actionable findings

None.

## Review verification summary

- **Learner readability & readings:** Unfamiliar words, compounds, historical quotations, and reference citations across all 8 new articles and all changed passages in the 4 retained kanji carry hiragana readings suited to an English-speaking phone learner. Pronunciation aids are not conflated with taught spellings: `words/経綸.md` explicitly separates the modern pronunciation aids (`しょうか`, `おこなう`) from the 1868 Charter Oath's historical kana (`しゃうか`, `行ふ`) and `盛に` (`盛んに`), and `words/栄耀.md` explicitly distinguishes the JMdict-marked outdated reading `えよう` (with the `坊っちゃん` attribution) from the practised `えいよう`.
- **"Recognition example", "source-only", and reading-quiz omission:** On `綜`, `綸`, `耀`, and `聡`, the distinction between attested recognition examples (`Recognition example, not a reading question on this card`) and unattested reference readings (`source-only: ...`, with the table preamble present on `綜`, `綸`, `耀` and omitted on `聡` where no row is source-only) is clear. All four collision notes (`綜`/`ふ`, `綸`/`竜` `りん`, `耀`/`陶` `よう`, `聡`/`菊` `きく`) clearly explain why reading questions are omitted, that the kanji remains in the meaning quiz, and that readings stay in card metadata.
- **Senses, etymology, and phonetic transfer:**
  - `綜` cleanly connects gathering/intermingling to the loom part (`おさ`/`へ`, `綜絖`), notes `総` interchangeability, and frames `宗` as giving `ソウ` in `綜` without overgeneralizing to look-alike `崇` (read `スウ`).
  - `綸` connects twisted silk cord to governing (`経綸`) and the emperor's words (`綸言`, with Daijisen's fine-thread-to-thick-cord explanation), explains `綸子`'s `唐音` (`綾子`), and accurately separates `侖` look-alikes read `リン` (`輪`, `倫`) from `論` (`ロン`).
  - `耀` explains `光` + `翟` (`テキ` → `エウ`/`ヨウ`) and keeps `躍`/`濯` as visual look-alikes without claiming `ヨウ`; `曜` transfers `ヨウ` cleanly.
  - `聡` connects `耳` (sharp hearing) to quick understanding/wisdom, explains older `聰` (`悤`) vs modern `公` over `心`, and transfers cleanly to `総` (and unsolved `窓`, also `ソウ`).
- **Word cards & typing behavior:** All four word cards teach their declared senses with well-chosen dictionary/historical examples, clear register/spelling labels (`rarely used`, `search-only`, `usually written in kana`, `archaic`, `outdated`, `formal or literary term`), and accurate contrasts (`錯綜` vs `錯雑`/`交錯`/`複雑`/`混乱`; `聡明` vs `賢明` with concrete examples and derived noun `聡明さ`; `経綸` uniting two thread words `経` and `綸`, contrasted with homophone `競輪`; `栄耀` covering both senses, `栄華`/`栄耀栄華`, `贅沢`/`繁栄`, and homophone `栄養`). Both `-type-r4` TSVs confirm `Exact`/`KanaOnly`/`Wrong` grading matches the cards (`錯そう`, `聰明`, `競輪`, `えよう` all rejected as `Wrong`; primary kanji `Exact`, primary kana `KanaOnly`).
- **Retained kanji changes:** All four diffs (`明`, `栄`, `経`, `錯`) add accurate reciprocal links, readings, glosses, and JMdict entry IDs matching each card's existing format; `kanji/栄.md`'s added note that `栄耀`'s `よう` belongs to `耀` (not `栄`'s `ヨウ`) directly prevents learner confusion and parallels the existing `栄養` note.

## Optional suggestions (non-blocking)

1. **`kanji/耀.md` (Meaning and origin):** `炫耀 (げんよう)` has a reading and appears as a Daijisen example of "shine with light," but unlike `栄耀` and `光耀` it has no individual gloss. Adding a short gloss (e.g., `"dazzling brilliance"`) would make it self-contained for a phone learner.
2. **`kanji/聡.md` (Meaning and origin):** `聡哲 (そうてつ)` has a reading and appears as a Kanjipedia example of "clever; wise; hearing well and understanding," without an individual gloss (unlike `聡敏` in Readings). Adding a short gloss (e.g., `"wise; sagacious"`) would improve parity.

## Exact read and visual coverage

- **Text/data files read fully (in exact order, one direct `view` per turn):**
  - `-blind\shared-read-list.json`
  - `-blind\01-snapshot.json`
  - `-blind\02-articles-01.txt` (`kanji/綜.md`)
  - `-blind\02-articles-02.txt` (`kanji/綸.md`, `kanji/耀.md`)
  - `-blind\02-articles-03.txt` (`kanji/聡.md`, `words/錯綜.md`)
  - `-blind\02-articles-04.txt` (`words/聡明.md`, `words/経綸.md`, `words/栄耀.md`)
  - `-blind\02-articles-05.txt` (`kanji/明.md`, `kanji/栄.md`, `kanji/経.md`)
  - `-blind\02-articles-06.txt` (`kanji/錯.md`)
  - `-blind\03-retained.diff`
  - `-blind\04-declarations.json`
  - `-blind\05-relevant-families-01.xml`
  - `-blind\05-relevant-families-02.xml`
  - `-blind\06-publisher-evidence.json` (split across 3 ranges: lines 1–450, 451–950, 951–EOF)
  - `-render\results.json`
  - `-type-r4\installed-stdout.tsv`
  - `-type-r4\without-target-declarations-stdout.tsv`
- **Visual captures inspected directly (12 images total, all clean with no clipping, overflow, or broken markup):**
  - Contact sheets: `mobile-contact-1.png`, `mobile-contact-2.png`, `desktop-contact-1.png`, `desktop-contact-2.png`
  - Mobile kanji table right-edge captures: `mobile-00-table-00.png` (`明`), `mobile-01-table-00.png` (`栄`), `mobile-02-table-00.png` (`経`), `mobile-03-table-00.png` (`綜`), `mobile-04-table-00.png` (`綸`), `mobile-05-table-00.png` (`耀`), `mobile-06-table-00.png` (`聡`), `mobile-07-table-00.png` (`錯`).

## Limits

- Visual captures are local Playwright headless Microsoft Edge browser renders (`-render\results.json`), not native Android phone renders.
- Individual full-page screenshots (`desktop-00.png`..`11.png`, `mobile-00.png`..`11.png`) were inspected via the four contact sheets plus all eight mobile table right-edge captures, as no rendering anomaly required zooming into an individual full-page capture (and the runtime caps retained images in context at 10).
- Linked external dictionary URLs and linked neighbor articles outside the 12-path snapshot (e.g., `総.md`, `竜.md`, `陶.md`, `菊.md`, `輝く.md`) were not fetched live; verification relied on the pinned JMdict families and publisher-evidence captures in `-blind\`.
- Read-only review of the 12 listed article scopes; no Git, commands, edits, or publication performed.