B223 delta re-review: CLEAN within the assigned consistency/quiz-safety and scoped-coverage facets. The original P2 is RESOLVED for this content candidate; the inherited Android defect is not fixed. No new actionable findings.

Reviewed candidate: d2421c059cdd446b60b10824903adb032975384c; verified sole parent: 005a03536c425a2603edc32d7209a152f1af3c51. Model performing this review: GPT-6.1 Sol (gpt-6.1-sol). This is a read-only review, not publication or device acceptance.

| Repository-relative path | Assigned facet: consistency / quiz safety | Scoped coverage |
|---|---|---|
| kanji/磯.md | CLEAN | CLEAN |
| kanji/祐.md | CLEAN | CLEAN |
| kanji/禄.md | CLEAN | CLEAN |
| kanji/秦.md | CLEAN | CLEAN |
| words/磯.md | CLEAN | CLEAN |
| words/貫禄.md | CLEAN | CLEAN |
| words/先秦.md | CLEAN | CLEAN |
| kanji/先.md | CLEAN | CLEAN |
| kanji/貫.md | CLEAN | CLEAN |
| words/天佑.md | CLEAN | CLEAN |
| docs/n1-sources/batch-223-progress.json | CLEAN | CLEAN |

For retained articles, these verdicts cover changed passages and their direct interactions, not a new whole-article or whole-backlog certification. The ledger verdict covers this batch’s declarations, integration and honest evidence boundaries; its inherited delivery totals are not independently recounted here.

Original finding reconciliation

RESOLVED — former P2 at words/秦.md:3. The previous new donor しん could be marked wrong for retained 心 / 神 / 親 in two-card pools. In the revised immutable tree and manifest, words/秦.md is absent and words/先秦.md declares せんしん (lines 2–8). kanji/秦.md:33 explicitly limits standalone 秦 / しん to recognition, not a practice word, and practices シン through 先秦. kanji/先.md:27 supplies the reciprocal セン link; its added metadata cites JMdict 2249220. Therefore the problematic new whole-word donor has actually been removed, rather than merely hidden with quiz_exclusions. Confidence: high.

The pinned Android ReadingOptions implementation still protects only target.reading, draws other cards’ primary readings and ignores word quiz_exclusions (core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt:258–269). I freshly read its mutation logic as well (236–247): there is no prefix-stripping transformation that turns the replacement donor せんしん into しん. The current recorded 20-current-words.tsv retains the 芯 baseline witnesses for 心, 神 and 親, each 128/128 seeds, but no B223 word now supplies that reading. This closure is content mitigation, not an assertion that the app’s alternative-reading defect disappeared. No remaining severity is assigned against B223 for the removed witness.

Fresh delta checks and consequences

• New reading donor in both directions: I independently hashed and scanned the full pinned JMdict gzip (b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417), traversing all 219,335 entries. Normalizing katakana to hiragana, the three new whole-word donor keys reproduce all 11 matched family IDs in 09-reverse-word-screen.json and no retained written-form hit. I read the complete せんしん families for 先進 (1387930), 専心 (1389800), 潜心 / 潛心 (1568830), 線審 (1646180), 先秦 (2249220), and 撰進 / 選進 (2854516). None of those other spellings is a retained word-card identity in this candidate. 先秦 itself has only せんしん in the pin, with one historical-term sense and no spelling/reading restriction or frequency tag. Thus the new donor does not reproduce the old wrong-alternative witness, and incoming generated/corpus choices are not second attested readings of 先秦 in this source.

• Actual incoming/outgoing labels: the revised recorded reading witnesses show 先秦’s せんしん alongside せんじん, ぜんしん, せんっしん and, in full pools, せんたん. These are not additional readings of 先秦. The reverse reading audit shows its donor reachable for お先に, 先祖, 先端 and 祖先 (gate-word_quiz.txt:459–462); their retained primary readings and senses are distinct. I freshly inspected those retained headers plus 先 and 西晋. A shared セン or シン constituent is not a shared whole-word reading.

• Meaning: I inspected the new target’s complete scored tier (33 historical-context candidates), its reverse-target list, actual JpToEn / EnToJp labels, and paired partial-pool rows for all four declarations: 西晋, 皇帝, 丞相 and 時代. “Pre-Qin period of China” is distinguishable from the visible dynasty, office-holder and other historical-period labels. The additional 時代 guard avoids the broad era/period overlap. The rows exercise both target orientations and both directions; retained neighbours need not duplicate the declaration because the installed meaning-selector rule is symmetric. Recorded finite output summaries are supporting evidence, not exhaustive random-pool proof.

