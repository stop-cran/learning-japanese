B219 confirmation report — consistency/quiz safety and scoped coverage

Candidate: 4705540a243de734e8d9d0314383179717321a09; contentVersion af29f6276e1ec85d; manifest SHA-256 1e9d5e382f40619308cd552174fb5b5968f6ef77093ee45f2157b827d89c299b. Parents: c8bfc67e1c7880a9bced0938fca9b50332574f53 and fb885c1ec36d13ae2655dcaf86e75862e503a9b5. Read-only review; no edits, repository builds/tests, posts or publication.

OVERALL: consistency/quiz safety NEEDS FIX. Confirmed reverse-Type collisions require directed alternatives on 以後 and 以降, with explanations there and in 爾来. The original デイ finding is PARTIALLY RESOLVED by reachability evidence, not repaired in metadata; it is a bounded, documented NONBLOCKING residual for B219's demonstrated stocked pools. Scoped coverage is now CLEAN within the assignment's seven-new/six-retained boundary and the explicit evidence limits below. Coverage CLEAN means the scoped coverage review is complete, not that every quiz direction or arbitrary source is defect-free.

| path | consistency/quiz safety | scoped coverage |
|---|---|---|
| <worktree>\kanji\燎.md | CLEAN | CLEAN |
| <worktree>\kanji\燦.md | CLEAN | CLEAN |
| <worktree>\kanji\爾.md | NEEDS FIX | CLEAN |
| <worktree>\kanji\玖.md | CLEAN | CLEAN |
| <worktree>\kanji\九.md | CLEAN | CLEAN |
| <worktree>\kanji\原.md | CLEAN | CLEAN |
| <worktree>\kanji\来.md | CLEAN | CLEAN |
| <worktree>\kanji\火.md | CLEAN | CLEAN |
| <worktree>\kanji\然.md | CLEAN | CLEAN |
| <worktree>\words\燎原の火.md | CLEAN | CLEAN |
| <worktree>\words\燦然.md | CLEAN | CLEAN |
| <worktree>\words\爾来.md | NEEDS FIX | CLEAN |
| <worktree>\words\九.md | CLEAN | CLEAN |

Table qualifications: 爾 retains NEEDS FIX for the real general/custom-source defect, although it does not block this bounded B219 publication. words/爾来 carries the actionable reverse interactions even though the required metadata fixes belong to retained words/以後.md and words/以降.md, outside the thirteen-row sample. 九 is CLEAN for B219's changes, not a withdrawal of its inherited reading limitation.

Original-item reconciliation

F1 — PARTIALLY RESOLVED; P2/medium residual; HIGH confidence in the defect, bounded confidence in operational nonreachability. Location: kanji/爾.md:9–12 and :40. Full on metadata remains [ジ, ニ], selected on remains [ジ], and the body still documents historical デイ. The original direct publisher reading of 普及版 字通 explicitly identified ジ・デイ as 字音. Exact pinned KanjiReadings.kt:80–116 protects only target.on + target.kun and mutations; quiz_exclusions is not reading protection. The exact-merge 23-native-reading-pool-bound.json still records 128/128 synthetic 爾+泥 failures, offering じ|ない|でい|で with only じ correct. This is a genuine ON reading, unlike 燎's wrong-kind kun やく. The fact that 爾来 is read じらい does not answer an isolated character/on question.

What changed my publication assessment: the exact-merge receipt gives a ranking bound, not merely zero samples. Bad でい scores 2; three distinct safe wrong choices are exhausted before it in full/N1-inclusive pools (lower bound 11 safe keys) and Starter containing both relevant cards (lower bounds 7, 8, 8, 9 across all subsets of optional 両/爽). Each stocked arm also records 0/128 bad offers. I directly reread the pinned native selector and caller: the caller passes all cards in the stack to readingData; those all become readingCards, rather than only the scheduled/unlocked question targets. Thus sparse scheduling alone does not turn a full installed pool into the two-card pool. Extra padding adds cards. This supports the stated stocked-pool boundary; it is not an arbitrary custom-source guarantee.

