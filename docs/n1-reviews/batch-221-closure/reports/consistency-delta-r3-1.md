B221 r3 read-only consistency/quiz-safety and scoped-coverage re-review

Candidate 57917d87b9f66f9daca8555d5c309eb2fed81c4f; sole parent 69ee4e1e514ab7d26cf12b79098e50eb833f67d4; compared with r2 candidate 1b8fde7dcd4dd993b9a00fd8af2a207ed92524d1.

Outcome: no new assigned-facet defect found. C1 remains RESOLVED. C2 is PARTIALLY RESOLVED: the source limitation is now explicitly disclosed and consistent with the fresh publisher evidence, but disclosure alone does not supply the specifically required Digital Daijisen entry or authorize a substitute. Its scoped-coverage verdict remains UNVERIFIED pending an owner-authorized exception or a precise applicable Daijisen entry. I would recommend accepting the accurately attributed Seisen source as an exception, but cannot grant that exception as reviewer.

C2 assessment, evidence and consequence

Location: words/瑶池.md:32 and docs/n1-sources/batch-221-progress.json:1337. These now consistently state that no heading is available under either spelling on Kotobank/Weblio, while retaining the actual Seisenban Nihon Kokugo Daijiten 瑤池 citation. The article does not falsely describe the Seisen entry as Daijisen, and the ledger does not claim that Daijisen was cited. The revised date is 2026-12-09.

Fresh independent publisher checks:
• https://kotobank.jp/word/瑤池-2090990 returns the 精選版 日本国語大辞典 article headed よう‐ちエウ‥【瑤池】, supporting the Kunlun/immortals/King Mu/Queen Mother context. https://kotobank.jp/word/瑤池 redirects to that same entry, not a Daijisen section.
• https://kotobank.jp/word/瑶池 returned HTTP 404. This was an ordinary missing resource, not a permission denial.
• The retrieved https://www.weblio.jp/content/瑶池 page identifies the content as Wikipedia and lists only Wikipedia in its dictionary shortcut. The alternate https://www.weblio.jp/content/瑤池 likewise identifies Wikipedia, displays 瑶池 as its content heading and lists only the WKPJA section. Neither retrieved headword page supplied a Digital Daijisen article.
• I also fetched the Kotobank search URL for 瑶池. It returned an instruction to press the search button rather than executed search results. Therefore I DO NOT claim an independently completed negative Kotobank search, or accept “search lists no article” as independently established. I did not repeat the writer's 西王母 section investigation; it is not needed to validate the cited Seisen source or to decide the literal contract question.

These observations reasonably support a dated, platform-bounded absence disclosure. They do not prove absence from every edition or indexing route of Digital Daijisen. Optional precision improvement: “No Digital Daijisen heading was found for either spelling on Kotobank or Weblio (checked 2026-12-09)” states the observational limit more exactly than “has no heading.” I do not make that wording preference a new blocker.

I freshly retrieved the actual issue-comment body with gh api repos/stop-cran/learning-japanese/issues/comments/7058679348. Point 4 does say “a Dictionary line with the JMdict entry and senses and the Digital Daijisen entry,” with no stated fallback. Consequently the disclosure is an improvement in provenance transparency, not evidence that the specified source requirement has been met. Existing omission precedents, even if verified, would establish practice rather than owner authorization to amend this requirement. I did not inspect the claimed 550/335 statistics or other CLEAN review reports, and do not rely on them. I also did not open writer rationale or other reviews.

Action needed for C2: record an owner-authorized Seisen substitution/exception, or provide a precise genuine Daijisen entry if one is located. Do not invent a heading or replace correct attribution with an incorrect one. Severity: acceptance/coverage decision only, not a medium quiz-safety or lexical-content defect. Confidence: high in the current attribution and explicit contract gap; the bounded negative lookup cannot certify universal dictionary absence. Partial resolution refers to the newly disclosed limit; the literal acceptance gap itself remains unresolved.

Changed-line and ledger regression checks

The complete immutable diff since r2 matches 17-since-r2-review.diff after normal Git pathname/newline display normalization. Outside manifest.json there are exactly two changed paths: the Dictionary-line sentence in words/瑶池.md and the matching limit at ledger line 1337. The word's frontmatter is byte-identical; deleting exactly the new ASCII sentence yields the prior article bytes. No label, reading, typing cue/alternative, exclusions, practice allocation, example, dictionary sense number or constituent-kanji declaration changed. Thus the unchanged C1 guard and all r2 direct-interaction conclusions remain applicable.

All 87 relative links across the eleven candidate articles freshly resolve to candidate manifest entries. All eight required reciprocal pairs remain present. The changed article still links 瑶 and 池 and preserves its internal 池/仙人/神話 links; the added English sentence introduces no new unlinked written Japanese word or new URL. The existing external Seisen link resolves to the exact relevant publisher heading as checked above. Neither changed file introduces a new non-ASCII character; neither contains supplementary-plane, private-use, surrogate or format-control characters. 瑤 (U+7464), 瑶 (U+7476) and 池 (U+6C60) are the existing intentional spellings, not newly substituted lookalikes. No new rare-code-point or missing-word-link regression is established.

