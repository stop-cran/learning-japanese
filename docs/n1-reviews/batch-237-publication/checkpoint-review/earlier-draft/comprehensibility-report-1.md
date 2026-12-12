Snapshot: packet b237-checkpoint-review-50f276175eaa (receipt commit 50f276175eaaf776e129ded61bed58fa0af656bc)
Model: Gemini 4 Neon (gemini-4-neon)
Verdict: NEEDS FIX

## Findings

### 1. Seven rejected candidate words: dense 3-to-3 list and missing readings/glosses (line 13)
- **Draft sentence:** `駿足 is another spelling of 俊足, which already has a word card. 魁 read さきがけ, 颯と and 馨しい are secondary spellings of 先駆け, さっと, and 芳しい or かぐわしい, and stay notes on the kanji cards. 花魁 (おいらん) does not show 魁's カイ, and 容貌魁偉 contains 貌, which has no card.`
- **Problem:** The 3-to-3 parallel mapping (`魁 read さきがけ, 颯と and 馨しい` → `先駆け, さっと, and 芳しい or かぐわしい`) is hard to parse on one reading and omits readings a learner needs: `颯と` has no reading beside it, `馨しい` has neither of its readings (`かんばしい` / `かぐわしい`), and `芳しい` has no reading (`かんばしい`). Grouping kanji primary spellings (`先駆け`, `芳しい`) with kana-preferred forms (`さっと`, `かぐわしい`) under "secondary spellings of" also blurs the distinction between a secondary kanji spelling and a rarely used kanji form of a kana word. In addition, `駿足` / `俊足` (`しゅんそく`) and `容貌魁偉` have no readings, and `花魁 (おいらん)` has no gloss.
- **Evidence:** `04-scope.json` lines 1166–1197; `05-quiz-limits.json` lines 776–826; `06-article-evidence.json` lines 163, 211, 240, 275.
- **Proposed rewording:** `駿足 (しゅんそく, “swift horse”) is another spelling of 俊足, which already has a word card. Three other candidates stay notes on the kanji cards as secondary or rarely used spellings: 魁 (さきがけ, “forerunner”) for 先駆け; 颯と (さっと, “quickly; suddenly”) for さっと, usually written in kana; and 馨しい (read かんばしい, primary spelling 芳しい, or かぐわしい, usually written in kana). 花魁 (おいらん, “highest-ranking courtesan (historical)”) does not show 魁's カイ, and 容貌魁偉 contains 貌, which has no card.`

### 2. Missing causal link for why 魁 has no reading question, plus missing readings on dictionary/kanji names (line 15)
- **Draft sentence:** `颯, 馨 and 魁 have no reading question. In trial runs with two-card practice sets, the reading question for 颯 offered ふく as a wrong choice and the one for 馨 offered か, although 字通 lists ふく and か among the readings it quotes for these characters from the old dictionary 字鏡集. Paired with 賄, which Kanjipedia also reads カイ, 魁 would supply かい as a wrong choice in 賄's reading question in every trial run. A correct answer could then be marked wrong.`
- **Problem:** For `颯` and `馨`, the collision is in their own reading questions; for `魁`, the collision is in *another* card's (`賄`'s) reading question. Because the draft never states that a card with no reading question also does not supply wrong options to other cards, a reader who did not watch the batch cannot see why removing `魁`'s own reading question fixes `賄`'s question. Also, `字通` (`じつう`, not identified as a kanji dictionary on first mention), `字鏡集` (`じきょうしゅう`), and `賄` (`わい`) lack readings.
- **Evidence:** `06-article-evidence.json` lines 167, 215, 279; `04-scope.json` line 996.
- **Proposed rewording:** `颯, 馨 and 魁 have no reading question, which also keeps their readings from being offered as wrong choices on other cards. In trial runs with two-card practice sets, the reading question for 颯 offered ふく as a wrong choice and the one for 馨 offered か, although the kanji dictionary 字通 (じつう) lists ふく and か among the readings it quotes for these characters from the old dictionary 字鏡集 (じきょうしゅう). Paired with 賄 (わい), which Kanjipedia also reads カイ, 魁 would supply かい as a wrong choice in 賄's reading question in every trial run. A correct answer could then be marked wrong.`

### 3. Apparent contradiction between "quiz witnesses were rerun on it" (line 29) and "The replay and the 64-draw check ran on the reviewed revision" (line 32)
- **Draft sentences:**
  - Line 29: `The writer merged that main into the reviewed revision; the merge changed no reviewed kanji card, word article or stroke file, so the reviews were not repeated, and the gates, tests, link checks and quiz witnesses were rerun on it.`
  - Line 32: `The replay and the 64-draw check ran on the reviewed revision; the kanji cards and stroke files are unchanged in the delivered merge with newer main, and the word-reading and spelling trials gave byte-identical output when rerun on the merge.`
- **Problem:** "gates" and "quiz witnesses" are undefined internal terms, and saying "quiz witnesses were rerun on it" reads like a stronger claim than intended—suggesting all quiz checks were rerun on the merged commit—which then appears to conflict with line 32's statement that the replay and 64-draw check ran on the reviewed revision.
- **Evidence:** `04-scope.json` lines 1396, 1400; `05-quiz-limits.json` lines 18–26.
- **Proposed rewording (line 29):** `The writer merged that main into the reviewed revision; the merge changed no reviewed kanji card, word article or stroke file, so the reviews were not repeated, and the validation checks, tests, link checks, and word-reading and spelling trials were rerun on it (the kanji replay and 64-draw check under Quiz limits remain from the reviewed revision, whose kanji and stroke files are unchanged).`