• Type: I read all 47 installed cases and all 47 declaration-removal controls. 先秦 is Exact; せんしん is KanaOnly; 秦, しん, はたしん, 先進, 西晋, 皇帝, 丞相, 時代 and 先 are Wrong for the explicit “pre-Qin period of China” target. The reverse retained-target cases also reject 先秦 appropriately. A different homophone such as 先進 is not an alternative spelling of the historical period, so its rejection does not need a spelling hint. Removing target declarations leaves the grades unchanged: exclusions are not being credited with fixing Type. 天佑 retains “Use the spelling with 佑.”, so rejecting 天祐 there remains requested-form grading, not denial of its dictionary attestation.

• Cross-card coverage: the four practice allocations remain 磯 kun いそ, 祐 on ユウ, 禄 on ロク, 秦 on シン. Source-only readings remain visible but unpracticed. 先秦 correctly decomposes as 先 セン + 秦 シン; it is a period, not the Qin state. The new reciprocal link does not change 先’s inherited N5 level, readings or quiz declarations. 祐’s documented 天祐 spelling still routes through the existing 天佑 article without silently creating a 天祐 Type identity. 貫 / 貫禄 links and whole-word semantics remain consistent.

• Publisher context: freshly fetched https://kotobank.jp/word/%E5%85%88%E7%A7%A6-550267 and directly read its Digital Daijisen, Seisenban Nihon Kokugo Daijiten and Jitsū headings. They support せんしん, the pre-221 BCE endpoint and the article’s carefully attributed difference over the beginning of the period. I did not treat a matching URL alone as heading verification. No fresh exact-heading verification of the separate 秦-81291 page is claimed in this delta pass.

Integration and ledger

I verified the packet inventory SHA256 102d54f6507f174dd1ae01fd1bdcd2d2a24d2e94efcddbfc57eb218997814224 and all 68 listed file hashes. The manifest hash is af2251306147cc8d19083d7ac6233f760069d2df4bc8601928969c4d28ee3430, contentVersion 47b789f4fae651fd. All ten packet article texts match the immutable candidate. All ten article bindings match the manifest using the repository’s LF-normalized text-hash convention; kanji/先.md’s Git blob uses inherited CRLF, and tools/build_manifest.py:18–19 explicitly normalizes it. This is not a hash defect. All 78 local article links resolve in the immutable tree.

The ledger has four primary plus four supplementary mappings, including 先 → words/先秦.md, the correct selected JMdict family 2249220, and the unchanged source-index hash 0d517145b92c19ea4a17ba5aa9ca12c18f408001fdc01f0f7bb1a99659bbe1dd. Source rows remain 765 / 769 / 772 / 779; 禎 at 775 remains explicitly deferred. Draft counts correctly say four new kanji, three new words, one changed retained word, two changed retained kanji, four stroke files. runtimePublished is false; published and reviewClosed are empty; the four additions receive no delivered credit. The retained 1131 / frozen 1228 accounting is identified as inherited, not proved by this review.

Crucially, 24-ledger-limits.json and the candidate ledger expressly say the public-parent preselection/proposal trials used r1 with standalone 秦 and were NOT rerun for 先秦. I do not use evidence 18 to certify r2. The current installed selector/Type/sparse evidence and my fresh full-dictionary donor screen support the revised content independently of that stale proposal screen.

Provenance, accepted measurements and limits

Fresh full mandatory rereads: shared-read-list.json and every named file: 00-readme.txt, 01-snapshot.json, both 02-articles files, 03-retained.diff, all 786 lines of 04-declarations.json through its closing brace, 05-selected-families.xml, 23-citation-declarations.json, 24-ledger-limits.json and all 341 lines of 17-since-initial-review.diff. Additional fresh reads included the reverse-word screen, family lookup, family-packets-03.txt, complete Type TSVs, current sparse words and its binding, reading witnesses/bindings, exposure audit, relevant gate/native meaning rows, reciprocity and metadata summaries, immutable candidate/manifest/ledger, the pinned Android reading implementation and full pinned dictionary scan described above. I did not reread every optional raw-output slice or every unchanged complete family from the first review.

Images actually viewed in the NEW render directory: mobile-06.png (complete 先秦 article), mobile-04-table-00.png (秦 recognition/practice distinction), mobile-00-table-00.png (先 reciprocal row). These are local Python-Markdown renders, not Android or phone captures.

Accepted as recorded, not independently rerun: finite JVM selector and sparse trials, all 47 Type case grades and their controls, canonical validator’s zero errors, reciprocity scanner and broader render/gate results. The legacy lint exit is 1, not a claim that every lint passed; the earlier review distinguished its old structural assumptions from the current contract. No builds, application imports, JVM tests, Android/device/font checks or arbitrary-pool exhaustive trials were run by me.

Optional/follow-up, not a B223 blocker: retain the inherited alternative-reading app limitation as a separate app concern. Rerunning the r1 preselection proposal is optional if a current preselection receipt is desired; it must not be relabelled as already done. No other optional change is requested. No files were edited and nothing was published; no permission denial occurred.