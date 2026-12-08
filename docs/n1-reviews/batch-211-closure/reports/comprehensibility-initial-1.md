# B211 Blind Comprehensibility & Scoped Coverage Review

## Snapshot
- Frozen snapshot: `6d680c5aa3b09bfaa8cc68d3f0d6c60819a0be74`
- Base / selection: `6283e4e6e10b73a1b43cc6838196f0a40443dd3b` (no integration merge)
- `contentVersion`: `d6f862867af45156`
- `manifestSha256`: `1ced7fedf90cfcc3b4ccc2ab0c1309d80f724e53e326075257cab81b25bdadab`

## Scope
- **Assigned facets:** Comprehensibility (primary) and Scoped Coverage (separate verdict). All other facets remain unassigned.
- **Model evidence:** Exposed response-model identifier `gemini-4-neon` (Gemini 4 Neon).
- **Packet files examined:**
  - `b211-packet-6d680c5aa3b0`: `snapshot.txt`, `inventory.json`, `comprehension-agent-01.txt`, `rubric-01.txt`, `n1-contract-01.txt`, `review-contract-01.txt`, `content-contract-01.txt`, `content-contract-02.txt`, `common-01.txt`, `common-02.txt`, `changed-01.txt`, `reused-01.txt`, `primary-01.txt`, `source-publisherObservations-01.txt`, `scope-readingDispositions-01.txt`, `source-characterEntries-01.txt`, `comparison-02.txt`, `comparison-03.txt`, `comparison-16.txt`.
  - `b211-mechanical-6d680c5aa3b0`: `snapshot.txt`, `manifest-01.txt`, `native-type-report-01.txt`, `render-locations-01.txt`, `render-locations-02.txt`, `render-layout-facts-01.txt`, `render-layout-facts-02.txt`.
  - `b211-author-v3-render`: `results.json`.
- **Actual browser captures inspected (all 43 individual captures at full pixel resolution; contact sheets not used as substitutes):**
  - Desktop (16): `desktop-00.png` through `desktop-15.png` (indices `00 宿; 01 意; 02 日; 03 旭; 04 昂; 05 昌; 06 昴; 07 晃; 08 気; 09 軒; 10 隆; 11 意気軒昂; 12 旭日; 13 昴宿; 14 晃晃; 15 隆昌`).
  - Mobile (16): `mobile-00.png` through `mobile-15.png`.
  - Mobile right-scrolled table edges (11): `mobile-00-table-00.png` through `mobile-10-table-00.png`.
  - **Pixel result:** All 43 captures match `contentVersion d6f862867af45156`, show clean table alignment, reachable right-edge `Typical words` columns on mobile without text clipping, clean wrapping, and legible Japanese glyphs (including rarer/name-use glyphs `旭`, `昂`, `昌`, `昴`, `晃`, `卬`, `卯`, `煌`, `々`, `奎`, `阜`).

## Verdicts by Article Scope (16 scopes)
| Article | Comprehensibility | Scoped Coverage |
| --- | --- | --- |
| `kanji/旭.md` | FINDINGS (2 Minor) | CLEAN |
| `kanji/昂.md` | FINDINGS (2 Minor) | CLEAN |
| `kanji/昌.md` | FINDINGS (2 Minor) | CLEAN |
| `kanji/昴.md` | FINDINGS (1 Minor) | CLEAN |
| `kanji/晃.md` | FINDINGS (2 Minor) | CLEAN |
| `words/旭日.md` | CLEAN | CLEAN |
| `words/意気軒昂.md` | FINDINGS (1 Minor) | CLEAN |
| `words/隆昌.md` | CLEAN | CLEAN |
| `words/昴宿.md` | CLEAN | CLEAN |
| `words/晃晃.md` | CLEAN | CLEAN |
| `kanji/日.md` (retained) | CLEAN | CLEAN |
| `kanji/意.md` (retained) | CLEAN | CLEAN |
| `kanji/気.md` (retained) | CLEAN | CLEAN |
| `kanji/軒.md` (retained) | CLEAN | CLEAN |
| `kanji/隆.md` (retained) | CLEAN | CLEAN |
| `kanji/宿.md` (retained) | CLEAN | CLEAN |

*(CLEAN = no actionable defect established within the reviewed scope, not exhaustive certification.)*

## Findings