The original proposed immediate fix, adding デイ to full onyomi, conflicts with the frozen source contract: immutable tools/audit_n1_batch.py:588–595 requires exact source metadata, and the actual frozen source row 681 contains only ジ/ニ. A compatible separate protected-reading mechanism or an owner-approved source-policy change remains the proper general remedy, keeping practice at ジ. Do not alter the frozen list merely to silence this review. As a documented residual with these pool boundaries, F1 does NOT block B219 publication; do not describe it as fixed or universally safe.

Original reverse-Type question — adjudicated per prompt:

| Retained Type target | Answer 爾来 | Decision and reason |
|---|---|---|
| 以来 — “since; ever since”; time · suffix · continuity | Wrong in recorded native grading | NO confirmed collision under the current visible suffix cue. 爾来 supplies the temporal/adverbial sense, but not the requested suffix use. 以来.md:16–21 and 爾来.md:31 explicitly establish both the attachment distinction and the overlapping standalone use. I am relying on the actual suffix cue, not claiming the words never overlap. No alternative required for this prompt as currently authored. Confidence: moderate. |
| 以後 — “after; from then on”; noun · adverb · time | Wrong | CONFIRMED COLLISION. “From then on” admits 爾来's documented adverbial “thereafter/since then.” No sentence, required reading, future-only cue or spelling hint selects 以後. noun/adverb lists available uses; it is not an instruction that every answer must realize both simultaneously. Its additional future/noun uses do not invalidate an answer to the displayed overlapping adverbial sense. Confidence: high. |
| 以降 — “from a point onward; since”; noun · adverb · time | Wrong | CONFIRMED COLLISION. The shown “since” and adverbial time cue admit 爾来 after an established point. Nothing shown requires direct attachment to a newly named date. 以降.md:16–20 explicitly includes past use, including それ以降、連絡はありません. The title's broader past/future range does not exclude the displayed past sense. Confidence: high. |

F2 — P2/medium, publication-blocking quiz-safety correction: accept the two confirmed reverse-Type answers. Locations: words/以後.md:4,8–10; words/以降.md:4,8–10; words/爾来.md:8–9,16–19,31. Evidence: exact-candidate 23-reverse-type-context.json and 08-type-installed.tsv show rejected directed answers; fresh immutable article reads establish the prompts; fresh pinned TypedAnswer.kt shows that differing titles without a directed alternative fall through to Wrong. Fresh WordQuizScreen.kt shows English title and filtered tags, with only the target's own typing_hint—not the source sentence or required reading. Fresh Digital Daijisen 爾来 gives 副、それからのち。それ以来 and a continuing-state example. This is not inferred solely from its broad synonym list.

Impact: a learner can type a semantically valid response to either shown retained prompt and receive Wrong. 爾来's own spelling cue only distinguishes answers to the 爾来 prompt; it cannot constrain the reverse prompts. Meaning exclusions also do not affect Type. Required contract remedy: add typing_alternatives: [爾来] to words/以後.md AND words/以降.md, preserving other declarations, and explain the prompt-specific acceptance in each of those articles and in words/爾来.md. Do not imply universal interchangeability or add a reciprocal alternative to the explicitly cued 爾来 prompt. This follows docs/content-format.md:228–230,252–270 and the assigned remedy. Verify those two directed grades become Alternative while 以来 and cue-incompatible spellings retain their intended behavior. No code change or broad temporal-family rewrite is requested.

Inherited 九 limitation — unchanged, NOT a new B219 regression. The original base/current 九+句 reading arm offered both く and きゅう while only きゅう was correct; the frozen dictionary family supports both numeral readings. The Type cue “Two strokes; kana begin with き.” selects the requested Type form but does not fix a reading question. Nothing in this confirmation changes the inherited classification; do not attribute it to 玖 or claim universal 九 quiz safety.

R2→R3 and upstream integration

