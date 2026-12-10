B228 R1 independent consistency/quiz-safety and scoped-coverage review

Reviewer model: GPT-6.1 Sol (gpt-6.1-sol).
Candidate: 70bf8e161a9f0e37cb444b3ff32950fefe55e9bd.
Base: 7db53a24dc9c4f243af9ab7f7a32b38c02bfcff4.

Outcome: I found no demonstrated introduced wrong-answer, identity, reciprocal-navigation or selected-reading defect in the reviewed material. Scoped authoring coverage is adequate for all thirteen paths. There is one unresolved integration/validation-contract finding affecting the four new kanji: the supplied repository lint actually fails on their new formation metadata. This is not evidence that the linguistic classifications are wrong or that Android rejects them. Resolve or explicitly disposition that contract mismatch before describing validation as wholly clean.

PER-PATH VERDICTS
“Consistency/quiz-safety” includes supplied integration-check compatibility. NEEDS FIX below refers only to finding I1, not a demonstrated unsafe quiz. CLEAN means no actionable introduced problem found within this bounded review, not exhaustive runtime certification. Retained verdicts cover changed passages and direct interactions only.

| Path | Consistency/quiz-safety | Scoped coverage |
|---|---|---|
| kanji/肇.md | NEEDS FIX — I1 only | CLEAN |
| kanji/胤.md | NEEDS FIX — I1 only | CLEAN |
| kanji/脩.md | NEEDS FIX — I1 only | CLEAN |
| kanji/脹.md | NEEDS FIX — I1 only | CLEAN |
| words/肇国.md | CLEAN | CLEAN |
| words/落胤.md | CLEAN | CLEAN |
| words/束脩.md | CLEAN | CLEAN |
| words/膨張.md | CLEAN | CLEAN |
| kanji/国.md | CLEAN | CLEAN |
| kanji/張.md | CLEAN | CLEAN |
| kanji/束.md | CLEAN — inherited lint errors excluded | CLEAN |
| kanji/膨.md | CLEAN | CLEAN |
| kanji/落.md | CLEAN — inherited lint error excluded | CLEAN |

ACTIONABLE FINDING
I1 — P2, introduced validation-contract disagreement, four new kanji.
Passages: 肇 front matter `phonetic: 肁` / `tags: [jlpt-n1, grade-9, phonetic-compound]`; 胤 `tags: [jlpt-n1, grade-9, compound]`; 脩 `phonetic: 攸` / `phonetic-compound`; 脹 `phonetic: 長` / `phonetic-compound`.
Evidence: gates-r1/results.json reports `lint: 1`; lint.txt reports unknown `phonetic` keys on 肇/脩/脹 and an expected `structure-unclassified` tag prefix on all four, seven errors attributable to new files. The other three errors are missing retained reading rows for 束's つか/つか.ねる and 落's お.ち; those readings/tables were not changed by B228 and are not introduced findings.
Impact: the supplied repository lint remains red, so a blanket “all repository checks passed” or clean contract-integration claim is unsupported. Runtime rejection is NOT established: the supplied Installed.kt parses generic front matter and explicitly consumes the reading fields, not formation metadata.
Remedy: reconcile the intended article schema/formation policy with the validator, or cite an established, explicit disposition of this known validator limitation. Preserve the source-backed formation explanations; do not mechanically erase valid evidence or falsely call the characters unclassified merely to obtain a green check. I did not inspect repository policy or validator source, so whether this is an accepted non-blocking legacy-tool limitation is UNVERIFIED.
Confidence: high that the supplied check fails on these introduced fields; moderate that remediation rather than an existing documented exception is required. No P0/P1 issue found.

