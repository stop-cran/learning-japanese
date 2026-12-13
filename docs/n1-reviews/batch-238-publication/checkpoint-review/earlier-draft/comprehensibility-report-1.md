Snapshot: packet b238-checkpoint-review-24325acf8d1a (receipt commit 24325acf8d1a172d751cf01cf99166c4e964e5bc)
Model: Gemini 4 Neon (gemini-4-neon)
Verdict: NEEDS FIX

### Findings

1. **Inverted chronology and overloaded paragraph in Review (01-draft.md, line 37)**
   - **Draft sentence:** "The consistency reviewer also found gaps in the writer's check records: one check log had kept only exit lines, a note named the wrong revision range, and the revision diff it was given left out the manifest. The writer added records that bind each logged check to its saved result and the manifest change to the five changed articles; no reviewer has checked these records, and the reviewed files were not changed. All three original reviewers then compared a revised snapshot with the one they had first reviewed, and no actionable finding remained within their assigned scopes."
   - **Problem:** Placing "All three original reviewers **then** compared a revised snapshot..." after the consistency reviewer's check-record findings and the writer's added records reverses the actual timeline and contradicts "no reviewer has checked these records." In the evidence, all three check-record gaps (`W2-checks-log`, `W3-revision-limits-wording`, `W4-manifest-delta`) were reported *during* the delta-r4 recheck, and the writer added the binding/manifest-delta records *after* that recheck. Packing five topics (declined suggestions, record gaps, unreviewed follow-up records, delta recheck, and context compaction) into one long paragraph also makes it hard to follow on one reading. Also, "one check log" slightly understates `W2-checks-log`, which notes that both the r3 and r4 check logs held only exit banners (r4 being the reviewed snapshot's log).
   - **Evidence:** `04-scope.json`, lines 493–507 (`W2-checks-log`, `W3-revision-limits-wording`, `W4-manifest-delta`, all sourced to `Consistency delta-r4`), and lines 435–436 (context compaction).
   - **Proposed rewording:** Split line 37 into two short paragraphs in chronological order:
     > Three suggestions were not applied, and the reviewers who made them accepted that: a note on the 黛 card about the surname 黛 (まゆずみ), for which the cited dictionaries give no name reading; calling the dark complexion in 字通's account of 黎 “sunburnt”, which 字通 does not say; and repeating on the 黛 card that JMdict marks the eyebrow-ink sense of 翠黛 and 青黛 obsolete, which the 翠黛 article already says. All three original reviewers then compared the revised snapshot with the one they had first reviewed, and no actionable finding remained within their assigned scopes. The correctness reviewer's recheck report was written after the App had condensed its earlier conversation into a summary because it had grown too long; this is recorded with the reviews.
     >
     > During that recheck, the consistency reviewer also noted gaps in the writer's check records: the r3 and r4 check logs had kept only exit lines, a note named the wrong revision range, and the revision diff it was given left out the manifest. Afterward, the writer added records that bind each logged check to its saved result and record the manifest change to the five changed articles; no reviewer has checked these added records, and the reviewed files were not changed. [Review reconciliation](https://github.com/stop-cran/learning-japanese/blob/b16c361ab313e4e66436d662ff5f78674621a1f8/docs/n1-reviews/batch-238-closure/reconciliation.md)

2. **Undefined "protected readings", dense nesting, and unexplained 5→7 count change in the inherited `霊` collision (01-draft.md, line 39)**
   - **Draft sentence:** "In the same N1-only trial, 霊's りょう question offered as a wrong option a reading of 霊 that the card does not list but that batch 199 added to the trial's protected readings, in **5 and 7 of 128 draws**; the first such draw in both decks offered ろう. Neither new card supplies りん or ろう."
   - **Problem:** A reader who did not watch batch 199 will not know what "the trial's protected readings" means (readings the quiz test treats as valid for a kanji and therefore checks should not appear as wrong choices). The sentence buries the core fact inside two nested relative clauses, omits "before and after" on "5 and 7 of 128 draws," and does not state that the 9→7 and 5→7 shifts come from adding two cards to the deck rather than from a new donor—leaving a reader to wonder whether this batch made `霊` worse.
   - **Evidence:** `05-quiz-limits.json`, lines 208–258 (`retained竜N1Only`, `retained霊N1Only`) and lines 436–439 (`collisionReadingProvenance`, noting "The different count comes from the changed pool, not from a new donor").
   - **Proposed rewording:**
     > In the same N1-only trial, 霊's りょう question offered another reading of 霊 as a wrong option in **5 of 128 draws before this batch and 7 of 128 after it** (a reading not listed on the card, which batch 199 added to the list of valid readings the trial checks against); the first colliding draw in both decks offered ろう. Neither new card supplies りん or ろう—the count changes come from the two-card increase in deck size, not from a new donor.

3. **Unexplained test-pool design and terminology shift in the Quiz limits replay paragraph (01-draft.md, line 41)**
   - **Draft sentences:** "Of these, 17,792 came from constructed one- and two-card test pools, and 1,024 asked in larger pools for a kun reading of 黎 or 黛, which the new cards do not quiz. In the larger pools (119 to 2,187 cards), the two selected readings formed a question in all 128 draws of each of their 17 arms: 13 for 黎, nine of them 120-card pools built around a card read リ, and 4 for 黛. None of those draws offered an attested reading of the kanji as a wrong option."
   - **Problem:** Three comprehension gaps stack together here:
     1. A reader who did not watch the batch will not understand *why* nine 120-card pools for `黎` were "built around a card read リ" (it is a targeted stress test for `黎`'s source-only reading `リ`, checking whether a card read `リ` in the pool leaks `り` into `黎`'s wrong options).
     2. Mentioning 17,792 unavailable draws from "constructed one- and two-card test pools" without a short reason (tiny pools often lack enough distinct readings to form a multiple-choice question) makes the large number look mysterious.
     3. Switching from "valid reading" (line 39) to "attested reading" (line 41) introduces an undefined synonym mid-section.
   - **Evidence:** `05-quiz-limits.json`, lines 27–207 (`unavailableByCause`, `newSelectedReadingsInLargerPools`, `paddedPoolsAroundCardsReadリ`), `04-scope.json`, lines 28–37 (`黎` source-only `リ`).
   - **Proposed rewording:**
     > Of these, 17,792 came from constructed one- and two-card stress-test pools (too small to form a multiple-choice question), and 1,024 asked in larger pools for a kun reading of 黎 or 黛, which the new cards do not quiz. In the larger pools (119 to 2,187 cards), the two selected readings formed a question in all 128 draws of each of their 17 arms: 4 for 黛 and 13 for 黎, including nine 120-card pools that each include a card read リ to check whether 黎's source-only reading リ leaks in as a wrong option. None of those draws offered any valid (attested) reading of the kanji as a wrong option.

4. **Awkward nested appositive and unexplained 1-vs-4 contrast in the undersized word-pool sentence (01-draft.md, line 43)**
   - **Draft sentence:** "In a deliberately undersized test pool, the word with the cards カメラ and ホテル, 黎明's question showed one option, れいめい, and 翠黛's showed four."
   - **Problem:** The parenthetical ", the word with the cards カメラ and ホテル," sits between two commas before either word is named, so "the word" has no clear antecedent on a first reading. In addition, stating that `黎明` showed 1 option while `翠黛` showed 4 in the same tiny pool without noting why leaves a reader wondering whether `黎明` failed or why `翠黛` succeeded (in the evidence, `翠黛` received three phonetic/voicing variants—`すいだい`, `すいったい`, `ずいたい`—whereas `黎明` did not).
   - **Evidence:** `05-quiz-limits.json`, lines 492–626 (`newWordReadingQuestions`: `Undersized+camera+hotel` rows for `黎明` and `翠黛`).
   - **Proposed rewording:**
     > In a deliberately undersized three-card pool pairing each new word with only カメラ and ホテル, 黎明's question showed only one option (れいめい), while 翠黛's showed four (adding phonetic variants すいだい, すいったい and ずいたい).

### Optional suggestions

- **Add helpful learner glosses/readings where already supported by the packet:**
  - Line 27: `黎い` → `黎い (くろい, “blue-black; swarthy; dim”)` (`06-article-evidence.json`, line 95).
  - Line 27: briefly gloss `source-only` on first use—e.g. "marked source-only (listed in reference dictionaries, not quizzed)."
  - Line 35: `翠玉` → `翠玉 (すいぎょく, “emerald”)` (`06-article-evidence.json`, line 174), which directly explains why the earlier text called it "the gemstone name."
  - Line 43: `衰退, a different word also read すいたい` → `衰退 (“decline; decay”, a different word also read すいたい)` (`06-article-evidence.json`, line 200).
  - Lines 15–19: `黔黎`, `黎族`, and `黎明会` lack readings and/or English glosses (`04-scope.json` does not supply them either, so only add if backed by the project's cited sources).
- **Clarify the `れ` name-reading limit (line 41):** "which KANJIDIC2 lists but the trial does not treat as a reading of 黎" could be misread as saying the card or app ignores `れ`. Tightening it to "which KANJIDIC2 lists but which lies outside the trial's protected-reading list for 黎" matches `05-quiz-limits.json` line 988 more precisely.
- **Clarify `constructed two-card pools` on first mention (line 39):** Adding a two-word cue ("eight constructed two-card stress-test pools") helps readers immediately see why two-card pools exist before line 41.

### Files and ranges read

All under `<writer-files>\b238-checkpoint-review-24325acf8d1a\`:
- `inventory.json` (lines 1–300, full file)
- `01-draft.md` (lines 1–300, full file: 43 lines; re-read once after context compaction)
- `02-delivery.json` (lines 1–300, full file: 42 lines)
- `03-accounting.json` (lines 1–300, full file: 11 lines)
- `04-scope.json` (lines 1–300, 301–578; full file: 578 lines)
- `05-quiz-limits.json` (lines 1–300, 301–600, 601–900, 901–989; full file: 989 lines)
- `06-article-evidence.json` (lines 1–300, full file: 220 lines)

### Limits

- Read-only review restricted to the seven packet files; no live GitHub URLs, commits, CI logs, or repository files outside the packet were opened.
- Context compaction occurred in this session after `inventory.json` and `01-draft.md` were read; `01-draft.md` was re-read in full before drafting this report, and `02-delivery.json` through `06-article-evidence.json` were all read in full after compaction.
- Evidence checks are bounded to what `02-delivery.json` through `06-article-evidence.json` record; independent recomputation of hashes, CI outputs, or quiz replays was not performed.