B228 delta recheck — consistency/quiz-safety and scoped coverage

Candidate: faa310468199832517e3ebea93b96c1a352ad23b. Integration base: ad4ae404ddd9b88b685ae57af60cf456c383ad72. Selection/R1 base: 7db53a24dc9c4f243af9ab7f7a32b38c02bfcff4. Compared with reviewed R1 70bf8e161a9f0e37cb444b3ff32950fefe55e9bd. Actual model: GPT-6.1 Sol, model ID gpt-6.1-sol.

RESULT
No introduced consistency/quiz-safety defect or scoped-coverage gap found. All thirteen scoped article paths are CLEAN for both facets, subject to the explicit limits below. I1 is WITHDRAWN as a content defect: candidate documentation and the legacy checker's actual code establish the compatibility disagreement. This does NOT mean the legacy lint passes: its supplied result remains 10 errors and 16 warnings, exit 1. No new actionable finding, severity assignment or required authoring remedy remains in my facet.

1. I1 reconciliation
Freshly read candidate docs/content-format.md:100–112 explicitly permits compound/phonetic-compound tags, calls phonetic an optional verified component, and reserves structure-unclassified for cases where historical classification has not been established. Freshly read legacy n1_batch_tool.py:15–20,80–110: KANJI_KEYS omits phonetic, the unknown-key branch rejects it, and every source row pending at freeze is forced to start with structure-unclassified regardless of subsequently documented analysis. That explains exactly the seven new errors: three phonetic-key errors and four classification-prefix errors. The cards distinguish cited historical interpretations rather than pretending disagreement does not exist. Replacing their classifications or deleting documented phonetic fields just to satisfy this old checker is not a justified content fix.

The freshly read supplied repository-validator output is '0 error(s)'. Thus the withdrawal and explicit older-linter-limit disclosure are supported. I have not independently verified the writer's 184-card count or B227 precedent/lint history and do not rely on those claims for this conclusion. Candidate binding/clean-worktree status of the two repository files is coordinator-supplied, not independently checked by Git. Updating the old checker is OPTIONAL follow-up tooling work outside these thirteen content scopes; do not describe the old check as green.

2. Changed passages and merge regressions
• 胤: '幺 above 月' replaces 'beside'; it is consistent with the displayed modern character and is presented as a shape cue, not a new historical derivation. 'Other than his lawful wife' preserves the historical distinction without excluding a nobleman's child by another partner. No front-matter quiz change.
• 落胤: lawful-wife wording is consistent with 胤; 嫡子 now includes 'the heir to a house, or a legitimate child', avoiding the earlier overly narrow comparison. Father's rank and historical register remain explicit. This does not turn 嫡子, 後胤 or 子孫 into exact equivalents of 落胤.
• 脩: 修理 now supplies しゅうり/'repair'; metadata IDs 1429750,1979510,1332400 match the supplied pinned entries for 長い,干し肉,修理. These comparisons do not falsely assert that their JMdict entries contain 脩 spellings. Source-only kun readings remain distinct from selected quiz readings.
• 張: naming 膨 as the other character in 膨張 makes the component explanation explicit; no identity, navigation or quiz declaration changes.

Fresh full snapshots plus the exact delta show no change to answer labels, quiz readings, exclusions or typing declarations in these four edits. The other nine scoped paths are unchanged by the supplied revision bindings. All nine reciprocal article/word relationships remain present: 肇/国–肇国, 落/胤–落胤, 束/脩–束脩, 膨/張/脹–膨張. 脹's displayed 膨脹 correctly links to canonical words/膨張.md; canonical kanji:[膨,張] must not be changed to include a character absent from that spelling.

The selected new on prompts remain 肇 チョウ, 胤 イン, 脩 シュウ, 脹 チョウ, with quizKunyomi:[] on all four. Recognition/source-only readings are explained but not silently promoted to tested answers. The 48 kanji and 36 word exclusion pairs remain conservative ambiguity protection, not assertions that every excluded pair is synonymous. Retained interaction scope remains narrow; no broad rewrite or unrequested additional word-family authoring is needed.