CONSISTENCY AND SAFETY DETAIL
• Identities and labels: the four words match JMdict 1476420, 1775640, 1404530 and 1520010. 落胤 preserves the father's high rank, rather than flattening it into any child born outside marriage. 束脩 distinguishes the historical pupil's gift from generic payment and monthly tuition. 肇国 is not 国/国家 or modern independence. 膨張's intransitive behavior agrees with the supplied entry; 拡張 is transitive in the compared sense.
• Navigation/pairs: all nine required links are present in both directions in the supplied articles, including 脹 → displayed 膨脹 → words/膨張.md → 脹. The canonical word's `kanji: [膨, 張]` is consistent with its actual headword. Its explicit alternate-spelling explanation supplies the 脹 relationship; adding 脹 to that canonical spelling's component list simply to silence lint would conflate spellings. The new 脹 warning in lint is a limitation to disposition, not a demonstrated missing article or broken link.
• Selected versus recognition-only readings: all four new cards select only their supported on reading; all new kun arrays are explicitly empty for practice. 肇's ジョウ/トウ and its kun, 胤's たね, 脩's kun and 脹's kun remain visible and clearly labelled source-only. The explanations do not use JMdict's 始める/修める/ほじし entries as proof of spellings those entries do not contain. 脩竹 is explicitly identified as on-reading evidence, not proof of ながい. This is adequate bounded coverage; adding quizzes or articles for every dictionary/name reading would expand scope without a demonstrated need.
• Meaning options: the 48 declared kanji exclusion pairs and 36 word pairs are consistent with conservative overlap protection. Kanji raw meaning output covers both direction flags and target/reverse pairs; sampled word output explicitly shows JpToEn and EnToJp, with pair order changed. Do not equate every excluded pair with synonymy: 国 versus 肇国, 入学 versus 束脩 and 嗣子 versus 落胤 are related or contrastive, not interchangeable translations. The broad exclusions are not themselves a defect. The full-pool target word labels I inspected did not introduce an evidently equivalent wrong choice.
• Reading options: the supplied pool-boundary summary and actual installed-order rows agree on the four selected on prompts. The installed control uses the actual parent/candidate ordered inputs and checks that the candidate is the sorted parent plus exactly the four declared ReadingCards. Available full/reversed/starter/N1 draws for these targets show zero attested wrong choices. Single-card and many two-card trials, and all four targets' kun trials, are unavailable/null; those are not successful quiz passes. The receipt reports 32,640 unavailable draws overall. Its 竜/りん collisions occur on BOTH public parent and candidate and are pre-existing, outside these thirteen article scopes; they must not be presented as a B228 regression or concealed in an “everything clean” claim.
• Typing: both supplied 41-case outputs were read. New target spellings grade Exact; their kana grade KanaOnly; homophones and distinct words grade Wrong in the checked cases. 束修 and 膨脹 are genuine dictionary alternate spellings but grade Wrong against explicitly requested 束脩/膨張 targets; both articles and parsed hints disclose the required spelling. This is not evidence that those alternatives are linguistically invalid. Removing declarations changes hints in 28 cases and changes no grades; therefore hints are disambiguating instructions, not proof that the grader accepts variants. Reverse typed cases for retained comparator words were also present and remained Wrong. No UI/handset execution was done by me.
• Source/manifest integration: snapshot/declarations consistently bind the candidate, thirteen article hashes, four memberships and the support identities. Receipts bind the same candidate manifest hash 03c13dbc5acc4b5332abb05448f2c8d95a20ec5b2f720ae5ecd25b84bd498207 and Android revision fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. Stroke evidence counts match 14/9/11/12. These are supplied receipts, not hashes or stroke geometry I recomputed. Other supplied gate exit codes are zero; I did not execute those checks. Full raw manifest, source-index files and signing verification were not independently inspected.

SCOPED COVERAGE / OPTIONAL SUGGESTIONS
One selected, sourced compound per rare new kanji is proportionate here. Historical/formal register, raw nonselected readings, lookalikes, alternate spellings and exact typing boundaries are explained. 脹's common modern spelling issue is handled through one shared 膨張 article rather than duplicating a word. New support on 国/張/束/膨/落 is additive and locally consistent. No requirement was found to author all family-index candidates such as 肇歳, 皇胤, 脩竹 or 腫脹. No optional content expansion is recommended for acceptance.
The metadata-delta scanner's extra runs are not all missing lexical citations: 字通 is a cited dictionary title, 落とし is part of the discussed larger expression, and 修理/干し肉/長い are comparison or explanatory uses. I did not promote scanner output into unsupported authoring defects. Likewise I did not require fixing inherited retained lint/citation gaps outside changed passages.

EXACT READ COVERAGE AND LIMITS
I first read shared-read-list.json, then all eleven listed files fully and in its stated order: 01-snapshot.json; 02-articles-01.txt through -05.txt; 03-retained.diff; 04-declarations.json; both 05-relevant-families XML files; 06-publisher-evidence.json. Thus all eight new articles were inspected in full. Retained snapshots were read, but judgment was restricted to the supplied diff/direct interactions.
Additional files fully read: blind/family-index.json; blind/07-strokes.json; literal-installed/receipt.json and Installed.kt; b228-r1-pool-boundary.json, b228-r1-type-boundary.json, b228-r1-metadata-delta.json, b228-r1-source-check.json; both type-r1 TSVs (41 cases plus summary each); gates-r1/results.json and lint.txt (EOF); words/reading-r1/stdout.tsv (all 17 lines); kanji/meaning-r1/stdout.tsv (all 393 lines, through the result row).
Intentionally sampled TSV line ranges, inclusive, counting actual returned complete lines and not truncated tails:
— literal-installed/stdout.tsv: 1–30 and 500–698.
— kanji/reading-r1/stdout.tsv: 1–75.
— words/meaning-r1/stdout.tsv: 1–171, 433–467, 521–528, 553–556, 561–591, and 593 through EOF (the result row). I did not inspect omitted ranges; oversized reads truncated and those tails are not claimed as reviewed. Rows 525–528/553–556/569–576 include each new word's full-pool output in both directions/order flags.
Also independently fetched the linked Kotobank 胤 page https://kotobank.jp/word/%E8%83%A4-437098: it does contain both Digital Daijisen and Jitsū, so absence of a captured Daijisen heading for 胤 in the source-check summary is NOT evidence that its article's source label is wrong. Other publisher detail was reviewed as supplied evidence rather than independently refetched. The remaining full family files, raw manifest/source indexes and raw stroke geometry were not read.
All my work was read-only using direct file views and that one dictionary fetch. No Git, primary checkout, commands, edits, other reviewers, agents, tests, builds, publication or handset trials. No permission denial occurred. This report is the complete original report, sent once; it is not final project acceptance.