# B203 Confirmation Review — Comprehensibility & Scoped Coverage

## Snapshot & Provenance
- **Revised candidate:** signed LOCAL `fa83f731a870bb959707f7cd64e4b54c7b8a69bf` (`contentVersion` `b088cf159de0befb`), no uncommitted input.
- **Initial reviewed candidate:** `4dceeea9541e674633d5a7419694160651a6a6b7` (`contentVersion` `31b7c75578fc1f07`).
- **Accepted / selection base:** `32498175e80dfa17a5c3846d5a3c058bcd053bcd` (unpublished; official delivery unchanged at 1,038/1,228).
- **Reviewer / model (self-reported):** Comprehensibility & Scoped Coverage reviewer; runtime model `Gemini 4 Neon` (`gemini-4-neon`). Self-report alone is not independent execution provenance.
- **Execution:** Strictly serial (one tool call per turn), read-only, bounded to this batch; no subagents, background commands, file changes, or access denials.

## Scope (Fresh vs. Carried)
- **Assigned facets:** English-speaking learner comprehensibility; separately, scoped coverage. Unassigned facets (mechanical audit code, full linguistic/correctness audit, quiz-safety engineering, Android/phone/font certification) remain unreviewed.
- **Freshly verified inventories (SHA256):**
  - `b203-packet-fa83f731a870\inventory.json`: `063481c2ce382cc0407db8de98d8081e120bf1a4eb0ea767a738307e70ab9882` (63/63 files verified, 0 mismatches).
  - `b203-confirmation-fa83f731a870\inventory.json`: `c45b47725303f70a76c5c53b76b159b2111d629a8e527ae6a49188b7607fcab0` (110/110 files verified, 0 mismatches).
