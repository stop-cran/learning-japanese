Snapshot: 87919d6d087083f727bf01fd30513ef7aa9c5110 (contentVersion 0f55c38aad02f21e; initial snapshot 1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1; accepted base 03ab49d3433cd84540495b3de317877f33a68f0f; bounded read-only confirmation, no uncommitted changes).

Scope:
- Assigned facet: Bounded confirmation of Comprehensibility and Scoped Coverage for an English-speaking learner (preserving the initial blind report; Correctness and Consistency/Quiz Safety remain unassigned).
- Model: Gemini 4 Neon (`gemini-4-neon`).
- Confirmation-packet files read in full: `snapshot.txt`, `original-comprehensibility-01.txt`, `common-kanji-01.txt` (`kanji/啄.md`, `kanji/喬.md`, `kanji/嘉.md`, `kanji/圭.md`), `common-words-01.txt` (`words/啄木.md`, `words/喬木.md`, `words/圭角.md`), `review-diff-01.txt`, `review-diff-02.txt`, `render-locations-01.txt`.
- Confirmation-packet files NOT read: `original-consistency-01.txt`, `original-correctness-01.txt`, `source-addendum-01.txt`, `families-01.txt`, `family-index-01.txt`, `comparison-01.txt`, `committed-packages-01.txt`, `committed-runtime-01.txt`, `ledger-diff-01.txt`, `mechanical-summary-01.txt`, `native-current-01.txt`, `proof-bindings-01.txt`, `word-cases-01.txt`, `word-pair-red-green-01.txt`, `serial-*.txt`, `inventory.json`. The 10 unchanged shared articles (`kanji/叶.md`, `kanji/哉.md`, `words/叶う.md`, `words/叶える.md`, `words/嘉納.md`, `words/快哉.md`, `kanji/快.md`, `kanji/木.md`, `kanji/納.md`, `kanji/角.md`) were not freshly re-read.
- Revised browser-render images actually viewed (18 of 18 under `b205-review-corrections-v1-render`; 0 unseen; headless Edge GFM/local-CSS captures, NOT Android or physical-phone evidence):
  - Desktop 1280px (7): `desktop-00.png` (啄), `desktop-01.png` (喬), `desktop-02.png` (嘉), `desktop-03.png` (圭), `desktop-04.png` (啄木), `desktop-05.png` (喬木), `desktop-06.png` (圭角).
  - Mobile 390px full (7): `mobile-00.png` (啄), `mobile-01.png` (喬), `mobile-02.png` (嘉), `mobile-03.png` (圭), `mobile-04.png` (啄木), `mobile-05.png` (喬木), `mobile-06.png` (圭角).
  - Mobile 390px right-edge tables (4): `mobile-00-table-00.png` (啄), `mobile-01-table-00.png` (喬), `mobile-02-table-00.png` (嘉), `mobile-03-table-00.png` (圭).
  - Visual check result: All 18 renders are crisp and legible, with no clipping outside scrollable tables, full right-edge table reachability on 390px mobile, and clean glyph rendering (including `豖` in `kanji/啄.md` and `字通 (じつう)` in `kanji/圭.md`).

Prior Finding & Optional-Note Dispositions:
- H1 (Minor | Comprehensibility | `kanji/圭.md:23`): **Resolved.** Line 23 now reads `"The Japanese character dictionary 字通 (じつう) classifies the character as a pictograph of that ritual object."` (no bare kanji without kana/gloss, no dangling `"separate"` reference), and `Metadata:` on line 43 aligns to `[Digital Daijisen and the character dictionary 字通 (じつう), 圭]`. Visually verified in `desktop-03.png` and `mobile-03.png`.
- Optional (`kanji/圭.md:37`, `"frozen metadata"`): **Resolved.** Now reads `"KANJIDIC2, the source used here, lists no kun readings for 圭."`
- Optional (`words/啄木.md:33`, `biwa` gloss): **Resolved.** Now reads `"a separately headed title for biwa (Japanese lute) music."`
- Optional (`kanji/納.md:40`, `ノウ` table cell): **Optional / not applied (unchanged).** Acceptable; the retained `納` card is unchanged and its prose immediately below the table explains that `ノウ` remains outside the reading-question selection.

Regression Check on Other Corrections:
- `kanji/喬.md` & `words/喬木.md` (recognition vs. current production): Clear, consistent guidance to learn `喬木` for recognition and prefer `高木 (こうぼく)` today; revised examples cleanly model recognition in texts. No comprehensibility or coverage regression.
- `kanji/喬.md:32,34` (`喬い` allocation): Clear reference spelling, explicit okurigana split (`喬` writes `たか`, `い` remains in kana), and clear contrast with `[高い](../words/高い.md)`. No regression.
- `kanji/啄.md:36` (`つつ.く`) & `kanji/嘉.md:34` (`よい`): Bounded, learner-clear source-only explanations that give character-reading meaning without fabricating unverified written word examples. No regression.
- `kanji/嘉.md:44` (`嘉`/`佳` lexical boundary): Concrete and balanced (`嘉日/佳日 (かじつ)` vs. JMdict `嘉納` not listing `佳納`), avoiding false compartments. No regression.
- `words/啄木.md:27` (`きつつき` vs. `たくぼくちょう`): Clear distinction between the whole-word reading `きつつき` and the regular on reading `たくぼくちょう` for `啄木鳥`. No regression.
- `words/圭角.md:28` (`角` navigation boundary): Clear separation between what the linked `[角](角.md) (かど)` article teaches (corners and edges) and the shared figurative harshness sense. No regression.

Verdicts (7 revised articles only; Comprehensibility / Scoped Coverage; Correctness and Consistency unassigned):
- `kanji/啄.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/喬.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/嘉.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `kanji/圭.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/啄木.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/喬木.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN
- `words/圭角.md`: Comprehensibility CLEAN | Scoped Coverage CLEAN

Findings:
- None (0 actionable comprehensibility or scoped-coverage defects in the 7 revised articles).

Optional:
- `kanji/喬.md:23` and `words/喬木.md:15`: Both newly refer to `Nikkoku` (`"The cited Nikkoku entry notes..."` / `"Nikkoku notes..."`) in the opening paragraph without glossing `Nikkoku` as a Japanese dictionary (*Nihon Kokugo Daijiten*). Nonblocking because it is in Latin script and does not obscure the Japanese usage point (`高木` preferred today), but briefly glossing it (e.g., `"the Japanese dictionary Nikkoku"`) or using `"dictionaries"` would make the opening prose even more self-contained for English learners.

Limits:
- Visual inspection covers all 18 revised headless-Edge GFM/local-CSS captures only; it does not certify native Android rendering, physical phones, system CJK fonts, or accessibility.
- The 10 byte-identical shared articles and the original 49 images were not re-read or re-inspected; their initial verdicts and limitations remain unchanged.
- Correctness and Consistency/Quiz Safety (including the `喬木`/`杏` exclusion and native quiz-engine checks) remain unassigned and unreviewed.
- Carried publisher/source observations were not freshly re-fetched from live external sites.
- This is a bounded confirmation of the initial report, not a new blind review or publication approval.