• 爾's new 伊/之 exclusions are correct direct symmetric guards on a compatible client. I freshly read native QuizBuilder: excluded(a,b) checks either declaration, and applies both target-vs-option and option-vs-option; no mirrored metadata is needed. The exact-merge regression receipt has no bad arms. Fresh kanji-meaning-01 contains both target directions and third-target controls for 伊/爾 and 之/爾 as well as full-pool trials. Exclusions may reduce option count; they neither introduce a new wrong option nor affect reading/Type, and no new issue was found. The Notes sentence distinguishes older demonstrative glosses from substituting a character into 爾来.
• The three Dictionary-line changes now identify primary entry and sense 1: 燎原の火 2836264; 燦然 1303690; 爾来 1316910. These agree with the selected complete families; comparison entries are not mislabeled as primary senses. No practice-reading, Type or constituent-allocation change results.
• I read all of 24-upstream-integration.diff. PR #79's four demonstrative cards (こちら/こっち/そちら/そっち) change body explanations/examples/links, not front matter or quiz donor metadata. No direct regression or quiz interaction with the thirteen paths was found. Regenerated manifest and rerooted ledgers preserve selectionBase 6c241ca… and use public integration base fb885c1…. This is not a review of every historical behavior of the four demonstratives.

Coverage and cleared checks

All thirteen supplied article bodies were read in full, with the six retained articles assessed only for changes/direct interactions. All nine required reciprocal pairs remain explicit and correctly attributed: 燎/原/火 ↔ 燎原の火; 燦/然 ↔ 燦然; 爾/来 ↔ 爾来; 九 and 玖 ↔ 九. Actual spelling 九 correctly declares only [九]; prose supplies the 玖 comparison.

Selected practice allocations remain 燎 リョウ / 原 ゲン / 火 ひ in りょうげんのひ; 燦 サン / 然 ゼン in さんぜん; 爾 ジ / 来 ライ in じらい; 玖 キュウ supported by numeral 九. All four new kun practice lists are disabled; recognition/source-only rows are not silently promoted to practice. 庭燎 にわび remains a whole-word reading, 燦's さんたる ending and duplicated きらめく divisions are explained, and 爾's archaic second-person おれ is distinguished from 俺. The mixed reading of 燎原の火 is explained rather than misallocated.

The seven new articles satisfy the scoped section, supporting-word, reading-exposure and navigation coverage. Each new word has the required ordered sections, two Japanese meaning examples with readings/translations, constituent links and primary dictionary identification. No unsupported vocabulary JLPT value is inferred. Actual immutable membership and frozen source-index rows independently agree on 燎676, 燦677, 爾681, 玖700, their complete readings, and stroke counts 16/17/14/7; recorded stroke provenance agrees with the corresponding frozen KanjiVG blob identities.

Independent hash check: I read manifest.json from the immutable merge, recomputed its SHA-256 (exact match), checked its contentVersion, and rehashed all thirteen immutable article blobs against its files map. All thirteen match the repository's canonical CRLF→LF hashing. A first raw-byte pass differed only for 来/火; immutable build_manifest.py:18–19 explicitly normalizes CRLF, and the canonical rerun matched both. These were line-ending differences, not content/manifest defects.

No new finding in displayed meaning/reading options beyond the residual and Type finding above. The finite receipts distinguish supplied controls, full pools, stocked sparse pools, undersized pools and alternate holders. Example spelling rejections remain appropriate when an explicit cue selects 火 rather than 炎, 火-left 燦 rather than 粲, 爻-first 爾 rather than 而, or the two-stroke 九 rather than 玖/9. They are not claims that the rejected spelling is invalid Japanese. Full-pool option lists are unions across seeds, not giant single questions.

Sources actually read in this confirmation

Packet root: <writer-files>\b219-4705540a243d-blind.

Fresh full common reads: shared-read-list.json and all named files (00-readme.txt, 01-snapshot.json, all three 02-articles files, 03-retained.diff, 05-selected-families.xml, 17-since-initial-review.diff, 24-upstream-integration.diff); 04-declarations.json in nonoverlapping 1–250,251–500,501–EOF ranges. Common reads reached their returned EOF; current declarations have 725 lines.

