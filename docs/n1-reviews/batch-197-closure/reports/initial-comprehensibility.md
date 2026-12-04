Snapshot: 76d44067bd16201e0c3f82b95dd9c040790925aa (base 0b071ffdd2aba7170dcf147d99d1d7ecdf17d482; contentVersion ce849ba1b68e069f; local, unpublished candidate).

Scope:
- Assigned facet: Independent blind comprehensibility review for an English-speaking learner, with a separate scoped-coverage verdict (read-only; no files modified, no delegation, no consultation of other reviews or author scorecards/adjudications).
- Reviewer / model observable: Runtime prompt declares `Gemini 4 Neon` (`gemini-4-neon`); actual dispatch/response model verification is left to the coordinator's independent execution-record audit.
- Packet and text reads (complete, serial): `snapshot.txt`, `rubric-01.txt`, `format-01.txt`, all 26 new articles (`common-01.txt`..`common-04.txt`, plus `kanji-采.md` for line verification), all 15 edited baseline articles (`reused-01.txt`..`reused-03.txt`), all actual edits (`changed-01.txt`..`changed-02.txt`), `quiz-readingDispositions-01.txt`, `b197-mechanical-76d44067bd16/render-evidence-01.txt`, and `b197-preview/inventory.json`.
- Render image inspections (actual PNGs, serial):
  - `b197-render-labels-fixed/` desktop (`1280x900`) and mobile (`390x844`) for all 10 new kanji cards: `desktop-11.png`/`mobile-11.png` (`kanji/酷.md`), `12` (`kanji/醸.md`), `13` (`kanji/采.md`), `16` (`kanji/銘.md`), `17` (`kanji/鋳.md`), `18` (`kanji/鋼.md`), `19` (`kanji/錠.md`), `20` (`kanji/錦.md`), `21` (`kanji/錬.md`), `22` (`kanji/錯.md`), plus the edited baseline reading table `desktop-04.png`/`mobile-04.png` (`kanji/施.md`).
  - `b197-scroll-labels-fixed/` right-scrolled narrow-screen (`390x844`) captures: `mobile-13-right.png` (`kanji/采.md`), `mobile-17-right.png` (`kanji/鋳.md`), `mobile-20-right.png` (`kanji/錦.md`).

Verdicts:
- Comprehensibility (overall): **NEEDS FIX** (localized minor defects in 7 new articles: `kanji/采.md`, `kanji/鋳.md`, `kanji/錠.md`, `kanji/錦.md`, `kanji/錬.md`, `kanji/錯.md`, `words/精錬.md`; all other 19 new articles and all 15 edited baseline articles are **CLEAN**).
- Scoped coverage (overall): **CLEAN** across all 26 new articles and all 15 edited baseline articles.
- Correctness and quiz safety: **UNREVIEWED** (outside this facet assignment).

Findings:

1. **Minor | Comprehensibility | `kanji/采.md:46`, `kanji/錦.md:45`**
   - **Claim and learning impact:** Both cards end `## Notes` with a directional pointer to readings "below": `kanji/采.md:46` says *"The full frozen readings below remain separate from this card's サイ practice"* and `kanji/錦.md:45` says *"The on-reading キン remains visible below with a sourced recognition example rather than an untagged new word article."* In both Markdown and the rendered desktop/mobile pages, `## Readings` is **above** `## Notes`; below that bullet is only the `Metadata:` citation line. A learner looking below for the readings or the `キン` recognition example will not find them there.
   - **Remedy:** Replace "below" with "in the Readings table above" (and simplify internal jargon per Finding 2).
   - **Evidence and confidence:** `common-01.txt` (`kanji/采.md:29-48`), `common-02.txt` (`kanji/錦.md:30-47`), visually confirmed in `b197-render-labels-fixed/desktop-13.png`, `mobile-13.png`, `desktop-20.png`, `mobile-20.png`. High confidence.