- **Freshly read text artifacts:** both `snapshot.txt` files; complete revised `common-01.txt`, `common-02.txt`, `reused-01.txt` (all 14 learner articles); `review-diff-01.txt`, `review-diff-02.txt`; `typing-current-report-01.txt`, `typing-current-stdout-01.txt`; `render-locations-01.txt`, `revised-render-01.txt`, and `b203-review-v1-right\results.json`.
- **Freshly hash-verified and serially visually inspected browser captures (14/14 images for the 4 changed articles, `contentVersion` `b088cf159de0befb`):**
  - Desktop 1280px (`b203-review-v1-render\`): `desktop-00.png` (`kanji/亮.md`), `desktop-01.png` (`kanji/伽.md`), `desktop-02.png` (`words/五.md`), `desktop-03.png` (`words/亮察.md`).
  - Mobile 390px (`b203-review-v1-render\`): `mobile-00.png` (`kanji/亮.md`), `mobile-01.png` (`kanji/伽.md`), `mobile-02.png` (`words/五.md`), `mobile-03.png` (`words/亮察.md`).
  - Mobile right-edge scrolled `left=251` (`b203-review-v1-right\`): `mobile-00-right.png` (`kanji/亮.md`), `mobile-01-right.png` (`kanji/伽.md`).
  - Unscaled mobile tiles (`b203-review-v1-right\`): `mobile-01-tile-01.png` (0–1400, `kanji/伽.md`), `mobile-01-tile-02.png` (1300–2394, `kanji/伽.md`), `mobile-03-tile-01.png` (0–1400, `words/亮察.md`), `mobile-03-tile-02.png` (1300–2245, `words/亮察.md`).
  - Visual observations: All 14 captures rendered cleanly with legible Japanese/English text, intact links, aligned table rows, full right-edge column visibility when scrolled (`left=251`), crisp rendering of `jinmeiyō` macron, `苦衷を―する` dash, and no front-matter leakage in `words/五.md`.
- **Carried from initial blind review (`4dceeea9541e674633d5a7419694160651a6a6b7`):** The 10 unchanged learner articles (`kanji/伊.md`, `kanji/伍.md`, `kanji/伶.md`, `kanji/五.md`, `kanji/人.md`, `kanji/察.md`, `kanji/藍.md`, `words/伊.md`, `words/伶人.md`, `words/伽藍.md`), unchanged source/family/comparison work (including fresh Weblio Daijisen `楽人` check), and their unchanged original browser captures with original qualified observations. No fresh external web fetches were run in this confirmation round.

## Reconciliation of Initial Findings
1. **Initial Finding 1 — `kanji/亮.md:38` (Minor, Comprehensibility: unexplained "undotted form" metadata jargon):** **RESOLVED.**
   - Revised text (`kanji/亮.md:38`): `Kanjipedia records [亮らか](https://www.kanjipedia.jp/kotoba/0007159700) (あきらか), clear or bright. 亮 writes あき and らか remains kana. This spelling is for recognition, not a selected reading question.`
   - Removes the unexplained `; the source metadata preserves the undotted form あきらか` clause while preserving the kanji/okurigana boundary (`亮` = `あき`, `らか` = kana) and the recognition-only distinction. Visually confirmed in `desktop-00.png`, `mobile-00.png`, and `mobile-00-right.png`.
2. **Initial Finding 2 — `kanji/伽.md:68-69` (Minor, Comprehensibility: dangling antecedent for "The source's name-use classification"):** **RESOLVED.**
   - Revised text (`kanji/伽.md:68-70`): `KANJIDIC2 lists 伽 as a name-use (jinmeiyō) kanji. That category does not make these Buddhist terms personal names. Name readings remain outside this lesson.`
   - Explicitly introduces the classification on the rendered card before referencing `That category`. Visually confirmed in `desktop-01.png`, `mobile-01.png`, and `mobile-01-tile-02.png`.

## Assessment of the Other Two Learner Changes
- **`words/亮察.md:27-33` (new attributed `する` + `を` construction):** **CLEAN (no regression).**
  - Explains the `を` object pattern with `する`, attributes `苦衷を―する` to Digital Daijisen's `了察／諒察` entry, explicitly explains the dictionary dash convention (`where the dash stands for the word`), provides full kana (`くちゅうをりょうさつする`) and a clear English translation (`to understand someone's distress with sympathy`), and clearly separates construction illustration from an attested `亮` spelling (`This illustrates the construction, not an attested use of the 亮 spelling.`). Visually confirmed in `desktop-03.png`, `mobile-03.png`, `mobile-03-tile-01.png`, and `mobile-03-tile-02.png`.
- **`words/五.md:9` (`typing_hint: Use the ordinary numeral kanji.`):** **CLEAN (no regression).**
  - Within comprehensibility and scoped coverage, the 31-character Type-only cue (`Spelling hint: Use the ordinary numeral kanji.` in `typing-current-stdout-01.txt`) is concise, natural, and unambiguous for English-speaking learners: it steers learners to `五` rather than the formal `伍` or digit `5` without giving away the answer, while preserving the N5 level, primary numeral explanation, and formal-spelling recognition boundary. Visually confirmed in `desktop-02.png` and `mobile-02.png` that the front-matter field does not leak into the article body.

## Per-File Verdicts
| File | Status in Confirmation | Comprehensibility | Scoped Coverage |
| --- | --- | --- | --- |
| `kanji/亮.md` | Freshly re-verified | **CLEAN** | **CLEAN** |
| `kanji/伊.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `kanji/伍.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `kanji/伶.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `kanji/伽.md` | Freshly re-verified | **CLEAN** | **CLEAN** |
| `words/亮察.md` | Freshly re-verified | **CLEAN** | **CLEAN** |
| `words/伊.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `words/伶人.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `words/伽藍.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `kanji/五.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `kanji/人.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `kanji/察.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `kanji/藍.md` | Carried from `4dceeea9541e` | **CLEAN** | **CLEAN** |
| `words/五.md` | Freshly re-verified | **CLEAN** | **CLEAN** |

## Findings / Regressions
- **None.** Both initial comprehensibility findings are resolved, and no comprehensibility or scoped-coverage regressions were introduced by the four revised learner files.

## Optional (Nonblocking)
- Unchanged optional polish notes carried from the initial review: `mode=gfm` hard-wrapped prose causing ragged mobile line breaks; mid-digraph wrap of `キ`/`ャ;` in `kanji/伽.md:65` at 390px (confirmed still present in `mobile-01-tile-02.png`); repo-internal phrasing ("frozen dictionary/source") in `kanji/伍.md:33` and `kanji/伶.md:40,56`; `kanji/伊.md:35-36` not naming `伊太利`/`伊太利亜` inline; optional formal/written register note in `words/亮察.md`.

## Limits
- Browser captures are Playwright headless Microsoft Edge renders of GitHub Markdown API (`mode=gfm`) with local responsive CSS — not Android app, physical-phone, or Android font certification.
- `words/五.md`'s `typing_hint` is front matter and does not appear in article browser captures; `typing-current-report-01.txt` and `typing-current-stdout-01.txt` are supplied JVM/source-traced caption/route evidence, not Compose or device visual proof.
- `reviewFollowupSources` (`了察`, `苦衷` on Digital Daijisen) were read as supplied context rather than independently re-fetched in this confirmation round.
- Mechanical audit-code edits (`tools/audit_n1_batch.py`, `tools/test_audit_n1_batch.py`, `tools/validate.py`), quiz-safety engineering, and full correctness/etymology audits are outside this assigned facet.