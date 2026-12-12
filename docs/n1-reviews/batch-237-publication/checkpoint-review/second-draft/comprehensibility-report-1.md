Snapshot: packet b237-checkpoint-v2-review-50f276175eaa (receipt commit 50f276175eaaf776e129ded61bed58fa0af656bc)
Model: Gemini 4 Neon (gemini-4-neon)
Verdict: NEEDS FIX

## Reconciliation of your findings

1. **Finding 1 (Rejected candidates list & missing readings/glosses):** **Resolved.** Lines 17–23 now present all seven rejected candidates as a bulleted list with each word's reading (except 容貌魁偉, for which 02–06 give none), gloss, and specific reason from `04-scope.json` and `05-quiz-limits.json`. 魁 read さきがけ and 馨しい are described as secondary spellings, 颯と as a rarely used kanji form of さっと (usually written in kana), and 駿足 as filed in JMdict with 俊足.
2. **Finding 2 (Missing causal link on 颯/馨/魁 & missing readings on 字通/字鏡集/賄):** **Partially resolved.** Line 27 now states the causal link ("which also keeps their readings out of the wrong choices in other cards' reading questions") and adds readings for `the dictionary 字通 (じつう)`, `字鏡集 (じきょうしゅう)`, and `賄 (わい)`. However, the newly added sentence giving the `7 of 128` and `17 of 128` figures misstates `04-scope.json` line 996 (see New Finding 1 below).
3. **Finding 3 (Undefined "gates"/"quiz witnesses" & apparent contradiction on merge vs. reviewed revision):** **Resolved.** Line 48 now names the rerun checks plainly ("validation checks, unit tests and link checks", "JVM quiz checks for kanji and word questions and the typing trial"), and line 52 states specifically that the replay and 64-draw check ran on the reviewed revision, whose kanji cards and stroke files are unchanged in the merge.
4. **Finding 4 (Missing causal bridge for the new 麿–こっち pair):** **Resolved.** Line 48 now defines the word-quiz audit and explains how `#91`'s new exclusions reshape ties among words for places and directions to produce the new `麿`–`こっち` pair, without making unsupported claims about `僕`.
5. **Finding 5 (`馨香` "dictionary examples come from written texts" unsupported in 02–06):** **Resolved.** `06-article-evidence.json` lines 63–66 now bind `words/馨香.md` line 33 ("The dictionaries' examples of 馨香 come from written texts: …").
6. **Finding 6 (550-word Review paragraph burying post-review merge and unreviewed pair):** **Resolved.** The Review section is now split into a bulleted list of the four fixed findings (lines 41–44), a paragraph on suggestions, rechecks, and process disclosures (line 46), and a separate **Merge with newer main** paragraph (line 48).

## New findings

### 1. Unsupported/contradicted N1-deck before-and-after claim for 賄 and 魁 (`7 of 128` vs. `17 of 128`)

- **Draft sentence (`01-draft.md`, line 27):** "In the N1 deck, other cards read カイ already put かい among 賄's wrong choices in 7 of 128 draws, and in the trial a 魁 reading question raised that to 17 of 128."
- **Problem:** This misstates the evidence and turns a comparison between two deck sizes *both with a 魁 reading question* into a before-and-after increase inside the N1 deck. `04-scope.json` line 996 attributes **both** `17 of 128` and `7 of 128` to a trial *with a 魁 カイ question* offering `魁`'s `かい` — `17 of 128` in the N1 deck and `7 of 128` in the larger published deck. Meanwhile, `kanji/魁.md` line 48 (`06-article-evidence.json` line 305) states qualitatively that other cards read カイ already do this in larger practice sets and `魁` would add to them, without giving a `7 of 128` baseline. Merging those two statements produces an unsupported claim that `04-scope.json` contradicts.
- **Evidence:** `04-scope.json` line 996: `"With a 魁 カイ question, 賄's わい question offered 魁's かい in all 128 draws of their two-card pair and in 17 of 128 draws of the N1 deck (7 of 128 in the published deck), although Kanjipedia gives 賄 the reading カイ."` Also `06-article-evidence.json` line 305 (`kanji/魁.md` line 48): `"Other cards read カイ already do this in larger practice sets, and 魁 would add to them."`
- **Proposed rewording:** Replace the two 賄/魁 sentences on line 27 with:
  > A reading question on 魁 would put its かい among the wrong choices for 賄 (わい), which Kanjipedia also reads カイ: in the trial, 賄's わい question offered 魁's かい in all 128 draws of a practice set holding only 賄 and 魁, in 17 of 128 draws of the N1 deck, and in 7 of 128 draws of the full published deck. (Other cards read カイ already put かい among 賄's wrong choices in larger practice sets, and 魁 would add to them.)

## Optional suggestions

1. **Line 25 (`魁 read さきがけ, 颯と and 馨しい stay notes on the kanji cards.`):** `駿馬`, `駿足`, and `花魁` also remain as examples or common-word notes on the `駿` and `魁` cards (`04-scope.json` lines 1162, 1169; `06-article-evidence.json` line 301). Writing "All of these except 容貌魁偉 stay as examples or notes on the kanji cards" avoids implying that only those three appear on the kanji cards.
2. **Line 17 (`JMdict priority tag news2`):** Saying "JMdict newspaper-frequency tag `news2`" (combining the plain-English gloss from v1 with the tag name) keeps the phrase immediately clear to a reader who does not recall what `news2` stands for.

## Files and ranges read

All under `<writer-files>\`:

- `b237-checkpoint-v2-draft.diff`: lines 1–54 (full)
- `b237-checkpoint-v2-evidence.diff`: lines 1–57 (full)
- `b237-checkpoint-v2-review-50f276175eaa\inventory.json`: lines 1–32 (full)
- `b237-checkpoint-v2-review-50f276175eaa\01-draft.md`: lines 1–53 (full; reread lines 1–53 after compaction)
- `b237-checkpoint-v2-review-50f276175eaa\02-delivery.json`: lines 1–42 (full)
- `b237-checkpoint-v2-review-50f276175eaa\03-accounting.json`: lines 1–11 (full)
- `b237-checkpoint-v2-review-50f276175eaa\04-scope.json`: lines 1–300, 301–600, 601–900, 901–1161, 1162–1451 (full)
- `b237-checkpoint-v2-review-50f276175eaa\05-quiz-limits.json`: lines 1–300, 301–600, 601–829 (full)
- `b237-checkpoint-v2-review-50f276175eaa\06-article-evidence.json`: lines 1–300, 301–441 (full)

## Limits

- Read-only review restricted to the two v2 diff files and the seven files in `b237-checkpoint-v2-review-50f276175eaa\`. No Git commands, shell commands, web fetches, or live GitHub link checks were run; URLs, commit SHAs, CI run statuses, and hashes are checked only for agreement with `02`–`06`.
- A context compaction occurred after reading `04-scope.json` lines 301–600; `01-draft.md` was reread in full after compaction before finalizing this report.