### F1 — Missing name-use (Jinmeiyō) learner orientation on all five new kanji cards
- **Severity:** Minor
- **Facet:** Comprehensibility
- **Files / lines:** `kanji/旭.md:5,21-25`, `kanji/昂.md:5,20-24`, `kanji/昌.md:5,20-24`, `kanji/昴.md:5,21-25`, `kanji/晃.md:5,21-25`
- **Learning impact:** All five kanji are `grade-9` (Jinmeiyō / name-use) characters, but that classification appears only in hidden YAML frontmatter (`tags`), never in learner-facing text. Each card teaches only one formal, literary, or specialist compound (`旭日`, `意気軒昂`, `隆昌`, `昴宿`, `晃晃`), without telling an English-speaking learner that they will encounter these characters predominantly in personal, place, or brand names (and that personal/place name readings are outside the card's scope). Without this orientation, learners lack real-world context for why the kanji is worth knowing and may wonder why common name readings are absent.
- **Remedy:** Add a brief, plain learner-facing sentence in `Meaning and origin` or `Notes` on each of the five cards noting its name-use (Jinmeiyō) status—that learners most often encounter it in personal/place names and that name readings are outside the card's scope (matching the existing pattern in `kanji/冴.md`).
- **Evidence:** `common-01.txt` (all five cards carry `grade-9` only in frontmatter); `comparison-02.txt` (`kanji/冴.md` explicitly explains `grade-9` name-use status and scopes out personal-name readings).
- **Confidence:** High

### F2 — Internal curation/pipeline jargon in learner-facing reading notes
- **Severity:** Minor
- **Facet:** Comprehensibility
- **Files / lines:** `kanji/旭.md:34`, `kanji/昂.md:34-36`, `kanji/昌.md:33,35`, `kanji/晃.md:34,36`
- **Learning impact:** Learner-facing cells and notes use internal repository/dictionary-pipeline phrases: `"its priority tags belong to 朝日"` (`旭`), `"The pinned JMdict snapshot has no 昂がる spelling"` / `"no 昂い spelling"` / `"whose priority tags belong to 高ぶる"` (`昂`), `"The pinned JMdict snapshot has no 昌 spelling of さかん"` / `"its priority tags belong to 繁盛"` (`昌`), and `"The pinned JMdict snapshot has no 晃 spelling of あきらか"` / `"added to the frozen inventory"` (`晃`). An English-speaking learner does not know what JMdict priority tags, a pinned snapshot, or a frozen inventory are; the wording obscures a simple learner point (which spelling is standard in modern Japanese vs. a reference-only reading).
- **Remedy:** Replace pipeline terminology with plain learner prose (e.g., `"JMdict treats 朝日 as the standard spelling"`, `"JMdict does not list 昂がる as a spelling of あがる"`, `"reference information only, not a practiced reading on this card"`).
- **Evidence:** `common-01.txt` (`kanji/旭.md:34`, `kanji/昂.md:34-36`, `kanji/昌.md:33,35`, `kanji/晃.md:34,36`).
- **Confidence:** High

### F3 — Prose `typing_hint` on `words/意気軒昂.md` instead of a concise script cue
- **Severity:** Minor
- **Facet:** Comprehensibility (visible Type-clue boundary)
- **Files / lines:** `words/意気軒昂.md:8`
- **Learning impact:** `typing_hint: Use the spelling with 昂.` is a full English sentence rather than a compact, language-neutral script cue (compare sibling `words/晃晃.md:8` `typing_hint: 晃; no 々` and precedent `words/尭尭.md` `typing_hint: 尭; no 々`). Because the hint is displayed verbatim after a localized `"Spelling hint"` caption, English prose is noisier and less consistent than a minimal character cue.
- **Remedy:** Shorten to a concise language-neutral script cue such as `昂` (or `昂; not 高` if disambiguating against `意気軒高`).
- **Evidence:** `common-01.txt` (`words/意気軒昂.md:8`), `content-contract-02.txt` (typing_hint contract preferring smallest language-neutral script cue), `common-02.txt` (`words/晃晃.md:8`), `comparison-16.txt` (`words/尭尭.md`).
- **Confidence:** Medium-High

## Optional
- None beyond F1–F3. All five word cards handle register, grammar (`ト・タル` / `な-adjective` / noun-only `隆昌`), repeated-character spelling (`晃晃`/`晃々` vs. `煌々`), honest attribution of dictionary fragments vs. original sentences, selective kana on unusual forms, and retained-card navigation (`軒` explicitly warning that `軒` in `意気軒昂` is neither eaves nor the house counter) clearly and accurately.

## Limits
- **Render environment:** Browser captures are GitHub-flavored Markdown plus local CSS rendered in headless Edge at 1280px and 390px, not the native Android app; native Android rendering, runtime Type-mode grading, and interactive quiz behavior are not verified from prose or browser captures alone.
- **Unassigned facets:** Source fidelity / lexical verification, mechanical / schema validation, and native Android behavior remain unassigned to this review.
- **Retained cards:** Audited for their B211 deltas and direct interactions with the new articles, not to reopen unrelated inherited teaching.