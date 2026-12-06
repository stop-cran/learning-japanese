Independent review: zehi Type cues, candidate 99ac2eecf46b

## Snapshot
- Candidate 99ac2eecf46bc3785924a96e3988ee57982fa4a1 is one commit whose parent is the accepted base 078eff5f436e8b8e4800e48184feef739d624d89. Signature status: G. Subject: "Request hiragana for the two zehi Type prompts". It changes 52 paths.
- Manifest: b382db38… -> 9e6ebd5b…. contentVersion: 6a780488f52bc7e8 -> 011b861a14d50832. Android pin: fb79ecd86659.
- I read all 16 packet files from inventory.json serially, each once and in full.

## Scope and actual exposed model
- **Reviewed:**
  - the two `typing_hint: hiragana` additions and what they mean for Type and multiple-choice quizzes;
  - the native red/green witness and the metadata controls;
  - the manifest binding and the .gitattributes change;
  - archive integrity of the B206 checkpoint evidence and the zehi evidence.
- **Not reviewed:** I did not recertify the unchanged Japanese prose or redo the B206 linguistic/editorial review. I checked B206 reviewer reports by hash only and did not read their contents.
- **Agent:** the App's default agent in Auto mode. Auto selects the underlying model dynamically, and the concrete model is not exposed to me.
- **Conduct:** I made one serial tool call per response, used no subagents, made no edits, commits, pushes or posts, and started no persistent processes.

## Per-card verdicts

### words/ぜひ.md
- **Correctness: PASS.**
  - The headword ぜひ is written entirely in hiragana, so the cue is true.
  - The body teaches 是非 at L26 ("can also be written 是非").
  - The real grader marks 是非 Wrong in both baseline and trial. The kana answer grades Exact (canonical column).
  - So the cue steers learners away from a spelling the article teaches but the grader rejects, and grading is unchanged.
- **Scoped coverage: PASS.**
  - 是非 is the only alternative spelling the article teaches, and the one cue covers it.
  - I checked the exact blobs myself: 5998ab3d… (1472 B) -> 6063879a… (1494 B). The +22 B equals len("typing_hint: hiragana\n"). Both blobs have no CR bytes.
  - These fields are unchanged: id, reading, title, jlpt 4, type, kanji [], tags and quiz_exclusions.
- **Comprehensibility: PASS.**
  - It renders as "Spelling hint: hiragana" (values/strings.xml:991) or "Подсказка к написанию: hiragana" (values-ru/strings.xml:1001), below the Type prompt.
  - It names the script without revealing the word.
- **Consistency/quiz safety: PASS.**
  - Same value and same situation as the existing にわたって card: に亘って is rejected there and the hint is "hiragana". It also matches the 也 "kanji" cue.
  - The value meets content-format L233-242.
  - WordTypingHint has one call site, TypeQuestion (WordQuizScreen.kt:308). Its KDoc (L249-251) says it never joins WordQuizPrompt, so it cannot leak into multiple choice.
  - This is only a script cue. It does not make 是非 an accepted answer, and it does not tell ぜひ apart from ぜひとも.

### words/ぜひとも.md
- **Correctness: PASS.**
  - The headword is all hiragana.
  - The body teaches 是非とも and 是非共 (L29) and says "This article keeps kana as its primary spelling" (L34). The cue now matches that.
  - Both taught spellings are Wrong in baseline and trial. ぜひとも grades Exact.
- **Scoped coverage: PASS.**
  - Both taught spellings are among the sampled inputs, and both get the cue.
  - One-line change: 05ed5cd0… (2109 B) -> 2b70d873… (2131 B), +22 B, no CR bytes. All other fields are unchanged.
- **Comprehensibility: PASS.** It renders the same way as for ぜひ.
- **Consistency/quiz safety: PASS.**
  - Same reasoning as for ぜひ.
  - quiz_exclusions are unchanged: [ぜひ, 必ず, 絶対, どうしても, どうぞ, くれぐれも, きっと].
  - Because ぜひ and ぜひとも get the same cue, it neither helps nor hurts telling them apart.

## Witness and integration checks
- **Red/green.**
  - baseline.json and trial.json differ only in the hint column of the three targeted rows (null -> hiragana).
  - canonical, reading, verdict, matched and peer are identical in all 26 rows. The runner enforces this row by row (`assert new == expected`).
  - The red result follows from the evidence: with the baseline hints null, the runner's final check must raise its FAIL. However, baseline.log records only stdout (receipt c373792d…), so the exit code 1 itself is carried, not logged.