### 4. Missing causal bridge for the new `麿`–`こっち` pair after the merge with main (line 29)
- **Draft sentence:** `The writer merged that main into the reviewed revision; the merge changed no reviewed kanji card, word article or stroke file, so the reviews were not repeated, and the gates, tests, link checks and quiz witnesses were rerun on it. One new meaning-quiz pair resulted: 麿 can now be offered as a wrong choice for こっち (“this way”), whose card also teaches its use for the speaker's side, “I” or “we”.`
- **Problem:** Saying "the merge changed no reviewed kanji card, word article or stroke file" and immediately "One new meaning-quiz pair resulted" leaves the reader wondering how an unrelated merge created a new `麿`–`こっち` pair. The cause in `04-scope.json` is that PR #91's new quiz exclusions (specifically excluding `こちら` on `こっち`) shifted which remaining cards can be drawn as meaning distractors for `こっち`.
- **Evidence:** `04-scope.json` lines 1341–1367, 1401.
- **Proposed rewording:** `Because #91's new quiz exclusions (including excluding こちら on こっち) shifted which remaining words can be drawn as wrong choices, one new meaning-quiz pair resulted: 麿 can now be offered as a wrong choice for こっち (“this way”), whose card also teaches its use for the speaker's side, “I” or “we”.`

### 5. Statement not supported by packet files 02–06 (line 8)
- **Draft sentence:** `**馨香** (けいこう, “sweet scent; fragrance”) is a sweet scent; its dictionary examples come from written texts, and 香り (かおり) is the everyday word.`
- **Problem:** None of `02-delivery.json` through `06-article-evidence.json` contains support for `"its dictionary examples come from written texts"` (`06-article-evidence.json` quotes only lines 4, 15, and 27 of `words/馨香.md`, omitting the *Distinctive meaning* section).
- **Evidence:** `06-article-evidence.json` lines 45–63.
- **Proposed rewording:** Either add the supporting *Distinctive meaning* line from `words/馨香.md` to `06-article-evidence.json`, or shorten the sentence to: `**馨香** (けいこう, “sweet scent; fragrance”) is a sweet scent; 香り (かおり) is the everyday word.`

### 6. Single 550-word Review paragraph buries the post-review merge and unreviewed pair (line 29)
- **Draft passage:** The entire `**Review:**` block (line 29).
- **Problem:** One unbroken 550-word paragraph packs together actionable fixes, applied and declined suggestions, reviewer turn-summary notes, the 15-commit post-review merge with `main`, and the unreviewed `麿`–`こっち` pair. For an owner scanning an issue comment, the post-review merge and the unreviewed pair are easy to lose at the bottom of the wall of text.
- **Evidence:** `01-draft.md` line 29.
- **Proposed rewording:** Break line 29 into three short paragraphs: (1) actionable fixes made after the initial reviews; (2) optional suggestions applied/declined and recheck sign-off (plus the task-completion summary note); (3) a separate `**Post-review merge:**` paragraph for the 15 commits on `main`, rerun checks, and the unreviewed `麿`–`こっち` pair.

## Optional suggestions
1. **Exercise naming consistency (lines 8, 11, 29, 32):** The draft alternates between `typing exercises`, `spelling exercise`, `spelling prompt`, `typing hint`, and `spelling trials`. Using one consistent label (e.g. `typing (spelling) exercise` once, then `typing exercise` / `typing hint` throughout) avoids any momentary doubt about whether they are separate exercises.
2. **Clarify `けいきょう` vs `けいこう` typing grade (line 8):** `"marks the kana answer けいきょう wrong"` could read `"marks typing けいきょう wrong (whereas けいこう is graded kana-only)"` (`05-quiz-limits.json` lines 711–739) so the reader sees why "kana answer" is specified.
3. **Strict wording for the three direct commits (line 29):** `"three owner commits to word cards"` — `04-scope.json` calls them `"three owner pushes"` (line 994) and separately notes nine word-card body edits (line 1396), without explicitly mapping all three direct commits solely to word cards. Saying `"three direct owner commits"` stays strictly within `04-scope.json`.
4. **Minor readings/glosses in Review (line 29):** Add readings/glosses for `勇壮で快い` ("brave and pleasing"), `颯然` (`さつぜん`), and `芳馨` (`ほうけい`).
5. **Frame the inherited `竜` collision (line 31):** Starting **Quiz limits** with `"As a pre-existing issue, in the N1-only trial, リン, a valid reading of the existing card 竜..."` immediately signals why `竜` leads the section.
6. **Clarify "nine pairs" (line 13):** `"Each of the nine pairs of a new word and one of its own kanji links both ways"` could read `"Every new word links both ways with each of its own kanji (nine pairs in all)."`

## Files and ranges read
All under `<writer-files>\b237-checkpoint-review-50f276175eaa\`:
- `inventory.json` (lines 1–300; full file, 32 lines)
- `01-draft.md` (lines 1–300; full file, 32 lines)
- `02-delivery.json` (lines 1–300; full file, 42 lines)
- `03-accounting.json` (lines 1–300; full file, 11 lines)
- `04-scope.json` (lines 1–300, 301–600, 601–900, 901–1161 [truncated at 20 KB], 1162–1451; full file, 1,451 lines)
- `05-quiz-limits.json` (lines 1–300, 301–600, 601–829; full file, 829 lines)
- `06-article-evidence.json` (lines 1–250, 251–421; full file, 421 lines)

## Limits
- Read-only review confined to the seven listed packet files (`inventory.json` and `01-draft.md` through `06-article-evidence.json`).
- No repository files, Git history, GitHub URLs, CI runs, or external dictionaries were opened or verified independently; factual checks are strictly against `02`–`06` as supplied.
- B237 card verdicts from earlier reviews were not reopened.