Merge effects: the supplied snapshot/integration and revision-comparison receipts bind the new manifest (SHA256 24be9c17ee7bff1945d1101b973b50bf047abacd2770ac0684300b3859bd6db2), source integration, article hashes and unchanged upstream kanji/words/strokes trees. Current source/progress integration uses ad4ae404 as base and 7db53a24 as selectionBase. I found no scoped merge regression in the articles/declarations. Upstream kana-notes prose is outside scope and was not reviewed.

The current supplied reading-pool receipt reports N1-only 1152, N1-and-easier/All 2143, Starter 118. Its eight new-target arms (four targets × two large pools), each 64 available four-distinct-option draws, report zero attested wrong choices. The installed-order receipt reports 698 arms ×128 seeds and 32,640 unavailable draws; the revision comparison reports the complete bounded literal-reading TSV byte-identical to R1. These are supplied executions, not executions by me. Unavailable draws are not passes. Existing 竜/りん collisions occur on published parent and candidate, not an introduced B228 defect; changed N1 frequencies 15→10 do not establish a fix or regression.

I freshly read both current Type TSVs completely: 41 cases plus summary each, 5904-word input. Exact spellings grade Exact, target kana KanaOnly; distinct/homophonic words and the tested reverse substitutions grade Wrong. Genuine dictionary alternatives 束修 and 膨脹 still grade Wrong against explicitly requested 束脩/膨張. The spelling-specific hints disclose the distinction. Removing target declarations changes 28 hints and zero grades; the supplied R1/current comparison shows no changed grades or hints. Hints must not be credited with changing grader acceptance. No handset Type screen was tested.

Forward/reverse meaning and word-reading assessment combines the freshly reread unchanged declarations/article content with the R1 evidence; I did not freshly inspect current raw meaning TSVs or independently rerun their generators. No evidence here establishes a universal four-option guarantee: the R1 undersized 落胤 word-reading pool had three options. The supplied broader gates report audit/quiz_safety/reading_exposure/reading_options/meta_scan/word_quiz/budget/grammar exit 0 and lint exit 1; these gate names alone are not proof of unbounded behavioral coverage.

3. Per-path verdicts
Path | Consistency/quiz-safety | Scoped coverage
kanji/肇.md | CLEAN | CLEAN
kanji/胤.md | CLEAN | CLEAN
kanji/脩.md | CLEAN | CLEAN
kanji/脹.md | CLEAN | CLEAN
words/肇国.md | CLEAN | CLEAN
words/落胤.md | CLEAN | CLEAN
words/束脩.md | CLEAN | CLEAN
words/膨張.md | CLEAN | CLEAN
kanji/国.md | CLEAN | CLEAN
kanji/張.md | CLEAN | CLEAN
kanji/束.md | CLEAN | CLEAN
kanji/膨.md | CLEAN | CLEAN
kanji/落.md | CLEAN | CLEAN

CLEAN means no defect found within the assigned article/interaction scope and evidence, not comprehensive certification of all legacy content or all runtime behavior. The five retained paths were judged only on changed passages/direct B228 interactions, even though their supplied snapshots were read fully.

