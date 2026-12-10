# B228 review and reconciliation: 肇・胤・脩・脹

Reviewed snapshot `17c7ba3653052e4d4db4e0873a12e57cee19c1d9`, content version `017f7451335a9a96`. It integrates the reviewed draft with public `main` at `1f28e392cd8bb3b4847e9f674c5342191e0ea2d7`; the batch was selected at signed public parent `7db53a24dc9c4f243af9ab7f7a32b38c02bfcff4`. After review, integrated snapshot `e5e7766cf1132803da1eab985e16ac9992cf8e80` (content version `ea1a1a235419be81`) merges `main` at `3918041879656f71bcf192ccdc37de764cf59be9`; it supersedes the unpublished merge `15cd4fb14cbcb12cce211143e2c2af8b66d12d3b`. See [Integration with issue #82](#integration-with-issue-82). Review closure is not delivery; private draft ancestry is not published.

Practice チョウ through 肇国 (ちょうこく, founding a nation), イン through 落胤 (らくいん, a nobleman's child by a woman other than his lawful wife), シュウ through 束脩 (そくしゅう, a pupil's entrance gift) and 脹's チョウ through 膨張 (ぼうちょう, expansion), whose older spelling is 膨脹. The other frozen readings remain visible for recognition. The four support words are new, unlevelled identities, each linked in both directions to its constituents; 脹 links to 膨張 through the displayed alternate spelling.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/肇.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/胤.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/脩.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/脹.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/肇国.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/落胤.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/束脩.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/膨張.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/国.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/張.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/束.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/膨.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/落.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On revised snapshots they received their own findings, the actual diff and unchanged-file bindings. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r2i](reports/correctness-delta-r2i-1.md), [delta-r3i](reports/correctness-delta-r3i-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r2i](reports/consistency-delta-r2i-1.md), [delta-r3i](reports/consistency-delta-r3i-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r2i](reports/comprehensibility-delta-r2i-1.md), [delta-r3i](reports/comprehensibility-delta-r3i-1.md).

## Procedure exceptions

**correctness delta-r3i.** In its r3i recheck the correctness reviewer issued its reads of 02-articles-04 and 02-articles-05 as two parallel views in one response, contrary to the one-read-per-response rule, and disclosed this in its report. Both reads returned complete content, the execution record confirms the two calls and their extents, and every other read was single. The recheck is accepted because the overlap affected only read order, not what was read; the deviation is recorded rather than hidden.


## Integration with issue #82

After the r3i rechecks, `main` gained five issue #82 commits (`3dcadbb0` to `39180418`). They add the romaji article `articles/romaji-and-japanese-input.md`, its source record and a series-integration note under `docs/writing-system/`, revise seven other articles, the series style guide and the README, add a backlink line to seven words (あ, ローマ字, 五十音, 仮名遣い, 平仮名, 漢字, 片仮名) and update the manifest. Apart from the manifest, none of these paths is a B228 path. The writer merged that `main` into the reviewed snapshot as `e5e7766c`, re-rooted the membership and progress records and regenerated the manifest. An earlier merge, `15cd4fb1` with `main` at `67a8a318`, was never pushed and is superseded.

At `e5e7766c` the kanji/ and strokes/ trees equal the reviewed `17c7ba36` trees, and every reviewed B228 blob, including the four new words, is byte-exact. words/ differs from the reviewed tree only in the seven upstream words, each equal to its `39180418` blob. The reviews, render captures and Type-grading trials were therefore not repeated. Gates, unit tests, links, reciprocal pairs and the native witnesses were rerun on the merge; the word witness reports differ from r3i only in the hashes of those seven words. The [integration record](evidence/integration-r5i/record.json) and its [evidence index](evidence/integration-r5i/index.json) bind those results. The issue #82 articles and word backlinks were not reviewed in B228; their runtime hashes are verified only as preserved upstream blobs.

## Writer erratum

The limits of the [r3i Type comparison](evidence/adjudication/revision-comparison.json) say that the integrated upstream's kanji, words and strokes trees equal the selection base. That is wrong for r3i: between selection base `7db53a24` and upstream `1f28e392`, commit `e6815666` changed `words/振り仮名.md` and `words/送り仮名.md`. Both files lie outside B228's changed paths, and no B228 runtime blob differs between the two commits. The statement is correct for the [r2i comparison](evidence/adjudication/r2i-revision-comparison.json), whose upstream `ad4ae404` has the selection base's runtime trees. The archived comparison is kept byte-exact; [acceptance](acceptance.json) records the correction under `writerErrata`.

## Findings and decisions

**yin-shape-above — resolved.** The R1 note told learners to look for 幺 beside 月, but in 胤 the 幺 sits above 月 between the two outer strokes. The note now reads "a single 幺 above 月, framed by a stroke on each side", which agrees with the card's own description of the outer strokes. Both reviewers confirmed the fix at r2i and found it unchanged at r3i.

**lawful-wife — resolved.** "A woman who is not his wife" became "a woman other than his lawful wife" in both 落胤 and 胤, matching the 正妻以外 condition recorded for Kanjipedia and Daijisen. The reviewer's further option, "principal wife", is recorded separately as optional.

**chakushi-gloss — resolved.** 嫡子 is now glossed "the heir to a house, or a legitimate child", which follows JMdict 1422910's two senses instead of "a child born in marriage".

**bo-in-cho-notes — resolved.** The first Notes bullet on 張 now names 膨 for 膨張, matching the updated bullet on 膨 and the 張 reading paragraph.

**shuri-gloss — resolved.** The 脩 note now gives 修理 with its reading and meaning (しゅうり, "repair"), so the 脩/修 typing contrast does not depend on an unexplained word. JMdict 1332400 supports the reading and gloss.

**shu-comparison-ids — resolved.** The 脩 Metadata line now cites the JMdict entries for the comparison words it names: 1429750 (長い), 1979510 (干し肉) and 1332400 (修理). The remaining scanner leads (the dictionary name 字通, and 落とし inside 落とし胤) are not vocabulary and received no IDs; the strict scanner assertion still records that, as stated in the limits.

**variant-spelling-grading — resolved.** 束修 and 膨脹 are genuine dictionary spellings, but Type grades them Wrong when the card asks for 束脩 or 膨張. The word cards and their typing hints state the required spelling; removing the declarations changes 28 hints and no grade. This is the reviewed spelling-specific contract, not a claim that the variants are wrong Japanese. Accepting variants is recorded as optional separate behaviour work.

**publisher-definition-quotes — resolved.** The r2i cards quoted two complete Kanjipedia definitions (words/落胤.md:16 and words/肇国.md:35); none of the reviewers had raised them as a quotation problem. At r3 the writer replaced the 肇国 definition with an English paraphrase and cut the 落胤 definition to the seven-character clause 正妻以外の女性 with its kana reading, keeping both conditions in the card's own English. All three r3i rechecks were CLEAN, and the consistency reviewer recorded that its earlier review had missed the problem. The reviewers' own quotations of those definitions are paraphrased in the published copies of their reports, which link to the unchanged originals by hash. The four archived packet files that held either definition (the r1 and r2i article snapshots and the r2i and r3i article diffs) replace it with its SHA-256 and length; `publisherQuotesWithheld` in [acceptance](acceptance.json) lists each file and the hash of its local original.

**kanjipedia-yin-unavailable — resolved.** Kanjipedia's 胤 page returned HTTP 500 twice during R1. At r2i the correctness reviewer read it live: it supports the card's 肉 + 八 + 幺 account and the sense of carrying on the line. The mapping of 八 to the two outer strokes is the card's own reading of the shape and is listed as optional.

**choukoku-definition-live — resolved.** At r3i the correctness reviewer read Kanjipedia's 肇国 entry live and judged the new English paraphrase faithful to its first clause; the second clause is covered by "founding", and the related 建国 contrast is already taught.

**prewar-ideology-context — optional.** The reviewer suggested noting that modern readers mostly meet 肇国 in prewar and wartime state-ideology writing. The packet holds no source for this, so it was not added; the card's label (formal, old-fashioned, history writing and older texts) is not wrong.

**principal-wife-wording — optional.** "Principal wife" would describe premodern households with secondary wives more exactly than "lawful wife". The current wording is accurate and matches 正妻以外, so it stays.

**common-words-label — optional.** 国, 束 and 落 list the rare words 肇国, 束脩 and 落胤 under the existing "Common words" heading. That heading is repository practice for linked words, not a frequency claim, and renaming it is outside this batch.

**daijisen-low-rank-mother — optional.** Digital Daijisen adds that the mother was of low rank. The card's two conditions (a high-ranking father; a mother other than his lawful wife) are enough for this word, so nothing was added.

**yin-eight-shape-mapping — optional.** Shinjigen names 肉, 八 and 幺 without positions; the card's statement that 八 corresponds to the two outer strokes is its own reasonable reading of the shape.

**legacy-checker-update — optional.** The frozen hand-off linter does not know the documented optional phonetic field and forces pending rows to structure-unclassified. Updating that tool is separate work; B228 discloses its failing exit instead of deleting supported classifications.

**lint-formation-metadata — withdrawn.** The consistency reviewer withdrew I1 at r2i and reaffirmed that at r3i. docs/content-format.md:100-112 allows compound and phonetic-compound tags and an optional verified phonetic, and reserves structure-unclassified for characters whose classification is not established. Seven of the linter's ten errors come from the older tool's narrower schema; the repository validator reports no errors. The linter still exits 1, and that is disclosed.

**cho-canonical-warning — withdrawn.** The linter warns that 脹 is not among 膨張's components. 膨張 is the canonical spelling and its kanji are 膨 and 張; 脹 links to it through the displayed alternate spelling 膨脹, and 膨張 links back to 脹. Adding 脹 to the canonical components would mix two spellings, so the warning is withdrawn as a content defect.

**inherited-reading-rows — pre-existing.** The linter's other three errors are missing table rows for 束 つか and つか.ねる and for 落 お.ち. Those readings and tables predate B228 and lie outside its changed passages, so they are not repaired here only to quiet the linter.

**inherited-citation-gaps — pre-existing.** Some retained 張 and 束 vocabulary lines lack dictionary IDs. They predate B228 and are outside its changed passages.

**ryu-rin-collisions — pre-existing.** Every collision in the literal parent/candidate trial involves the inherited 竜 reading りん, on the published parent and on the candidate alike; no B228 member supplies リン. N1 sample counts falling from 15 to 10 are a sampling effect, not a fix.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r3i-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike; no B228 member supplies リン. Its 32,640 unavailable draws are not passes.

The [restricted pools](evidence/adjudication/r3i-pool-boundary.json) and [Type comparison](evidence/adjudication/revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. The dictionary alternatives 束修 and 膨脹 grade Wrong against the requested 束脩 and 膨張; their hints name the distinction but do not change grading. These are JVM results, not native UI, font, scheduler, or handset acceptance.

The [historical classification](evidence/adjudication/r3i-historical-classification.json) and [citation delta](evidence/adjudication/r3i-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (10 errors, 16 warnings): seven errors reject the documented optional `phonetic` field or classification tags that the current [content format](../../content-format.md) permits, and three are inherited 束/落 reading rows outside the changed passages. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local 532-test result nor the 2,362 required reciprocal pairs constitutes overall N1 completion or public delivery.
