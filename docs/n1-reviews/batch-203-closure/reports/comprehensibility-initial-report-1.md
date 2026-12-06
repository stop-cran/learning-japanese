Snapshot: signed LOCAL candidate 4dceeea9541e674633d5a7419694160651a6a6b7 (base/selection base 32498175e80dfa17a5c3846d5a3c058bcd053bcd; contentVersion 31b7c75578fc1f07); no uncommitted input included. Verified common inventory.json SHA256 6255defe84bf8f93543f66c59853ffc9fcbecf72fa0a13e61de97f849e795536 (63/63 files matched) and mechanical inventory.json SHA256 475e78f35669d151eca4df0501fe6f39ff2b94fd337434b2583faeda7a78ec4b (141/141 files matched). Reviewer: blind read-only child session, self-reported runtime model Gemini 4 Neon (gemini-4-neon; self-report alone is not independent provenance).

Scope:
- Assigned facets: Comprehensibility and Scoped coverage (assessed separately). Unassigned facets (full linguistic correctness audit, consistency/quiz-safety engineering, native Android/device/font audit) remain unreviewed.
- Complete learner sample read in full: all 9 new articles (`kanji/亮.md`, `kanji/伊.md`, `kanji/伍.md`, `kanji/伶.md`, `kanji/伽.md`, `words/亮察.md`, `words/伊.md`, `words/伶人.md`, `words/伽藍.md` via `common-01.txt`, `common-02.txt`, plus `kanji-亮.md` and `kanji-伽.md` for line verification) and all 5 retained articles (`kanji/五.md`, `kanji/人.md`, `kanji/察.md`, `kanji/藍.md`, `words/五.md` via `reused-01.txt` and `changed-01.txt`, judged on B203 changes and relevant contradictions).
- Supplied packet evidence read: both `snapshot.txt` files, `rubric-01.txt`, `frozen-01.txt`, `primary-01.txt`, `external-01.txt`, `format-01.txt`, `dictionary-index-01.txt`, `n1-contract-01.txt`, `render-locations-01.txt`, `render-captures-01.txt`, `render-right-edge-and-tiles-01.txt`; targeted grep checks in `families-03.txt` (entries 1607710, 1607720, 2687060) and `comparison-*.txt` (`frozen|undotted|source-only|Source-only`).
- Fresh external retrieval: `https://www.weblio.jp/content/楽人` (Digital Daijisen headings `がく‐にん【楽人】` and `がく‐じん【楽人】`) confirming `楽人 (がくにん)` in `words/伶人.md` is attested as Digital Daijisen's primary gagaku-musician heading alongside JMdict 1607710 `がくじん`.
- Browser captures verified (39/39 SHA256 matched) and individually exposed & visually inspected serially (zero omissions):
  - Desktop 1280px (`b203-author-final-render`): `desktop-00.png` (`kanji/五.md`), `desktop-01.png` (`kanji/亮.md`), `desktop-02.png` (`kanji/人.md`), `desktop-03.png` (`kanji/伊.md`), `desktop-04.png` (`kanji/伍.md`), `desktop-05.png` (`kanji/伶.md`), `desktop-06.png` (`kanji/伽.md`), `desktop-07.png` (`kanji/察.md`), `desktop-08.png` (`kanji/藍.md`), `desktop-09.png` (`words/五.md`), `desktop-10.png` (`words/亮察.md`), `desktop-11.png` (`words/伊.md`), `desktop-12.png` (`words/伶人.md`), `desktop-13.png` (`words/伽藍.md`).
  - Mobile 390px (`b203-author-final-render`): `mobile-00.png` through `mobile-13.png` (same 14 articles in order).
  - Mobile 390px right-edge table captures scrolled `left=251` (`b203-author-final-right`): `mobile-00-right.png` (`kanji/五.md`), `mobile-01-right.png` (`kanji/亮.md`), `mobile-02-right.png` (`kanji/人.md`), `mobile-03-right.png` (`kanji/伊.md`), `mobile-04-right.png` (`kanji/伍.md`), `mobile-05-right.png` (`kanji/伶.md`), `mobile-06-right.png` (`kanji/伽.md`), `mobile-07-right.png` (`kanji/察.md`), `mobile-08-right.png` (`kanji/藍.md`).
  - Unscaled 1:1 tiles for `kanji/伽.md` (`b203-author-final-right`): `mobile-06-tile-01.png` (0–1400px), `mobile-06-tile-02.png` (1300–2368px).
  - Visual inspection result: all 9 Readings tables fit cleanly on desktop (no horizontal overflow), align headers/rows cleanly, display `source-only` / `source-only here` labels visibly, and on 390px mobile scroll horizontally so the entire 3rd column is reachable and legible in all 9 right-edge captures; all Japanese/English text, links, and small kana (`ゃ`/`ャ` vs `や`/`ヤ`) are crisp and legible.