4. Reconciliation of R1 limits
• I1 validation contract: WITHDRAWN as content defect for the reasons above; failing legacy lint remains disclosed.
• Three pending 脩 comparison-word IDs: RESOLVED in current metadata and fresh supplied entry context.
• Remaining new scanner leads (字通 dictionary name on four cards; 落とし as an element of 落とし胤): RESOLVED by context, not by falsifying vocabulary metadata. The metadata-context receipt still records rawAssertionExit:1; its strict lexical match is not a content verdict, and I do not relabel that assertion a pass. No pending new author fix remains there.
• Inherited 束 つか/つか.ねる and 落 お.ち missing legacy reading rows, inherited retained citation gaps (張/束 and related words): UNRESOLVED, pre-existing/outside changed interactions. Do not repair them merely to make B228 lint appear clean.
• 脹→canonical 膨張 declaration warning: WITHDRAWN as a missing-link/content defect; its alternate-spelling limitation remains disclosed. Both directions of navigation are present.
• Dictionary alternative spellings rejected in exact Type: RESOLVED as a reviewed identity/UX distinction, not as acceptance of those alternatives. Broader alternative-spelling grader support would be OPTIONAL separate behavior work.
• Correct parent ordering/pool accounting and selected-vs-source readings: RESOLVED at supplied-receipt/content-review level; 2139→2143 actual ordered kanji and 1148→1152 N1 distinguish pool sizes from source-progress counts 1149/1228. No independent execution/hash recomputation by me.
• Sparse/null arms and finite pools/seeds: UNRESOLVED validation limits; kun prompts deliberately disabled. No unavailable arm counted as a pass and no exhaustive-deck claim.
• Existing 竜 collisions: UNRESOLVED pre-existing behavior outside thirteen paths, not a B228 finding.
• Raw TSV partial coverage: PARTIALLY RESOLVED. Both current Type outputs are fully read; raw current large reading/meaning TSVs are not fully reread. R1 samples and supplied current equality receipts remain the basis described below.
• Publisher verification: PARTIALLY RESOLVED. Fresh supplied publisher/source extracts and pinned dictionary families were read; no fresh network fetch by me. My R1 independent 胤 Kotobank fetch confirmed Digital Daijisen and Jitsū sections despite the supplied source-summary omission; that observation is carried from R1, not a fresh fetch. Source receipts are not endorsements of every external claim or exhaustive plagiarism/idiomaticity checks.
• Manifest/source-index/hash/signature provenance: PARTIALLY RESOLVED through current bound receipts and fresh content reads; hashes, signatures and tree equalities were not independently recomputed or cryptographically checked by me.
• Stroke evidence: PARTIALLY RESOLVED at supplied mapping/count level: 14/9/11/12 source paths agree with counts. Actual geometry/conversion/handwriting was not inspected or executed.
• Android import/handset/screens/scheduler/handwriting: UNRESOLVED and outside this read-only recheck. Production-core trial evidence is not a device trial.
• Broader family coverage/additional articles: OPTIONAL, not a scoped-coverage failure. Source-only readings need not each acquire a newly authored word card in B228.

5. Exact review extent and provenance
Fresh full reads, in required order: b228-faa310468199-blind/shared-read-list.json, then all fourteen entries: 01-snapshot.json; 02-articles-01.txt through 02-articles-05.txt; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml and 02.xml; 06-publisher-evidence.json; 06c-integration.json; 08-article-delta.diff; 09-revision-bindings.json. This includes all eight new articles and all supplied retained snapshots, not just delta snippets.

Then full reads of all ten requested supplements: b228-r2i-type-boundary.json; b228-r2i-pool-boundary.json; b228-r2i-metadata-context.json; b228-r2i-revision-comparison.json; b228-r2i-source-check.json; both b228-faa310468199-type-r2i TSVs (installed-stdout.tsv and without-target-declarations-stdout.tsv, all 41 cases and summary); gates-r2i/lint.txt and results.json; literal-installed/receipt.json.

Additional fresh file reads: blind/07-strokes.json in full; b228-r2i-validate.txt in full; candidate worktree docs/content-format.md:100–112 and docs/n1-handoffs/2026-11-25/code/lean/n1_batch_tool.py:15–20,80–110 at the exact paths you supplied. I reread shared-read-list.json and 01-snapshot.json in full. Additional directory-only views: parent files directory (listing too large, no file-content review implied) and the blind directory listing. No other fresh files or other reviewers' reports read.

Carried R1 raw extent, not fresh current reads: literal Installed.kt and receipt fully; literal stdout lines 1–30 and 500–698; kanji reading stdout 1–75; kanji meaning stdout all 393 lines; word reading stdout all 17 lines; word meaning stdout 1–171,433–467,521–528,553–556,561–591,593–EOF; both R1 Type outputs fully; the R1 shared packet/families/boundary/source/gate evidence previously reported. Those intentional samples do not imply all raw rows were inspected. The R1 word/meaning evidence and code analysis are carried only where current unchanged content/declarations and supplied comparison support them.

I used direct in-place view reads only for this recheck, one per response. No commands, Git, tests, edits, agents, primary-checkout inspection, independent recomputation or fresh external fetch; no permission denial occurred. All runtime outputs, gate exits, hashes, signatures, tree comparisons and source-extraction assertions discussed above are supplied evidence. My fresh work is reading/comparing their visible content and assessing the scoped semantics and consistency. Confidence is high in the I1 withdrawal and the absence of an introduced defect in the visible article delta; behavioral assurance remains bounded by the stated supplied trials and review extent.