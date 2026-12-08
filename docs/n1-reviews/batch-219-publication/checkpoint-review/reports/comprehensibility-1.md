B219 issue-#60 checkpoint confirmation review (v2) — comprehensibility and scoped coverage for `01-draft.md` (sha256 `f5493c0ff8926cea63c2db70de541800e0526e2a74f3f73a37ea4fa8ed0af950`, snapshot `4ebe262370b9b164f325a8d7c421dffc86140f5e`, content commit `d8cd85b11c5d6f15bda9a4281fcfa159c7a99cc0`), for an English-speaking project follower.

### Verdicts

- **Comprehensibility:** CLEAN
- **Scoped coverage:** CLEAN

### (a) Dispositions of First-Round Findings and Optional Suggestions

- **C1 (overstatement on open defects) — resolved.**
  - Evidence: `01-draft.md:11` now reads `No publication-blocking defect remained open in that bounded scope.`, matching `04-scope.json` (`dei-protection`: `publicationBlocking: false`, nonblocking bounded residual) and aligning cleanly with the bounded review scope and the `爾`/`泥` disclosure in the same paragraph.
- **C2 (`pool` / `stocked pools` jargon) — resolved.**
  - Evidence: `01-draft.md:11` replaces the internal terms with plain-English wording (`In a reading quiz drawn only from the 爾 and 泥 cards, 爾's historical reading でい appeared as a wrong multiple-choice option. In quizzes drawn from the full deck, an N1-inclusive deck, or the Starter set with 爾 and 泥 added, the app used up at least seven safe wrong readings before it would reach でい, and でい did not appear in the trials. That result covers the tested app version, this content and four-choice questions, not arbitrary custom decks or future content. A two-card 九+句 quiz, older than this batch, shows く, also a real reading of 九, as a wrong option in the same way.`). Both the reason the reading matters and the exact acceptance bounds from `04-scope.json` are clear.
- **C3 (unexplained `以来` exception) — resolved.**
  - Evidence: `01-draft.md:7` now reads `The 以来 prompt ("since; ever since") is labelled as a suffix, which points to the form attached after a starting point, as in 卒業以来 (since graduation). 爾来 is not attached that way, so that prompt does not accept it either.`, matching `04-scope.json` (`irai-suffix-boundary`) and making the boundary immediately intelligible.
- **Optional 1 (`黒燿石` gloss & priority tag) — resolved.**
  - Evidence: `01-draft.md:5` now reads `燿 remains on hold: in the pinned dictionary, the only entry containing it marks the spelling 黒燿石 (obsidian) as search-only and puts its newspaper-frequency tags on 黒曜石.`
- **Optional 2 (`The older lint`) — resolved.**
  - Evidence: `01-draft.md:11` now reads `The older lint script still reported 11 errors...`
- **Optional 3 (`Android importer`) — resolved.**
  - Evidence: `01-draft.md:9` now reads `In a separate test, the Android core importer read the content commit's released packages...`, matching `02-delivery.json` (`providedPackagesAndroidCore`).

### (b) Assessment of Rewritten Passages and Other Edits

- All rewritten passages (`01-draft.md:5, 7, 9, 11`) are clear on first read and accurate against `02-delivery.json`, `03-accounting.json`, and `04-scope.json`.
- Bounding the `燿` sentence to `in the pinned dictionary` (`01-draft.md:5`) and linking `[pull request #80](https://github.com/stop-cran/learning-japanese/pull/80)` (`01-draft.md:11`) improve precision without adding clutter.
- In `01-draft.md:11`, stating `at least seven safe wrong readings` across the full deck, N1-inclusive deck, and Starter+`爾`+`泥` set is accurate (`04-scope.json` records at least 11 for full/N1-inclusive and 7 for Starter+`爾`+`泥`).
- **New findings:** None. No new unclear terms, overstatements, or regressions were introduced.

### (d) Sources Actually Read and Limits

- **Sources read in full (v2 frozen packet `b219-checkpoint-v2-review-4ebe262370b9`):** `01-draft.md`, `inventory.json`, `02-delivery.json`, `03-accounting.json`, `04-scope.json` (nonoverlapping ranges 1–220, 221–440, 441–625). Confirmed `02-delivery.json`, `03-accounting.json`, and `04-scope.json` hashes match the first-round packet.
- **Limits:** Read-only confirmation review of the frozen v2 packet; external GitHub links, PR #80, CI runs, and release assets were not fetched externally and were accepted as recorded. All tool calls were issued singly and serially; no edits, posts, or subagents were used. This confirmation does not authorize posting.