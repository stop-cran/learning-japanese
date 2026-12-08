# Batch 217 Final Recheck (R3): Learner-Comprehensibility & Scoped Coverage

Candidate: `e90c017fb2a18a4e30302bfc5f6ccf76024952da` (parent `ed78ce679a5b9bc2709b61c77770e6be6894be78`, contentVersion `b9457d5ea90bf8a2`).

## Per-Path Status (All 16 Paths)

| Path | Comprehensibility | Scoped Coverage |
| --- | --- | --- |
| `kanji/洲.md` | CLEAN | CLEAN |
| `kanji/洵.md` | CLEAN | CLEAN |
| `kanji/洸.md` | CLEAN | CLEAN |
| `kanji/浩.md` | CLEAN | CLEAN |
| `kanji/淳.md` | CLEAN | CLEAN |
| `words/五大洲.md` | CLEAN | CLEAN |
| `words/洵美.md` | CLEAN | CLEAN |
| `words/洸洋.md` | CLEAN | CLEAN |
| `words/浩然.md` | CLEAN | CLEAN |
| `words/淳良.md` | CLEAN | CLEAN |
| `kanji/五.md` | CLEAN | CLEAN |
| `kanji/大.md` | CLEAN | CLEAN |
| `kanji/洋.md` | CLEAN | CLEAN |
| `kanji/然.md` | CLEAN | CLEAN |
| `kanji/美.md` | CLEAN | CLEAN |
| `kanji/良.md` | CLEAN | CLEAN |

## Verification of R2→R3 Edits in Learner Context

1. **`kanji/洲.md` (Metadata line):** Splitting Digital Daijisen into `[洲, character readings](https://kotobank.jp/word/洲-526146)` and `[州／洲, noun spellings](https://kotobank.jp/word/州-526126)` resolves the citation alignment: the Readings table's statement that Digital Daijisen classifies `す` as a *kun* reading is now directly backed by the `洲` character entry (`526146`), while `州-526126` continues to back the shared noun spellings. Clear and non-disruptive for learners.
2. **`words/浩然.md` (Meaning, example 2):** Revising the English translation from *"Amid everyday strife, where can one find such untroubled ease?"* to *"Amid everyday strife, where can one find a sense of ease and inner freedom?"* (with Japanese and kana unchanged) strengthens learner comprehension by making `浩然`'s unconstrained breadth (*inner freedom*) visible alongside `安楽` (*ease*), and removes the unanchored demonstrative *"such"*.

## Explicit Distinction: `醇良` vs. `純良` (`words/淳良.md`, `kanji/淳.md`)

- **`醇良` (`じゅんりょう`)** is an alternate kanji spelling headed under the **same Digital Daijisen entry** as `淳良` (`じゅん‐りょう【×淳良／×醇良】`, `530192`), sharing the human-character meaning ("simple and kind at heart").
- **`純良` (`じゅんりょう`, with `糸`)** is a **separate dictionary word/entry** (JMdict `1615510`; Digital Daijisen `530191`) that overlaps with `淳良` for a person's good nature **but also** carries a second sense for an unadulterated, high-quality product—a sense that does not belong to `淳良`/`醇良`.
- Both `words/淳良.md` (Synonyms & Distinctive meaning) and `kanji/淳.md` (Notes) draw this boundary accurately, and `typing_hint: First kanji has 氵 beside 享.` unambiguously specifies `淳良`.

## Reconciliation of Earlier Optional Observations (All Non-Blocking)

1. **`words/浩然.md` (`浩然の気` link):** Still `https://kotobank.jp/word/浩然-62538` (unchanged in R3). Recorded check (`15-links.json`) confirms HTTP 200 and `04-declarations.json` confirms ID `62538` resolves to `こうぜん‐の‐き【×浩然の気】`. Remains a purely cosmetic optional note; no learner impact.
2. **`words/洸洋.md` (critical/sprawl sense of `洸洋`):** Unchanged in R3. JMdict `1875800` includes *"incoherent"* alongside *"unfathomable"* and *"great expanse of water"*. Focusing the learner card on Digital Daijisen / Seisenban NKD's primary expansive-water and far-reaching-thought senses without introducing *"incoherent"* is pedagogically sound for beginners; remains optional/closed without action needed.
3. **`kanji/洸.md` & `kanji/淳.md` (*Shin Jigen* attribution):** Unchanged in R3. Prose cites *Shin Jigen* inline for the phonetic element while Metadata lists linked online sources (KANJIDIC2, Kanjipedia, Kotobank, JMdict). Because *Shin Jigen* is already attributed inline and has no web URL, this creates no comprehension gap; remains a minor optional consistency note.

## Remaining Actionable Findings

None.

## Disclosure: Read, Directly Viewed, Accepted as Recorded, and Limits

- **Read directly in full (`b217-e90c017fb2a1-blind`):** `shared-read-list.json` and all 11 named files (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json` across 3 bounded reads, `05-selected-families.xml`, `17-since-initial-review.diff`, `17-repair-sources.json`, `18-preselection-controls.json`), plus `11-render-index.json` and `15-links.json`.
- **Read directly in full (`b217-e90c017fb2a1-source-supplement`):** `00-binding.json`, `01-extra-jmdict.xml` (entry `1588880`, `大きい`).
- **Directly viewed R3 render captures (`b217-e90c017fb2a1-render`, all verified `contentVersion b9457d5ea90bf8a2`):**
  - `desktop-03.png`, `mobile-03.png`, `mobile-03-table-00.png` (`kanji/洲.md`): Updated Digital Daijisen character-readings and noun-spellings links render cleanly on desktop and mobile; right-edge Readings table shows the full "Typical words" column with no truncation.
  - `desktop-14.png`, `mobile-14.png` (`words/浩然.md`): Revised second example translation (*"...a sense of ease and inner freedom?"*) wraps cleanly on desktop and mobile with all links, bolding, and section structure intact.
- **Accepted as recorded:** External HTTP 200 checks (`15-links.json`), repair publisher hash/heading bindings (`17-repair-sources.json`), and preselection reading-option trials (`18-preselection-controls.json`).
- **Limits:** Local Python-Markdown desktop/mobile captures do not verify native Android rendering, device fonts, or live SRS scheduling; external dictionary pages and NDL scans were not re-fetched live. No access denials occurred.