Freshly viewed adjacent b221-57917d87b9f6-render/mobile-10.png and matched its hash to 11-render-index.json. It visibly includes the Seisen link and the complete new dated disclosure, with no observed clipping or replacement-glyph defect. This is the supplied Python-Markdown browser layout, not Android or handset font acceptance. No other r3 images were viewed.

Per-path verdicts

Full repository-relative paths identify immutable candidate files. Every row was freshly reread in the rebuilt common article packet and independently checked against candidate/snapshot/manifest hashes. “Carried” denotes prior detailed lexical/quiz/source conclusions on byte-identical material, not a claim that every publisher page, family or device scenario was rerun in r3.

| Full repository-relative path | Assigned facet | Scoped coverage | Fresh versus carried |
|---|---|---|---|
| kanji/瑞.md | CLEAN | CLEAN | Fresh article/common declarations/hash/link check; unchanged detailed source/quiz conclusions carried |
| kanji/瑳.md | CLEAN | CLEAN | Fresh article/common declarations/hash/link check; unchanged detailed source/quiz conclusions carried |
| kanji/瑶.md | CLEAN | CLEAN | Fresh article/瑶池 interaction/hash/link check; unchanged reading/source conclusions carried |
| words/瑞宝章.md | CLEAN | CLEAN | Fresh article/hash/link check; unchanged source and quiz conclusions carried |
| words/瑞々しい.md | CLEAN | CLEAN | Fresh article/hash/link check; unchanged source and quiz conclusions carried |
| words/切瑳.md | CLEAN | CLEAN | Fresh article/hash check; C1 guard byte-identical to r2, detailed six-pair/reverse analysis carried |
| words/瑶池.md | CLEAN | UNVERIFIED | Changed line/source attribution, bounded publisher lookups, ledger consistency, Unicode/links/manifest and mobile render freshly checked; literal Daijisen requirement still needs exception or entry |
| kanji/切.md | CLEAN | CLEAN | Fresh retained changed-passage/diff/hash/link check; prior direct-interaction conclusions carried |
| kanji/宝.md | CLEAN | CLEAN | Fresh retained changed-passage/diff/hash/link check; prior direct-interaction conclusions carried |
| kanji/池.md | CLEAN | CLEAN | Fresh retained passage/瑶池 interaction/diff/hash/link check; prior practice conclusions carried |
| kanji/章.md | CLEAN | CLEAN | Fresh retained changed-passage/diff/hash/link check; prior direct-interaction conclusions carried |

Integrity and evidence boundaries

Read current inventory.json in full, 00-readme.txt, shared-read-list.json and all nine listed common files in full, including both cumulative and r2 deltas. 04 was read in exact nonoverlapping ranges 1-200, 201-400, 401-604. Actual article reads returned complete 238/254-line extents. Rehashed all 74 inventory entries: zero mismatch. Inventory SHA-256 matches 5516949b4ffb914cccd8ff9e628ec67730c8b899fedca4e4ba7f0db346c31f57. Fresh Git identity gives signature status G, expected sole parent and tree ff8b6af576ef25a2320d5cc0e412f93909eb9747. All eleven article blobs match snapshot and manifest; ten are byte-identical to r2. Manifest SHA-256 is 42e31bb46da31f393564a3d4ea4048915fcd5b7b1b8078182dba638b4544125c, contentVersion 48cd8020b3cb5579. Only manifest top-level files/contentVersion changed; within files the sole changed hash is words/瑶池.md. New article hash efe8ccb77badc9d9b45e4e86b207d0ae38c026e06fa0bddcda5e17c696232dc3. Ledger JSON parses and its final limit matches the article's source disclosure.

Freshly inspected current meaning/reading binding records, render index, gate summary, canonical-validator receipt and local archive receipt. Combined stdout hashes for all four native-result families match their current bindings, and all meaning/reading text slices are byte-identical to r2. Their bindings name r3; unchanged quiz input hash agrees with the prose-only delta. These are writer-recorded finite native JVM/port trials, not independently rerun native execution. Reported summary totals remain: word meaning 44 guarded pairs/48 prompts with zero installed violations; word reading 1,024 trials/zero hits; kanji meaning 42 pairs/zero violations; kanji reading 1,600 trials/zero hits. This supports carrying C1 closure, not exhaustive linguistic or arbitrary-pool safety. Canonical-validator receipt says 0 errors; legacy lint still exits 1. Archive receipt reports 11,526 runtime hashes and is candidate-manifest-bound; I did not rerun packaging or validate a device import. I make no fresh test-suite-pass claim in this delta review.

No edits, publication, builds, tests, agents, concurrency or background operations. No permission denials occurred. Independent actions were serial read-only retrieval, immutable Git inspection, hashing/parsing and the one image view. Prior sparse/name-only/inherited-collision limitations and the remaining 101 source members are unchanged; nothing here certifies completion of the whole N1 assignment.