Verdicts:
- `kanji/亮.md`: Comprehensibility NEEDS FIX; Scoped coverage CLEAN
- `kanji/伊.md`: Comprehensibility CLEAN; Scoped coverage CLEAN
- `kanji/伍.md`: Comprehensibility CLEAN; Scoped coverage CLEAN
- `kanji/伶.md`: Comprehensibility CLEAN; Scoped coverage CLEAN
- `kanji/伽.md`: Comprehensibility NEEDS FIX; Scoped coverage CLEAN
- `words/亮察.md`: Comprehensibility CLEAN; Scoped coverage CLEAN
- `words/伊.md`: Comprehensibility CLEAN; Scoped coverage CLEAN
- `words/伶人.md`: Comprehensibility CLEAN; Scoped coverage CLEAN
- `words/伽藍.md`: Comprehensibility CLEAN; Scoped coverage CLEAN
- `kanji/五.md` (B203 diff): Comprehensibility CLEAN; Scoped coverage CLEAN
- `kanji/人.md` (B203 diff): Comprehensibility CLEAN; Scoped coverage CLEAN
- `kanji/察.md` (B203 diff): Comprehensibility CLEAN; Scoped coverage CLEAN
- `kanji/藍.md` (B203 diff): Comprehensibility CLEAN; Scoped coverage CLEAN
- `words/五.md` (B203 diff): Comprehensibility CLEAN; Scoped coverage CLEAN

Findings:
1. Severity: Minor | Facet: Comprehensibility | Location: `kanji/亮.md:38`
   - Claim and impact: The `あきらか` row states `亮 writes あき and らか remains kana; the source metadata preserves the undotted form あきらか.` Nowhere on `kanji/亮.md` is a dotted okurigana form (`あき.らか`) shown or defined. For an English-speaking learner, "undotted form" is unexplained dictionary-metadata jargon and can be misread as referring to dakuten/handakuten dots or a kanji stroke feature rather than KANJIDIC2's okurigana separator dot.
   - Remedy: Either drop the internal metadata clause (keeping `亮 writes あき and らか remains kana; this spelling is for recognition, not a selected reading question.`) or explain it plainly (e.g., `the dictionary metadata lists あきらか without a dot separating the okurigana`).
   - Evidence: `kanji/亮.md:38` (verified in `common-01.txt` and `kanji-亮.md`, rendered in `desktop-01.png` and `mobile-01-right.png`); compare `kanji/瞭.md` in `comparison-09.txt` which explains `あき-らか` without using "undotted".
   - Confidence: High.