- **Controls are real.**
  - にわたって: the real parser reads its existing hiragana hint.
  - 五: has a custom hint.
  - ちょっと/少し: grades Alternative, matched 少し.
  - So both the hint column and the verdict column can change.
- **Harness.**
  - It runs the real ContentParser.parseWord and TypedAnswer.grade over all 5812 words, each checked against the manifest.
  - It builds WordCard without typingHint, so in this harness the hint cannot affect the sampled grading.
- **Metadata controls are real.**
  - stage_cues.py imports reused_changes from tools/audit_n1_batch.py. That file is asserted equal to the base copy, and tools/ is unchanged in the candidate.
  - A declared typingHintChange is accepted (L113-125).
  - An undeclared one is rejected with the exact message at L127.
- **Manifest binding is correct, through a chain of checks.**
  - The runner checks every base word against base manifest b382db… and replaces only the two files, asserting an exact one-line replacement.
  - The hashes of those replacements equal the candidate manifest entries.
  - My own parse shows the candidate manifest differs from base only in contentVersion and those two entries. It has 5812 words/*.md entries.
- **.gitattributes.**
  - The base blob had CRLF on all 20 lines (CR=20, 701 B). The candidate blob is LF-only at 786 B = 701 - 20 + 105, which is exactly the two new -text lines.
  - git check-attr at the candidate: text is unset for zehi-type-cues/** and checkpoint-review/**. export-ignore is still set for docs, tools and .github.
- **Archive integrity.**
  - B206 checkpoint-review: the top inventory matches 29/29, and the two nested inventories match 6/6 and 6/6.
  - zehi evidence-inventory matches 16/16.
  - 52 paths = 45 captured files + 3 inventory/record files + 4 runtime/.gitattributes paths. This agrees with staged-verification.json.
  - These packet files are byte-equal to the archived blobs: record, baseline, trial, staging, gate-results, ui-type-hint, the runner and the harness.
  - The patch SHA equals staging patchSha256.
  - Android WordQuizScreen.kt at fb79ecd hashes to the excerpt's 10c84899….

## Findings
No blocking findings. I found no evidence-backed defect in the two metadata changes, their manifest binding or the archived evidence.

## Optional items (non-blocking)
1. trial.json records content and manifestSha256 as the base (078eff5f, b382db) plus a `changes` overlay. Its link to candidate manifest 9e6ebd… is only implied through record.json. A one-line record note would make it explicit: "trial = base manifest + two overlays whose after-hashes equal the candidate manifest entries".
2. In future witnesses, capture the baseline FAIL line or exit code so the red result is logged, not inferred.
3. This is separate from this repair: it is not a defect here, and I did not sample it.
   - The titles "by all means; definitely" (ぜひ) and "by all means; absolutely" (ぜひとも) are close, and the shared hiragana cue does not make the Type prompt unique.
   - Cross-inputs were not among the 26 samples.
   - If editors confirm this as a collision, the documented remedy is a sharper title or typing_alternatives, not a cue.
4. content-format L234 prefers language-neutral cue values, and "hiragana" stays in Latin script under the Russian caption. Keeping it matches the にわたって precedent; changing it should cover all three cards.

## Limits
- **Fresh evidence (checked in this review):**
  - commit topology and signature status, and the set of changed paths;
  - exact blob SHA, size and CR count for both words and .gitattributes at base and candidate;
  - check-attr results;
  - manifest hashes and the parsed delta;
  - all inventory hash checks and packet-vs-archive equality;
  - reading the metadata-control code;
  - the 17 existing typing_hint cards used as precedent;
  - the Android excerpt hash, its single call site, and the EN/RU caption strings at fb79ecd.
- **Carried evidence (read, not re-executed):**
  - the JVM parser/grader runs: baseline, trial and the working-tree replay;
  - the baseline exit code 1;
  - the staging control execution;
  - the gates: validate (0 errors), build_manifest, 515 unit tests and budget.
- **Not covered:**
  - rendered Android UI, importer/Room mapping of typingHint, the scheduler, and phone acceptance;
  - older apps, which ignore the field;
  - exhaustive grading or Type-prompt uniqueness;
  - whether other kana headwords in the sample (また, または, こらえる, たえる, みじめ, なぐる, うがい, きれい, おばあさん) teach kanji spellings the grader rejects, which is out of scope;
  - the record's source-accounting figures (1060/168) and the issue #60 comment URLs;
  - B206 content and editorial claims.