Fresh additional full reads: my own initial report-1.md and the specifically supplied author dispositions (treated as hypotheses, not verdicts); 23-native-reading-pool-bound.json, 23-caller-source-trace.json, 23-reverse-type-context.json, 23-meaning-and-sense-regression.json; 08-type-installed.tsv; words-meaning-02 through -13 and words-meaning-binding.json; 07-strokes.json; 11-render-index.json; 12-local-archive.json; 13-package-check.txt; 14-tests.txt; 15-links.json; 16-canonical-validator.txt; 19-reciprocity.json; inventory.json. Also gate-audit.txt, current kanji-meaning-01 and binding, kanji-reading-01 and binding, words-reading-01 and binding. I did not treat the R2 reading of words-meaning-01 as a new independent read of the merge's slice 01.

Fresh immutable source reads: manifest and all thirteen article blobs for hashing; full 以来/以後/以降 and 爾来/爾 articles for consequential line checks; batch-219-membership.json; four selected source-index rows; relevant audit_n1_batch.py and build_manifest.py fragments; content-format.md:98–280. Fresh pinned Android fb79ecd8 source: KanjiReadings.kt through the selector and queue introduction, ReadingData.kt, relevant caller/padding/showNext portion of KanjiReadingViewModel.kt, full QuizBuilder.kt and TypedAnswer.kt, relevant WordQuizScreen prompt/Type fragments. Fresh web source: Digital Daijisen 爾来 at https://kotobank.jp/word/%E7%88%BE%E6%9D%A5-535325. The original direct Jitsū 爾 publisher check is carried forward, not represented as a fresh fetch this round. No other review reports or other reviewers' histories were read.

Images actually viewed: all four contact sheets desktop-contact-1.png, desktop-contact-2.png, mobile-contact-1.png, mobile-contact-2.png; all nine mobile-00-table-00.png through mobile-08-table-00.png. The desktop overview showed no observed cross-card rendering inconsistency; mobile far-edge captures preserved the reading/example text omitted from the left-edge contact views. These are local Python-Markdown/browser captures, not native Android. Contact-sheet overviews and mobile top crops are not a claim that I independently inspected every pixel of every full-resolution page or personally exercised scrolling.

Accepted as recorded, NOT rerun

• Exact-candidate finite JVM/native-core trials, including bounds/counts in 23; kanji reading 2,304 trials, word reading 768 trials, and the meaning/control arms. The word harness uses exact selector fragments but a direction-identity stand-in and Python-serialized WordCard inputs; it is not native importer/Room/UI/scheduler execution. The reading pool ordering argument was checked against directly read source; donor inventory counts and recorded executions were not independently rebuilt.
• The 526-test OK receipt (including its shown test warnings/retry output), canonical-validator “0 error(s),” 88-local-link screen and external 200 statuses, package budget receipt (11,505 archive files), and archive receipt (11,504 verified runtime hashes). These are different recorded measures, not independent test execution by me. Link reachability is not claim support.
• Reciprocity receipt: 2,294 required pairs, 810 frozen/active baseline pairs, no failed directions/absent pairs; historical carried-forward cohort remains a recorded check, not a re-audit of all historical ledgers. Current mechanical batch audit records four new kanji, three new words, six changed reused articles, nine required reciprocal pairs and 76 indexed dictionary families. I independently checked the scoped mappings/selected families, not all 76 complete family bodies.

Limits and optional items

No denied tool call occurred in this confirmation. A direct attempt to read Android 70159e53 failed because that commit is not available as a tree in the local Android checkout; I did not fetch it or claim its source was independently read. I used the available pinned fb79ecd8 source and label the supplied two-revision caller/blob comparison as recorded evidence. Its contentCandidate label remains R2, as disclosed in the assignment; the unchanged 爾/泥 readings and exact-merge pool receipt are the relevant bridge, not an assertion that the old label is a new candidate run.

No native app/device, Room/importer, physical fonts, arbitrary custom source, exhaustive random/semantic correctness or publication acceptance is certified. I did not rerun repository scripts, tests or archive construction. I did not newly verify all six external example passages in publisher context or make a global originality/naturalness judgment; the original incomplete context checks remain incomplete. The present scoped consistency/coverage verdict does not substitute for the separate linguistic/source-context facet. No optional style edits or expanded cleanup are requested. Preserve the inherited 九 limitation and the documented F1 boundary; fix F2 before treating this facet as publication-ready.