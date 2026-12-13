Snapshot: packet b239-checkpoint-review-1cab47c75f17 (receipt commit 1cab47c75f17ddd0c7605660d51109e92cc2093d)
Model: Gemini 4 Neon (gemini-4-neon)
Verdict: NEEDS FIX

## Findings

### 1. `綸子` / `綾` explanation omits the alternate spelling `綾子`
- **Draft sentence (`01-draft.md:26`):** `綸子 (りんず, “figured satin”) is not used as evidence for 綸's リン, because Digital Daijisen explains its りん as a later Chinese reading of 綾.`
- **Problem:** `綾` appears without a reading, gloss, or connection to `綸子`. A reader who has not opened `kanji/綸.md` cannot tell on one reading why a reading of a different kanji (`綾`) explains the `りん` in `綸子`.
- **Evidence:** `04-scope.json:1254-1260`; `06-article-evidence.json:238` (Digital Daijisen also writes the word `綾子` and explains `りん` and `ず` as later Chinese readings of `綾` and `子`).
- **Proposed rewording:** `綸子 (りんず, “figured satin”) is not used as evidence for 綸's リン, because Digital Daijisen also writes the word 綾子 and explains its りん as a later Chinese reading of 綾 (あや).`

### 2. “One such case” in the final replay can be misread as implying other non-inherited collisions exist
- **Draft sentence (`01-draft.md:43`):** `One such case in the final replay is inherited from earlier batches.`
- **Problem:** Saying “One such case” leaves open the reading that the final replay had *other* attested-reading collisions that were not inherited, whereas `竜` is the **only** attested-reading collision in the entire final replay.
- **Evidence:** `05-quiz-limits.json:291-294` (`attestedWrongOptionRows`: every row with an attested wrong option is `竜`'s N1 row and its eight two-card pairs, before and after this batch).
- **Proposed rewording:** `The only such case in the final replay is inherited from earlier batches.`

### 3. Collision bullets for `聡` and `綜` omit the quizzed reading `そう`, and transitive “head” is dictionary jargon
- **Draft sentences (`01-draft.md:9-10`, and similarly `01-draft.md:39`):**
  - `The question for 聡 offered 菊's きく in the set of 聡 and 菊; 字通 (じつう) lists きく, “to hear”, among the readings of 聡.`
  - `The question for 綜 offered ふ in each of 21 two-card sets with a card read フ, such as 不 or 父; Digital Daijisen and the *Seisenban Nihon Kokugo Daijiten* head ふ, written 綜, as the classical form of the verb へる, “to stretch the warp threads on a loom”.`
  - (`01-draft.md:39`: `the spelling 栄曜, which the *Seisenban Nihon Kokugo Daijiten* heads with 栄耀`)
- **Problem:** Bullets 1 and 2 state what the wrong option competed against (`against りゅう`, `against とう`), but bullets 3 and 4 omit `against そう`, forcing the reader to infer what reading `聡` and `綜` were being quizzed on and that `ふ` was offered as a wrong option. In addition, transitive `head` (“head ふ”, “heads with 栄耀”) is lexicographical jargon that can stumble a general English reader on first pass.
- **Evidence:** `05-quiz-limits.json:382-383` (`聡`'s `そう` question; `綜`'s `そう` question).
- **Proposed rewording:**
  - `With a reading question for 聡, the question for 聡 offered 菊's きく as a wrong option against そう in the set of 聡 and 菊; 字通 (じつう) lists きく, “to hear”, among the readings of 聡.`
  - `With a reading question for 綜, the question for 綜 offered ふ as a wrong option against そう in each of 21 two-card sets with a card read フ, such as 不 or 父; Digital Daijisen and the *Seisenban Nihon Kokugo Daijiten* list ふ (written 綜) as a headword for the classical form of the verb へる, “to stretch the warp threads on a loom”.`
  - (`01-draft.md:39`: `the spelling 栄曜, which the *Seisenban Nihon Kokugo Daijiten* lists alongside 栄耀 as a headword`)

### 4. Short-summary disclosure does not explain why the summaries are noteworthy
- **Draft sentence (`01-draft.md:39`):** `In three review rounds, two correctness rechecks and the first comprehensibility review, the reviewer also sent a short summary restating its report after sending it; these summaries are recorded with the reviews and add no verdict.`
- **Problem:** A reader who did not watch the batch does not know why a reviewer sending a short summary after its report is a reportable exception (each review round asked for one report, and autopilot task-completion summaries produced a second message). Without naming the one-report rule, the sentence reads as an unexplained procedural aside.
- **Evidence:** `04-scope.json:999-1051` (`procedureExceptions`).
- **Proposed rewording:** `Each review round asked for a single report, but in three rounds (two correctness rechecks and the first comprehensibility review) the reviewer's session also sent a short task-completion summary restating its report afterward; these summaries are recorded with the reviews and add no finding or verdict.`

## Optional suggestions

1. **Plain-English wording for `source window` / `pinned JMdict families` / `support word` (`01-draft.md:12`):** “17 pinned JMdict families” is internal authoring jargon; “17 JMdict entries containing 耶 in the pinned snapshot” is immediately clear, and briefly glossing “support word” (e.g., “a usable word card to support the kanji”) helps a reader who hasn't memorized batch terms.
2. **Readings on secondary Japanese examples (`01-draft.md:26, 35, 39`):** Consider adding readings (and brief glosses where helpful) for `綜合`/`総合` (`そうごう`), `黒耀石`/`黒曜石` (`こくようせき`, “obsidian”), `光耀` (`こうよう`), `耀う` (`かがよう`), `綜芸` (`そうげい`), `綜芸種智院`, `宣耀殿`, `極める` (`きわめる`, in line 35 so “the verb” is unmistakable), and `炫耀` / `聡哲` / `栄曜` (in line 39). Also consider adding `(a newspaper frequency mark)` the first time `news2` appears (`01-draft.md:16`).
3. **Cause-and-effect order in the Typing exercise paragraph (`01-draft.md:28`):** Moving the final sentence (“A word card for 栄華 was drafted and withdrawn...”) immediately after “which has no word card” explains *why* `栄華` could not be carded like `錯雑` before introducing the consistency `NEEDS FIX` and the owner's narrow exception.
4. **Why `陶` is omitted from the final replay (`01-draft.md:43`):** Adding “because no new card offers a reading” (from `05-quiz-limits.json:381`) after “the final replay does not include 陶” answers the natural reader question of why `陶` was not replayed alongside `竜`.
5. **Minor phrasing in Quiz limits (`01-draft.md:45, 47`):** In line 45, clarifying “deck version (before or after this batch)” makes the four arm dimensions concrete. In line 47, a brief phrase noting that katakana cards (`カメラ` and `ホテル`) do not fill hiragana distractor slots explains why `聡明`, `経綸`, and `栄耀` showed fewer than four options in a three-card pool.

## Files and ranges read
All under `<writer-files>\b239-checkpoint-review-1cab47c75f17\`, read in full in order, one `view` call per response, ≤300 lines per call:
- `inventory.json` (lines 1–38)
- `01-draft.md` (lines 1–47)
- `02-delivery.json` (lines 1–42)
- `03-accounting.json` (lines 1–11)
- `04-scope.json` (lines 1–300, 301–600, 601–900, 901–1136 [20 KB truncation], 1137–1400, 1401–1502)
- `05-quiz-limits.json` (lines 1–300, 301–600, 601–900, 901–1200, 1201–1500, 1501–1752)
- `06-article-evidence.json` (lines 1–300, 301–440)
- `07-remaining-grade.json` (lines 1–184)

## Limits
- Read-only review restricted to the eight supplied packet files (`inventory.json` and `01`–`07`). I did not inspect Git commits, live GitHub links (`#60`, `#93`, CI runs, or `reconciliation.md`), dictionary sites, or rendered GitHub comment formatting.
- All factual cross-checks rely on the supplied packet summaries (`02`–`07`) rather than recomputing hashes, running trials, or reading full repository files outside the packet. All numbers, commit SHAs, CI run IDs, and verdicts in `01-draft.md` matched `02`–`07` wherever checked.