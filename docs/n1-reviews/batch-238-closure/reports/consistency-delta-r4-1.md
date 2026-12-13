Snapshot: 0fd8178ab3f4903f843f7ad8f78c5eb2c6ee7d3c
Model: GPT-6.1 Sol (gpt-6.1-sol).

B238 R4 independent read-only delta recheck, consistency/quiz-safety and scoped coverage. Prior reviewed revision: d1a4767a8cb91308aa8c3de32746fa8db4d2a09b. Base: 314cc2cd46f49b45232bf99576754ff68a822d41. Recorded tree: 9adb20264770d5376470892e899cfd0a7b6a4eff; manifest SHA-256: c88447ddd9074c64a702ef67885668d124c4c26887c7ec6ae9e0360923ba64d7; contentVersion: 59ed5d0ffecb62da. One tool per response throughout. No edits, Git, commands, tests, other agents, other reviewers' reports, or publication.

## Verdicts

| Path | Consistency / quiz-safety | Scoped coverage |
|---|---|---|
| kanji/黎.md | CLEAN | CLEAN |
| kanji/黛.md | CLEAN | CLEAN |
| words/黎明.md | CLEAN | CLEAN |
| words/翠黛.md | CLEAN | CLEAN |
| kanji/明.md | CLEAN | CLEAN |
| kanji/翠.md | CLEAN | CLEAN |

No new actionable article finding. These verdicts cover the assigned article scopes and R2→R4 changes, not exhaustive quiz behavior, every source claim, or final-project acceptance. Complete manifest reconstruction remains UNVERIFIED; the bounded output-comparison claim is supported by supplied evidence, not execution by me.

## Changed-passage checks

**kanji/黎.md:27:** The new description distinguishes the full sound component (禾 left, 勿 right) from its shortened right-hand form within 黎. The corrected ledger no longer claims both publishers render the component only as images. The packet's Kanjipedia clause explicitly contains text 𥝢 and names the image as its abbreviated form; the same capture hash a306039c… appears in the article-source binding and delta-source record. I independently viewed the supplied enlarged Kanjipedia image: it is consistent with 勹 plus one inner stroke. I also viewed the enlarged 字通 image: its left/right structure is consistent with 禾 and 勿. The article does not print the supplementary-plane component, so the new prose does not itself introduce the stated rare-glyph code point into article content. I did not independently inspect Android's covered set or execute RareHanTest. The new specificity is coherent with the corrected source limit, and the writer's image identification remains correctly labelled visual interpretation rather than extracted text. Confidence: high for consistency of the changed prose with the inspected packet and images; not an independent palaeographic determination.

**kanji/黛.md:24:** The added gloss attaches unambiguously to 青黛, not 粉黛 or 翠黛. “Blue eyebrow ink” is supported by the recorded Digital Daijisen 青いまゆずみ and the complete JMdict 2631380 eyebrow-makeup sense. The cited sources were already on the Metadata line; no invented source ID or new word-card identity is introduced. The JMdict sense remains obsolete in the evidence and rejection rationale; a publisher-supported historical example inside Meaning and origin does not promote it to an active support card or selected quiz reading. Confidence: high.

**words/黎明.md:15:** Added よあけ and あけがた match complete entries 1537150 and 1532300 and the existing synonym section. They do not change 黎明's declared れいめい, its historical りめい note, either taught sense, or typing alternatives. Existing relative links in the synonym section remain directed to the intended cards. Confidence: high.

**words/翠黛.md:35–37:** “Literary works” correctly encompasses the quoted anthology and 秋山図. “Poetry anthology” is supported by the new Digital Daijisen 新撰朗詠集 binding: 平安後期の詩歌集 and a collection of 和歌・漢詩 for recitation. The Dictionary link names exactly 新撰朗詠集; its Unicode URL and the ledger's percent-encoded URL identify the same target. The heading, source section, subentry and raw response hash d56142be… agree across 06-publisher-evidence, revision-sources, the progress-ledger delta and source-check. The source check inserts this citation at index 2 and shifts the older entries without changing their identities or order; the enumerated comparison fields are consistent with that insertion. citationsWithoutCapturedHeading is empty, and links.json records HTTP 200 for the new URL. The latter is supplied reachability evidence, not my own live-page fetch. The anthology label is now grounded; it does not claim contemporary frequency or change the selected mountain-color sense. “Earliest example” remains attributed to the Seisenban entry, not an exhaustive claim about all surviving literature. Confidence: high for the added label/link/binding consistency.

**kanji/翠.md:26:** Naming 翠玉 and 翠黛 replaces a now-incomplete reference to “the gemstone name.” It agrees with the linked スイ row and both compound readings. It does not reclassify 翠黛 as a gemstone, transfer 卒's modern ソツ reading to 翠, or change the retained quiz fields. The progress ledger adds this exact reused passage and updates its related reasons consistently. Confidence: high.

**kanji/明.md:** The supplied R4 text, blob ID and normalized/raw article hash match R2, and the article delta contains no 明 hunk. Its required 黎明 reciprocal links/source ID remain intact. The verdict still excludes unrelated inherited reading-table and metadata gaps.

All four required kanji–word pairs remain present in the articles themselves: 黎–黎明, 明–黎明, 翠–翠黛 and 黛–翠黛. Identities, labels, titles, readings, exclusions and visual distractors are unchanged. Selected レイ/タイ versus source-only リ/くろ.い and recognition-only まゆずみ remain clearly distinguished. No delta requires additional support cards or changes the reasonable R2 coverage disposition of rejected candidates. The four new articles still declare exclusions; the 24 kanji and 20 word exclusion edges are unchanged. Semantic overlap is not promoted to lexical or typed-answer equivalence.

## Quiz/typing comparison and integration