2. Severity: Minor | Facet: Comprehensibility | Location: `kanji/伽.md:68-69`
   - Claim and impact: Notes bullet 5 states `The source's name-use classification does not make these Buddhist terms personal names. Name readings remain outside this lesson.` However, the rendered article never mentions that `伽` is classified as a name-use (jinmeiyō) kanji—`grade-9` appears only in hidden YAML front matter (`tags: [jlpt-n1, grade-9, phonetic-compound]`), and the visible facts line shows only `Strokes`, `Key (radical)`, `Phonetic`, and `JLPT: N1 (community list)`. A learner reading the rendered card has no antecedent for "The source's name-use classification."
   - Remedy: Introduce the classification explicitly in that sentence, e.g.: `Although reference lists classify 伽 as a name-use (jinmeiyō) kanji, that does not make these Buddhist terms personal names. Name readings remain outside this lesson.`
   - Evidence: `kanji/伽.md:5,20,68-69` (verified in `common-01.txt` and `kanji-伽.md`; rendered in `desktop-06.png` and `mobile-06-tile-02.png`).
   - Confidence: High.

Optional (nonblocking polish/observations):
- Hard-wrapped prose in `mode=gfm` browser captures (`kanji/亮.md`, `伊.md`, `伍.md`, `伶.md`, `伽.md`, `words/亮察.md`, `伊.md`, `伶人.md`, `伽藍.md`, and the added formal-spelling block in `words/五.md`): because the preview renderer uses GitHub Markdown API `mode=gfm` (which turns single newlines into `<br>`), ~65-character hard-wrapped lines create alternating full-width and 1–3 word orphan lines on 390px mobile (`mobile-01.png`, `mobile-03.png`–`mobile-06.png`, `mobile-10.png`–`mobile-13.png`), unlike unwrapped articles such as `kanji/藍.md` (`mobile-08.png`). Standard CommonMark / GitHub file view collapses single newlines, so this is nonblocking, but unwrapping paragraphs to one line per paragraph would match `kanji/藍.md` and avoid ragged wrapping in any `breaks: true` renderer.
- Mid-digraph wrap in `kanji/伽.md:65` mobile capture (`mobile-06.png`, `mobile-06-right.png`, `mobile-06-tile-02.png`): at 390px, `キャ;` wraps between `キ` and `ャ` (`Kanjipedia's main on-list gives カ, ガ and キ` / `ャ;`), a minor browser line-breaking artifact right below the small-kana explanation (nonblocking).
- Repo-internal phrasing (`The frozen dictionary` in `kanji/伍.md:33`; `the frozen source` / `this card's frozen list` in `kanji/伶.md:40,56`): consistent with existing comparison cards (`comparison-08.txt`, `comparison-10.txt`), so nonblocking, but replacing "frozen dictionary/source" with "KANJIDIC2" or "the character dictionary" is more natural for learners.
- `kanji/伊.md:35-36` (`its longer kanji spellings are not a model for dividing every name into these readings`): naming `伊太利` / `伊太利亜` inline (as `words/伊.md` does) would make the sentence more concrete standalone.
- `words/亮察.md`: optionally noting that `りょうさつ` itself is formal/written register (beyond noting that `亮察` is a recognition-only spelling variant).

Limits:
- Unread evidence: remaining JMdict families beyond `primary-01.txt` and the targeted `楽人`/`楽師` entries in `families-03.txt`; full texts of the 83 comparison articles beyond the targeted terminology grep; mechanical quiz/JVM/linter/packaging/manifest shards outside the assigned facets; external publisher URLs other than the fresh `https://www.weblio.jp/content/楽人` check.
- Linguistic/source limits: not native-speaker certification; relies on supplied pinned dictionary/publisher observations for claims not freshly fetched.
- Device/visual limits: browser captures are headless Edge renders via GitHub Markdown API (`mode=gfm`) with local CSS, not Android application, physical phone, or Android font proof. The tool harness retains only the 10 most recent images in active conversation history (replacing older turns' images with a limit notice), so each of the 39 images was visually inspected immediately upon exposure in its own serial turn and recorded before advancing.
- Execution: strictly serial (one tool call per assistant response throughout, no subagents, no file edits, no exceptions).