B212 R4 Confirmation — Comprehensibility & Scoped Coverage
Candidate: `52d1624e4858c88ea178d152c244aebbf5fef80d` (contentVersion `6fde336e0bbc98cb`, base `55bedc330a7a29e254e796ed8a055145e7449ea9`, prior R1 `bac2bbe339968548cf51a8fd91299f343bec41f3`)
Response model: `gemini-4-neon` (Gemini 4 Neon)

### Per-article verdicts

| Article | Scope | Comprehensibility (assigned facet) | Scoped coverage |
| --- | --- | --- | --- |
| `kanji/晋.md` | Full | CLEAN | CLEAN |
| `kanji/智.md` | Full | CLEAN | CLEAN |
| `words/西晋.md` | Full (bytes unchanged since R1) | CLEAN | CLEAN |
| `kanji/西.md` | Changed passages + direct interactions | CLEAN | CLEAN |
| `words/叡知.md` | Changed passages + direct interactions | CLEAN | CLEAN |

### Findings vs. optional ideas

- **Substantive findings / regressions:** None. All five articles are **CLEAN** on both comprehensibility and scoped coverage.
- **R1 finding resolution (`kanji/智.md`):** Confirmed **RESOLVED**. The pipeline jargon `"The frozen character entry has no kun readings."` (R1 line 42) is replaced at line 44 with plain learner-facing text: `"KANJIDIC2 lists チ for 智 and gives no kun readings. Kanjipedia also lists the kun readings ちえ and さとい, but in 叡智 (えいち), 智 is read ち."` Splitting `## Notes` into three short paragraphs and clarifying `知`/`智` substitution (`叡智` vs `叡知`, not reversible for `知る`, line 40) further improves readability.
- **Other revised teaching checked:**
  - `kanji/西.md`: The pre-existing misplaced kun example `西日本 にしにほん` is fixed—moved from the `サイ` row (line 29) to `にし` as `西日本 にしにほん (western Japan)` (line 31). Removing `西晋` from `## Common words` while retaining `[西晋](../words/西晋.md) せいしん (Western Jin)` in the `セイ` Readings row (line 28) keeps the N5 starter card's common-words list appropriate while preserving the reciprocal link and reading allocation. Bullet 1 of `## Notes` (line 41) is clearer (`Compare セイ in 西洋 ... with サイ in 関西 ... In 東西 ..., サイ becomes ざい.`), and the expanded `Metadata:` citations (line 45) render cleanly.
  - `words/叡知.md`: Line 27 (`## How the kanji combine`) adds inline `(えいち)` for `叡智` and contrasts the Ryukyus slogan (`叡知`) with Sophia University's use of `叡智` for wisdom gained through study, without copying publisher text or overclaiming frequency, while keeping the typing-prompt cue (`叡知`, with `知`) explicit.
  - `kanji/晋.md`: Only `Metadata:` (line 44) changed to label each cited JMdict entry; no teaching or coverage regression.
  - `words/西晋.md`: File bytes unchanged (`42a802a28c16d2907cea1a6f70ca90a0372f6c19b6c38ccedf04744286be93e1`); R1 CLEAN verdicts carry forward.
- **Optional non-blocking polish idea (not a finding):** In `words/叡知.md:37` (`## Distinctive meaning`), `"The university's slogan"` remains unambiguous because only Ryukyus is called a tagline/slogan, though naming `"The Ryukyus slogan"` would make the referent immediate now that two universities appear above.

### Direct checks, carried checks, and limits

- **Direct text/data reads (`b212-52d1624e4858-confirmation-teaching`):** directory listing, `01-snapshot.json`, `02-since-prior.diff`, `03-articles.txt` (all five full articles), `05-source-evidence.json`, and `b212-52d1624e4858-render\results.json`.
- **Direct pixel reads (`b212-52d1624e4858-render`):** `desktop-00.png`, `mobile-00.png` (`kanji/晋.md`); `desktop-01.png`, `mobile-01.png` (`kanji/智.md`); `desktop-02.png`, `mobile-02.png`, `mobile-02-table-00.png` (`kanji/西.md`); `desktop-03.png`, `mobile-03.png` (`words/叡知.md`). All nine inspected renders are legible, properly wrapped at 390px, and unclipped (including `西晋` and `西日本` in `mobile-02-table-00.png`).
- **Carried from R1:** `words/西晋.md` full text and R1 pixel inspection (`desktop-04.png`, `mobile-04.png`), plus `kanji/晋.md` and `kanji/智.md` mobile right-edge table crops (`mobile-00-table-00.png` and `mobile-01-table-00.png`, whose SHA256 hashes in `results.json` match R1 identically), and R1 blind-packet dictionary/gate reads.
- **Reading and pixel limits:** Render captures are local Python-Markdown + Playwright headless Edge previews (`1280px` and `390px`), not native Android reader UI or physical device runs. External URLs (including Sophia University) were not live-fetched in this pass; verification relied on `05-source-evidence.json`. No publisher prose or examples were copied. Unassigned facets (schema/frontmatter lint, primary-source live fetch, stroke geometry, quiz-selector mechanics) are not adjudicated here.