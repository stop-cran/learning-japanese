Snapshot: 59230ef08293e50b4af071d2c73f55407a789032
Reviewer role: Independent read-only comprehensibility and scoped-coverage review (B234 R4)
Model: Gemini 4 Neon (`gemini-4-neon`)

## Verdicts by path

| Path | Scope | Comprehensibility | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/諒.md` | Full new article | CLEAN | CLEAN |
| `kanji/輔.md` | Full new article | CLEAN | CLEAN |
| `kanji/迪.md` | Full new article | CLEAN | CLEAN |
| `kanji/遥.md` | Full new article | CLEAN | CLEAN |
| `words/諒とする.md` | Full new article | CLEAN | NEEDS FIX |
| `words/啓迪.md` | Full new article | CLEAN | CLEAN |
| `words/輔翼.md` | Full new article | CLEAN | CLEAN |
| `words/遥か.md` | Full new article | CLEAN | CLEAN |
| `words/遥拝.md` | Full new article | CLEAN | CLEAN |
| `kanji/啓.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/拝.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |
| `kanji/翼.md` | Retained (changed passages & direct interactions) | CLEAN | CLEAN |

## Actionable findings

### 1. `words/諒とする.md` — Formal/written register is omitted from visible prose
- **Passages**:
  - Frontmatter: `tags: [kango, expression, suru-verb, formal, understanding]`
  - `## Meaning`: `諒とする means to judge what someone proposes, says or does to be reasonable, and to accept it.`
  - `## Distinctive meaning`: `諒とする judges another side's proposal, position or feelings to be reasonable and accepts them. 承知 and 了承 can simply acknowledge or agree, and 納得 describes being convinced oneself.`
- **Learning impact**: Frontmatter tags are not rendered on the card page (confirmed in `desktop-08.png`). Unlike `words/啓迪.md` and `words/輔翼.md`, which explicitly tell the learner those words are for reading recognition rather than ordinary modern speech, `words/諒とする.md` never tells the learner that `諒とする` is a formal, written/bookish expression (typical of official statements, business/political reporting, or formal writing, not casual conversation). An English-speaking learner comparing it against `承知`, `了承`, and `納得` could assume it differs only in nuance and misuse it in everyday speech.
- **Evidence**: `02-articles-02.txt` (`words/諒とする.md`), `desktop-08.png` (confirming `formal` tag is not displayed), and contrast with `words/啓迪.md` and `words/輔翼.md` (`02-articles-03.txt`).
- **Remedy**: Add one concise sentence in `## Meaning` or `## Distinctive meaning` explicitly noting that `諒とする` is a formal, written expression (used in official statements, press/organizational contexts, or formal prose), whereas `了承`, `承知`, and `納得` are used in ordinary speech and everyday business.
- **Severity**: Medium
- **Confidence**: High

## Optional suggestions (non-blocking)

1. **`kanji/輔.md`**:
   - Briefly gloss `ritsuryō system` on first mention (e.g., "Japan's ancient imperial legal-administrative system") so an English-speaking learner unfamiliar with the term understands the historical context of `すけ` and `大輔`.
   - Explicitly point out the visual contrast between `輔` (`車` on the left) and its substitute `補` (`衤` on the left, both sharing `甫` on the right), complementing the radical note already present in `words/輔翼.md`.
2. **`kanji/遥.md`, `words/遥か.md`, `words/遥拝.md`**:
   - When distinguishing `遥` (12 strokes) from the older form `遙` (14 strokes) for the spelling task (`遙か` and `遙拝` are graded `Wrong` in `-type-r4\installed-stdout.tsv`), add a brief visual cue (one dot on `辶` and the simpler 3-stroke top shared with `揺`/`謡`, vs. two dots on `⻌` and a 4-stroke top in `遙`) so learners can pick the right IME candidate at small font sizes without counting strokes.
3. **`words/遥拝.md`**:
   - Consider adding a brief dictionary-grounded note on `遥拝`'s historical/institutional contexts (such as shrine distant-worship sites `遥拝所` and prewar/wartime `宮城遥拝`, bowing from afar toward the Imperial Palace), which helps N1 learners recognize the word in modern Japanese history texts and contextualizes facing a fixed direction as in Digital Daijisen's `東方に向かって遥拝する`.
4. **`kanji/諒.md`**:
   - In `## Meaning and origin`, add readings beside `諒解` (`りょうかい`) and `諒察` (`りょうさつ`) on first mention to match `諒恕 (りょうじょ)`.

## Exact read and visual coverage

- **Shared read list (read fully in exact order, one `view` per response)**:
  1. `b234-59230ef08293-blind\shared-read-list.json`
  2. `b234-59230ef08293-blind\01-snapshot.json`
  3. `b234-59230ef08293-blind\02-articles-01.txt` (`kanji/諒.md`, `kanji/輔.md`)
  4. `b234-59230ef08293-blind\02-articles-02.txt` (`kanji/迪.md`, `kanji/遥.md`, `words/諒とする.md`)
  5. `b234-59230ef08293-blind\02-articles-03.txt` (`words/啓迪.md`, `words/輔翼.md`, `words/遥か.md`, `words/遥拝.md`)
  6. `b234-59230ef08293-blind\02-articles-04.txt` (`kanji/啓.md`, `kanji/拝.md`, `kanji/翼.md`)
  7. `b234-59230ef08293-blind\03-retained.diff`
  8. `b234-59230ef08293-blind\04-declarations.json`
  9. `b234-59230ef08293-blind\05-relevant-families-01.xml`
  10. `b234-59230ef08293-blind\05-relevant-families-02.xml`
  11. `b234-59230ef08293-blind\05-relevant-families-03.xml`
  12. `b234-59230ef08293-blind\06-publisher-evidence.json` (read fully across lines 1–300, 301–700, 701–EOF)
- **Additional packet files read**:
  - `b234-59230ef08293-blind\07-strokes.json`
  - `b234-59230ef08293-type-r4\installed-stdout.tsv`
  - `b234-59230ef08293-type-r4\without-target-declarations-stdout.tsv`
  - `b234-59230ef08293-render\results.json`
- **External linked dictionary pages consulted**:
  - `https://www.weblio.jp/content/%E9%81%A5%E6%8B%9D`
  - `https://kotobank.jp/word/%E9%81%A5%E6%8B%9D-653299`
  - `https://www.kanjipedia.jp/kotoba/0006958400`
- **Rendered images viewed directly** (11 images total):
  - Contact sheets: `desktop-contact-1.png`, `desktop-contact-2.png`, `mobile-contact-1.png`, `mobile-contact-2.png`
  - Mobile readings-table right-edge captures (all four new kanji): `mobile-03-table-00.png` (`kanji/諒.md`), `mobile-04-table-00.png` (`kanji/輔.md`), `mobile-05-table-00.png` (`kanji/迪.md`), `mobile-06-table-00.png` (`kanji/遥.md`)
  - Full desktop pages: `desktop-04.png` (`kanji/輔.md`), `desktop-06.png` (`kanji/遥.md`), `desktop-08.png` (`words/諒とする.md`)

## Limits

- Read-only review of the twelve B234 R4 article scopes in the blind packet; no Git commands, repo edits, or app builds were run.
- Visual checks used local Playwright headless Edge browser captures (`-render`), not native Android WebView/device rendering.
- Retained kanji mobile table captures (`mobile-00-table-00.png` through `mobile-02-table-00.png`) were not individually opened because `03-retained.diff` confirmed their readings tables were unchanged; their desktop and mobile pages were inspected via the contact sheets.