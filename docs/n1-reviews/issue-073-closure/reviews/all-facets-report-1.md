## Snapshot

**CLEAN for the bounded supported typing-cue repair; no actionable defect found.** This is a read-only review of [learning-japanese#73](https://github.com/stop-cran/learning-japanese/issues/73), not a PR review or publication authorization.

- Candidate: `1a6dd734e8ab53a38d227ee36e80af6098bbb155`.
- Published base supplied: `73eb93f96a7ff7ba9066bd473f1abccc828e457e`.
- contentVersion: `04177dff1efafbb3`.
- Pinned Android: `c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07`.
- Independently computed inventory SHA256 matches `f795f9c5c740b8520d04bc89db7745f6c3b26e0048013865d4c3dda0534d40eb`. Candidate signing/unpublished status is supplied provenance, not an independently verified Git-signature/publication claim.

## Scope/models and actual reads

One fresh reviewer; no other agents, peer reports, checkout mutations, commits, network publication or comments. Auto mode is observable; the concrete underlying model is not exposed to me. No launch label is treated as independent model attestation.

Paths below are relative to the supplied review packet unless noted. Full reads mean through EOF.

| Evidence | Actual scope read |
|---|---|
| Packet and change | `overview.txt`, `inventory.json`, `change.diff` (all 253 lines), `integrity.json`, `gates.json`, `source-record.json`, `prompts.txt`, `native-result.json`, `compose-results.json`: full |
| Articles/components | `articles.txt`: complete `words/搾る.md:1–37` and `words/絞る.md:1–61`; `components.txt`: complete `kanji/搾.md:1–45` and `kanji/絞.md:1–56`; complete 115-line `jmdict-family.xml` |
| Documentation | `contract.txt`, covering `docs/content-format.md:160–235`, including the new table row and full new subsection |
| Python implementation | `validator-context.txt` covers `tools/validate.py:1–295`; `source/tools/validate.py:296–690` read directly. The complete source was also hash-verified for the in-memory probe |
| Python tests | `test-fixtures.txt` covers `tools/test_validate.py:1–120`; `test-context.txt` covers 510–610; direct source reads 346–509 and 737–832; targeted raw-key-test search. The unrelated remainder of the 1,245-line test file was not read |
| Native excerpts/tests | Full `android-parsing.txt` (FrontMatter 1–105; ContentParser constants and 623–648, 703–711), `android-ui.txt`, `AndroidTypingHintParserTest.kt:1–70`, `ComposeAcceptanceTest.kt:1–249` |
| Raw native sources | Under the supplied integrity packet’s `native-source`: full `provenance.json`, `tools/issue73-supported-replay-effective.py`, `derived/Replay.kt`, `result/native-stdout.tsv`, and raw `android/.../ui/WordQuizScreen.kt`; raw `WordQuizViewModel.kt:144–205,397–451` plus targeted TypeQuestion/database/grading/recording matches with context |
| Raw Compose results | Under `compose`: all three run logs and final-green XML fully read; mutation/leak-mutation XML suite, testcase, failure-message and relevant caption lines inspected, not their full stack traces |
| Raw content gates | All seven `.txt` logs under `issue73-gates-1a6dd734e8ab`: unit-tests, validate, budget, grammar, manifest, manifest-unchanged, packages |
| Images | All seven: `words-desktop-00.png`, `words-desktop-01.png`, `words-mobile-00.png`, `words-mobile-01.png`, `word-contract-desktop-00.png`, `word-contract-mobile-00.png`, `mobile-typing-hint-right.png`; also full `words-results.json`, `word-contract-results.json`, `right-edge.json` |

## Verdicts

| Article | Correctness | Scoped coverage | Comprehensibility | Consistency / quiz safety |
|---|---|---|---|---|
| 搾る | **CLEAN** — 扌 is its visible left-hand component; the added sentence makes no etymological or exclusive-sense claim (`words/搾る.md:25`). | **CLEAN** — extraction-focused introduction remains intact; shared-family/limited-interchangeability qualifications remain explicit (16–19, 29–37). No obligation to expand to all 13 senses in this repair. | **CLEAN** — the cue identifies the desired spelling and explicitly contrasts 絞る. Desktop/mobile captures show the complete paragraph legibly in context. | **CLEAN** — cue is separate at line 8; ID, reading, title, absent word-JLPT field, tags and exclusions are preserved. Existing one-sided 絞る exclusion remains effective. |
| 絞る | **CLEAN** — 糸 correctly identifies the visible left component (`words/絞る.md:40`); dictionary preference is not misrepresented as an absolute restriction. | **CLEAN** — cloth-wringing, narrowing and selected figurative uses remain; omitted specialist/extortion senses are explicitly bounded (17–34, 50–60). | **CLEAN** — the article labels the 搾る lemon example deliberately, then explains the thread cue. No contradictory instruction to accept every spelling everywhere. Full captures preserve the explanation. | **CLEAN** — cue is separate at line 9; identity, N2 word level, tags, titles, readings and exclusions remain unchanged. No cue reaches the shared choice prompt. |

**Documentation: CLEAN for the supported contract.** The new field row and subsection distinguish authoring errors, defensive hint dropping, general malformed-header rejection and Type-only presentation. The mobile table scrolls horizontally: its right edge is offscreen initially, but the dedicated right-edge capture shows the entire new description. That is not evidence of lost content. These are browser layouts, not Android screenshots.

## Findings

**None requiring correction within this six-file change.** No severity-tagged defect is supported by the inspected evidence.

The important correctness checks are:

- **Raw declaration validation is correctly placed before YAML interpretation.** `tools/validate.py:71–104,145–190,221–240` checks raw keys/declarations, rejects duplicates including equal-value duplicates, and only quotes an already-valid hint in the YAML working copy. Number/boolean/date-shaped values remain text. Invalid hints still add explicit errors; normal header validation is not bypassed.
- **Type-only separation is structural.** `WordQuizScreen.kt:113–145,165–179,255–293` keeps the new caption out of choice prompts and calls it only from TypeQuestion. `Replay.kt:244–252,311–325` preserves the entity hint but excludes it from WordCard, which supplies grading and candidate scoring. The explanatory article paragraph may appear in post-answer article content; that is not a pre-answer multiple-choice clue.
- **Identity and grading remain unchanged.** The diff adds only each hint and its explanatory paragraph to the articles. The native replay checks all 5,762 word entities, all 23,042 directed score pairs touching either target, and 144 seeded option draws per snapshot. Its before/after choice digest is identical. Correct spelling remains Exact, the other spelling Wrong, and しぼる KanaOnly. `WordQuizViewModel.kt:405–434` still records the actual target word identity, not the cue.
- **Native evidence tests the relevant observable behavior.** The Compose source hashes the actual candidate inputs, parses them, maps to entities, round-trips through Room, and drives the real ViewModel/Screen. Raw final-green XML records 7 tests, 0 failures/errors/skips. Removing the Type caption fails both caption tests; leaking it into Question fails both EnToJp absence tests. English/Russian captions and missing-hint negative controls are exercised. These are inspected recorded runs, not native runs I executed.
- **Fresh read-only parser probes add edge coverage.** I independently verified the copied validator SHA256 `b49bc80d8043b68dabafd50aef65d5eebc5835917b95283c8a1f032e26ca1fff` and executed its unchanged parser/declaration AST functions in memory with file reads mocked: **26 accepted and 108 rejected as expected, 0 failures**. Cases include whitespace before the colon, BOM/CRLF, surrounding Unicode whitespace, numeric/boolean/date-like text, 32/33 supplementary code points, every C0/C1 control internally, all forbidden characters, equal/unequal duplicates, encoded/tagged/anchored keys, comments, unrelated scalar text, malformed continuations and delimiter prefixes. No files or repository modules were written/imported.
- **Recorded content gates are coherent.** Raw logs report 492 tests with OK, validation `0 error(s)`, the expected manifest version and successful package checks. Manifest changes are limited to the two article hashes and contentVersion in the complete diff. These are supplied historical gate results, not a freshly rerun full suite.

## Optional

No optional content expansion or unrelated cleanup requested. Additional permanent tests for whitespace-before-colon and BOM/CRLF specifically on typing_hint could be useful later, but existing general-header coverage plus the fresh probes do not justify a blocker.

## Limits

- I reviewed source and recorded evidence; I did not independently rebuild Android, rerun the full Python/JVM/Compose suites, verify the commit signature, recompute every inventory entry, or regenerate the complete manifest/packages. Only the inventory and validator hashes were independently recomputed here.
- The JVM replay executes extracted production logic with documented stand-ins, not the app import transaction. Compose/Robolectric closes the specific parser→entity→Room→ViewModel→Screen gap using an in-memory database and filler deck; it does not demonstrate network download, production import/update transactions, an existing-device database migration, or real review-history persistence through an upgrade.
- **UNVERIFIED:** handset/APK/public-release acceptance, actual IME/keyboard/font-scale/TalkBack behavior, native human legibility and learner/native-speaker acceptance. Browser captures and Compose semantic assertions cannot establish those.
- **UNVERIFIED across historical app versions:** the documentation’s older-app compatibility statement was not replayed against older binaries. The supported pinned implementation is the review target; ignoring an unknown field would not itself repair typing ambiguity on an old app.
- Seeded option checks are not exhaustive over all seeds or all corpus targets. I decline to infer universal semantic uniqueness of every distractor. Preserved WordCard inputs, pairwise exclusion logic and bounded replay establish the relevant regression boundary, not a new whole-corpus audit.
- I considered the literal Wrong verdict for the alternate spelling and retained kana partial credit; changing either would violate the requested unchanged-grading boundary. The new cue makes that spelling-specific task explicit rather than redefining Japanese synonymy.
- I do not claim new corpus-frequency evidence, historical kanji formation, universal interchangeability, or a fresh external/native-speaker attestation of inherited examples. Full pinned JMdict supports the shared family and spelling preferences; narrower article scope is disclosed.
- The helper’s English/Russian checks concern UI captions; the article corpus remains English. I did not assess broader translation/tag-localization completeness. Invisible-format-character policy and unusual Unicode display shaping beyond the specified code-point/control rules are not adjudicated by this repair.

## Code readiness

**CLEAN — no code or article change requested before the writer’s next bounded maintenance step against the pinned Android implementation.** This verdict is supported by the complete six-file diff, relevant source trace, inspected native/Compose controls and fresh in-memory parser probes. It is not handset, native-speaker or public-release approval.