The comparison supplies identical SHA-256 values at R2 and R4 for all four selector stdout files, the Type stdout, and the complete literal installed reading TSV. It also explicitly reports 27 shared typing cases, no changed grades or hints, no front-matter delta, and complete literal TSV identity. The allowed-field record permits only revision/manifest identity, prose-containing input hashes, the revised quoted metadata context, the B238 ledger hash and the new source citation/index shifts. None of its listed field changes represents a reading, meaning label, distractor, exclusion, hint, grade or selector-result change.

I read the R4 Type installed stdout fully: all 27 cases and the 5,949-word summary agree with the R2 output previously inspected. Exact spellings remain Exact, the declared kana readings remain KanaOnly, and りめい/related words remain Wrong as before. This confirms visible row agreement, not my own raw-byte hash comparison. The R4 literal receipt binds the same 2,185-card parent input and a new 2,187-card candidate input hash a7c29788… to the R4 manifest, while retaining the same Android/core/driver and stdout hash. A changed input hash is expected because the input includes article prose, even with unchanged quiz fields.

Accordingly, **“no exercised quiz or typing output changed between R2 and R4” is supported**. “No possible quiz or typing behavior changed” would be too broad: arbitrary seeds, pools, devices, rendering, IME and native screens remain outside this evidence. Byte identity also does not turn a failed/unavailable R2 case into a passing case. The unchanged literal receipt still has 426 arms and 18,816 unavailable draws, inherited 竜 and 霊 collision counts, and the two-option 竜 collision arms. The R2 boundary about 黎's name reading れ outside the installed protected map remains; this delta does not resolve it or demonstrate a new collision. The originally unsampled R2 word-meaning rows remain unsampled rather than cleared by me.

The supplied R4 pair summary reports unchanged counts: required 2,443, frozen 810 all active, union 2,443, 3,249 article blobs, no required/frozen absence or failed direction, and three nonadjacent reading leads. The version and record hash change with the snapshot/ledger, not the pair counts. The complete supplied delta file shows the article changes and the relevant progress-ledger edits; those edits agree with the revised blind packet. However, **that file does not contain a manifest.json hunk**, although revision-comparison lists manifest.json among changed paths. Therefore I cannot independently characterize the exact manifest delta from that file. Snapshot hashes and receipts provide coherent supplied binding evidence, but I did not directly read or reconstruct the full manifest, entire progress ledger, or unchanged source-selection bodies.

## Raw gates and evidence limits

The lean lint still fails: raw lint.txt has 13 errors and five warnings; results.json reports lint=1, not an all-green gate. The unchanged front matter, retained diff, documented schema excerpts and prior R2 evidence continue to support the stale-checker/pre-existing dispositions. No new content repair is warranted by these unchanged errors. The metadata scanner still reports 17 whole-run leads despite its process exit zero; metadata-context still discloses strict assertion exit 1. Fifteen are inherited 明 leads and the two 字通 leads name the cited work. No new unresolved whole-run lead is recorded. Contextual reconciliation is not a passing strict assertion.

A new evidence-quality limit is visible in **b238-r4-checks.log**: repeated Add-Content file-in-use errors prevented the runner from appending its detailed records. The log contains exit banners, including gates exit 1, but is not a complete successful logging transcript. This is a supplied-artifact logging failure, not denial of my file access, a quiz regression, or grounds to claim all checks failed. Separate raw gate files and comparison receipts remain readable and were inspected. The log alone does not independently substantiate the suite/package/render/rare success claims behind its exit-zero banners.

## Optional suggestions

No optional article change is needed. Two optional evidence-handoff improvements: preserve/disclose the checks.log append failures rather than presenting it as a complete transcript; and correct the final “r2→r3” wording in the comparison/allowed limits to “R2→R4,” whose stages are actually listed. If claiming full manifest-delta review, supply the missing manifest diff or a directly inspectable manifest record. These are evidence-clarity suggestions, not actionable defects in the six article scopes, and I made no changes.

## Exact reads and limits

All paths below are relative to F = <writer-files>. Each textual file was read fully (1–EOF, no truncated or sampled ranges in this recheck):

- b238-0fd8178ab3f4-blind\shared-read-list.json, then its ten files in exact order: 01-snapshot.json; 02-articles-01.txt; 02-articles-02.txt; 02-articles-03.txt; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml; 06-publisher-evidence.json; 08-article-delta.diff; 09-revision-bindings.json.
- b238-0fd8178ab3f4-delta-evidence\revision-sources.json and r2-r4.diff.
- b238-r4-revision-comparison.json and b238-r4-revision-allowed.json.
- b238-r4-checks.log; b238-0fd8178ab3f4-gates-r4\results.json, lint.txt, meta_scan.txt and quiz_safety.txt; b238-r4-pairs-summary.txt; b238-r4-source-check.json; b238-r4-metadata-context.json; b238-l1-lint-disposition-r4.json; b238-0fd8178ab3f4-links.json.
- Supplementary: b238-0fd8178ab3f4-type-r4\installed-stdout.tsv (all 27 cases plus summary), and b238-0fd8178ab3f4-literal-installed\receipt.json.

Images actually viewed: b238-research\glyph-images\kp-3483-big.png and jt-119eb7-big.png, the writer's enlarged images. I did not view their original image files or recompute any image/source/artifact hashes. No live pages were fetched. No R4 selector TSVs or full literal TSV were newly sampled; their equality is supplied comparison evidence plus the retained R2 review, not a new row-by-row audit. I did not read other reviewers' reports, Android implementation, raw runtime inputs, all claimant bodies, a native device session or the entire manifest/progress/source artifacts. Every execution result cited here is supplied evidence. My own checks were direct packet reading, internal cross-comparison of passages/identities/bindings, visible Type-row comparison with the prior review, and inspection of the two supplied images.