2. **Minor | Comprehensibility | `kanji/采.md:34-35,46`, `kanji/鋳.md:34,36,48`, `kanji/錠.md:48`, `kanji/錦.md:34,45`, `kanji/錬.md:34`, `kanji/錯.md:35`**
   - **Claim and learning impact:** Internal curation/pipeline terminology from `quiz-readingDispositions-01.txt` is copied verbatim into learner-facing `## Readings` cells and `## Notes`: *"the pinned JMdict family"*, *"No qualifying word article is selected"*, *"frozen readings"* (`采`); *"this separate source row"*, *"in this batch"*, *"frozen on-reading イ"* (`鋳`); *"frozen metadata"* (`錠`); *"its pinned spelling has no qualifying priority tag"*, *"untagged new word article"* (`錦`); *"qualifying priority tag, so no new 錬る practice article is selected"* (`錬`); *"in this batch"* (`錯`). While the basic distinction between practiced vs. recognition-only readings is still clear, these unexplained internal terms are opaque to an English-speaking learner and read like build logs rather than teaching prose.
   - **Remedy:** Rewrite those recognition-only explanations in plain learner-facing English (e.g., stating that a reading/spelling is uncommon or kept for dictionary recognition rather than quiz practice, without referencing "pinned" snapshots, "priority tags", "batches", "frozen" metadata, or "source rows").
   - **Evidence and confidence:** `common-01.txt`, `common-02.txt`, `quiz-readingDispositions-01.txt`, visually confirmed in `desktop-13.png`, `desktop-17.png`, `desktop-19.png`, `desktop-20.png`, `desktop-21.png`, `desktop-22.png` and `b197-scroll-labels-fixed/mobile-13-right.png`, `mobile-17-right.png`, `mobile-20-right.png`. High confidence.

3. **Minor | Comprehensibility | `words/精錬.md:29`**
   - **Claim and learning impact:** `## Distinctive meaning` introduces the contrasting spellings `製錬` and the non-Jōyō spelling `精煉` without supplying their kana reading `(せいれん)`. Because `製` differs from `精` and `煉` is non-Jōyō, learners cannot tell from the text alone whether they are homophones of `精錬` (`せいれん`).
   - **Remedy:** Add `(せいれん)` on first mention of `製錬` and `精煉` (e.g., `製錬 (せいれん)` and `精煉 (せいれん)`), and consider replacing "The shared dictionary family" with plain wording such as "Being listed together in a dictionary".
   - **Evidence and confidence:** `common-03.txt` (`words/精錬.md:27-29`). High confidence.

4. **Minor | Comprehensibility | `kanji/錠.md:47`**
   - **Claim and learning impact:** `## Notes` cites *"The character dictionary Jitsu"*, whereas the Metadata line (`kanji/錠.md:51`) cites `字通` (*Jitsū*, じつう). The shortened spelling `Jitsu` is a mis-romanization that does not identify the dictionary accurately for learners who try to look it up.
   - **Remedy:** Write *Jitsū* (字通) instead of *Jitsu*.
   - **Evidence and confidence:** `common-02.txt` (`kanji/錠.md:47,51`). High confidence.

Optional:
- `words/鋳造.md:25`: Inline kana readings are omitted for `[製作](製作.md)`, `[作製](作製.md)`, `[製造](製造.md)`, and `[生産](生産.md)`, unlike the surrounding examples (`鋳る (いる)`, `鋳型 (いがた)`, `鋳物 (いもの)`) and other word cards in the batch. Adding `(せいさく)` / `(せいぞう)` / `(せいさん)` would aid scanning without clicking through.
- `words/ひどい.md:24`: Linking `[酷](../kanji/酷.md)い` rather than `[酷い](../kanji/酷.md)` would visually match the immediately following note *"酷 writes ひど and い is the adjective ending"*.
- Narrow-screen (`390x844`) reading tables: On all inspected mobile captures (`mobile-04.png`, `mobile-11..13.png`, `mobile-16..22.png`), the `Typical words` column overflows horizontally into a scrollable container; `mobile-13-right.png`, `mobile-17-right.png`, and `mobile-20-right.png` confirm full row text is reachable via horizontal scroll in headless Edge, but shorter recognition-only prose (per Finding 2) would also improve narrow-screen readability.

Limits:
- Render verification covers supplied GitHub GFM + local responsive CSS headless-Edge PNGs for all 10 new kanji cards (`11..13, 16..22`) and `kanji/施.md` (`04`) at `1280x900` and `390x844`, plus right-scrolled captures for `13`, `17`, and `20`. Individual screenshots of the 16 new word articles, the 14 other edited baseline articles (none contain tables or position-dependent diagrams), and the remaining `mobile-*-right.png` scroll captures were not opened. Native Android rendering and on-device touch-scroll discoverability are unverified (as disclosed in `render-evidence-01.txt`).
- Dictionary-family files (`families-*.txt`), comparison articles (`comparison-*.txt`), and external sources were not opened because no comprehensibility or scoped-coverage issue required them; factual/linguistic correctness and quiz safety were outside this review's assignment and remain unreviewed here.