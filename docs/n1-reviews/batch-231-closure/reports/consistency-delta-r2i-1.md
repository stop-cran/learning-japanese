Snapshot: 66dbf38032243b78a957c48139b55d7a954eae13
Model: GPT-6.1 Sol (`gpt-6.1-sol`).

Independent B231 r2i delta recheck: consistency/quiz safety and scoped coverage. No new actionable content defect found. V1 is withdrawn as a content defect; both R1 optional items are resolved. All nineteen scoped paths are CLEAN in both dimensions, subject to the evidence and execution limits below. CLEAN means no demonstrated introduced defect in the assigned scope, not exhaustive quiz/device certification or a clean historical lint run.

## R1 dispositions

**V1 — withdrawn as a content defect; historical checker failure retained as a limit.** The supplied base-schema extracts explicitly permit `phonetic-compound` (docs/content-format.md:107) and optional `phonetic` (:110); tools/validate.py:352 and :587 accept the field. The supplied published-control run rejects exactly the same field/tag combination on B230 茅, 茜, 莞, 菖 and 菫 as on the five B231 cards. The base-card inventory also establishes substantial prior use, rather than a new B231 schema convention. The supplied current-validator stdout reports `0 error(s)`; that disposition evidence is bound to R1, not a separately executed r2i validation by me. These facts resolve the previously uncertain schema contract in favor of retaining the source-supported phonetic information. Do not remove it or reclassify verified phonetic compounds merely to satisfy the frozen hand-off checker.

The r2i lean lint still exits 1 with **11 errors and 14 warnings**: ten obsolete-schema diagnostics on the five new cards and the inherited 秋 とき row diagnostic. That is a recorded failed checker, not a pass. No checker change is required within this content batch. Confidence in withdrawing the content finding: high.

**Optional 1 — resolved.** kanji/秋.md now has the single `Metadata: Additional word pair` citation for JMdict **2846113**. The supplied entry is 秋萩, reading あきはぎ, bush clover blossoming in autumn. It matches the added reading-row example and Common words link. The missing-Metadata warning from R1 is absent in the supplied r2i lint.

**Optional 2 — resolved by contextual classification, not scanner suppression or new practice cards.** The eight new remaining whole-run scanner leads are 字通 ×5, 説文解字 ×2 and 名義抄 ×1. Their actual contexts name dictionary sources, including 葵's new historical-gloss attribution. They are not taught vocabulary examples requiring additional practice cards. The scanner still prints them and the contextual report preserves `rawAssertionExit: 1`; neither fact should be relabeled as a clean strict assertion. Fifteen other whole-run leads are recorded as inherited retained-card gaps. No batch expansion is warranted.

## Per-path verdicts

| Path | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| kanji/萌.md | CLEAN | CLEAN |
| kanji/萩.md | CLEAN | CLEAN |
| kanji/葵.md | CLEAN | CLEAN |
| kanji/蒼.md | CLEAN | CLEAN |
| kanji/蓮.md | CLEAN | CLEAN |
| words/萌芽.md | CLEAN | CLEAN |
| words/萌える.md | CLEAN | CLEAN |
| words/秋萩.md | CLEAN | CLEAN |
| words/葵.md | CLEAN | CLEAN |
| words/山葵.md | CLEAN | CLEAN |
| words/蒼白.md | CLEAN | CLEAN |
| words/蓮.md | CLEAN | CLEAN |
| words/蓮華.md | CLEAN | CLEAN |
| kanji/山.md | CLEAN | CLEAN |
| kanji/白.md | CLEAN | CLEAN |
| kanji/秋.md | CLEAN | CLEAN |
| kanji/芽.md | CLEAN | CLEAN |
| kanji/華.md | CLEAN | CLEAN |
| words/芙蓉.md | CLEAN | CLEAN |

For retained articles, these verdicts cover only B231's changed passages and their direct interactions, not unrelated inherited content.

## Changed passages and regression checks

- **萌芽:** The new tree-shoot sentence is consistent with the cited botanical sense and する usage. The second sentence's kana correctly contains `ほうがが` (萌芽 ほうが + subject particle が); it is not an accidental duplicated particle. The 邦画 link identifies the distinct ほうが homophone, and the added spelling instruction consistently requests 萌芽, 明 under 艹 followed by 芽. No front-matter or grading change is implied by these prose changes.
- **萌:** The revised inventory correctly states four Kanjipedia readings absent from the frozen KANJIDIC2 row: ボウ, めぐ.む, も.やし and たみ. Normalizing the okurigana notation does not make めばえ a fifth difference. Recognition-only もえる remains distinct from selected ホウ; source-only めばえ remains reference material without an asserted checked JMdict 萌 spelling for that noun.
- **葵:** The added 名義抄 sentence matches the supplied 字通 historical field, which cites 名義抄 glossing 葵 as アフヒ and ワサヒ, and 山葵 as ワサビ. It expressly labels ワサヒ as a historical gloss, not a selected modern reading. 山葵 わさび remains a whole-word reading, not an allocation of わ/さび or わさび to 山 or 葵. The separate サンキ account is not silently conflated with the everyday reading. No new selected reading is introduced. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **Metadata identities:** Added IDs match their supplied complete JMdict entries: 萩—2520180 秋の七草; 蒼—1265100 古びる; 蓮—1625090 芙蓉; 秋—2846113 秋萩. The cited 芙蓉 entry includes the lotus-blossom sense as well as cotton rose, consistent with the contextual distinction.
- **Navigation:** The new relative links `[邦画](邦画.md)` and `[斜](斜.md)` have the intended identities/readings in the supplied evidence; 斜 はす is a different word from 蓮 はす. The thirteen reciprocal kanji–word obligations remain consistent in the articles and integration list. 白's separator change is cosmetic and consistent with adjacent bullets.
- **Quiz declarations:** Selected prompts remain 萌 ホウ; 萩 はぎ; 葵 あおい; 蒼 ソウ; 蓮 レン and はす. 蒼 あおい and 萌 もえる remain recognition-only for the documented alternate-reading collision risk. 萩 シュウ remains source-only; the retained 芽 ガ and 華 ゲ are not newly selected. Existing exclusions and hints remain unchanged. Broad-category exclusions avoid ambiguous choices conservatively; they do not prove that the excluded words are synonymous.
- **Withdrawn standalone 萩:** It remains withdrawn as a support-word card. The R1 small-pool 榛/はぎ collision rationale is not invalidated by a zero-collision all-deck arm or by the new kanji 萩 itself. 秋萩 preserves a scoped, attested support word without reintroducing that standalone word donor. No new R2 probe execution was performed by me.
- **Forward/reverse choices and typing:** The supplied selector-comparison report binds independently produced R1/r2i outputs and reports byte-identical kanji reading, kanji meaning, word reading and word meaning stdout. The separate revision comparison reports byte-identical Type output, all 84 shared cases, no changed grades or hints, and unchanged literal-installed reading stdout. This supports carrying forward the bounded R1 option review; it is not a new exhaustive review of all R2 TSV rows. The supplied pool boundary reports all 64 draws available in each of twelve selected-prompt/N1-pool arms, with zero attested wrong choices. Sparse word-reading arms noted in R1 remain sparse, not four-option passes.
- **Typing semantics:** Exact spellings, kana-only responses and other spellings remain distinct. 蓮花 is an attested spelling of れんげ but is graded Wrong by the bounded exercise, which explicitly requests 蓮華 in both hint and prose. This is disclosed target-spelling practice, not evidence that 蓮花 is linguistically invalid. Likewise, semantic overlap between 蒼白 and 青白い/真っ青 does not establish interchangeable exercise answers.

## Integration and scope

The supplied integration evidence binds the candidate to tree `6999385a39bb38272b6703d1031131163692e3cc`, manifest SHA256 `a2a5c021d65ba0fa4b5a2c433bbba3c6c31e89a478353fef3ebe1130fd78863f`, contentVersion `0ab70d7193f146ec`, and integration base `2f706df9821c0d293aa6eecc10d025319b9eca71`. It enumerates the thirteen new articles, five associated stroke files, six changed retained articles, and no removed paths. Its reciprocal-pair list matches the thirteen required interactions. The global pair summary records no required/frozen pair absences and no failed directions; its three nonadjacent-reading leads remain leads, not three failed pairs.

The exact R1→r2i article diff has nine changed scopes; revision bindings list the other ten as unchanged. There are no front-matter or selection changes in that delta. The integration receipt says upstream words/暑い.md from PR #85 is preserved byte for byte and that relevant kanji/strokes trees agree across the bases. That unrelated upstream article is not reviewed or endorsed here. Manifest/signature/hash consistency is supported by supplied receipts; I did not independently recompute hashes, inspect Git objects or verify public delivery.

## New actionable findings

None. No introduced passage warranted a new severity/impact/remedy finding. The V1 withdrawal does not erase the nonzero historical lint result, inherited 秋 diagnostic or inherited 竜 collision.

## Optional suggestions

None additional for this batch. Preserve the recorded limits when summarizing results rather than describing all gates or all pools as passing.

## Exact material read in this delta recheck

All paths below are under `<writer-files>`. Every listed file was read in full, physical range **1–EOF**, in the required order, one direct view at a time; no listed read was truncated.

1. `b231-66dbf3803224-blind\shared-read-list.json`, followed by each listed file: `01-snapshot.json`; `02-articles-01.txt`; `02-articles-02.txt`; `02-articles-03.txt`; `02-articles-04.txt`; `02-articles-05.txt`; `02-articles-06.txt`; `02-articles-07.txt`; `03-retained.diff`; `04-declarations.json`; `05-relevant-families-01.xml`; `05-relevant-families-02.xml`; `05-relevant-families-03.xml`; `06-publisher-evidence.json`; `06c-integration.json`; `08-article-delta.diff`; `09-revision-bindings.json`.
2. `b231-66dbf3803224-delta-evidence\revision-sources.json`; `b231-66dbf3803224-delta-evidence\jmdict-entries.xml`.
3. `b231-r2i-selector-comparison.json`; `b231-r2i-revision-comparison.json`; `b231-66dbf3803224-gates-r2i\results.json`; that same directory's `lint.txt`, `meta_scan.txt`, `quiz_safety.txt`; `b231-r2i-historical-classification.json`; `b231-r2i-metadata-delta.json`; `b231-r2i-metadata-context.json`; `b231-r2i-source-check.json`; `b231-r2i-type-boundary.json`; `b231-r2i-pool-boundary.json`; `b231-r2i-pairs-summary.txt`; `b231-66dbf3803224-literal-installed\receipt.json`.
4. `b231-v1-lint-disposition.json`; `b231-v1-lint-schema-evidence\schema-lines.txt`; that same directory's `base-phonetic-cards.txt`, `lean-lint-published-and-candidate.txt`, `current-validator.txt`.

The thirteen new articles were reread completely through the seven article extracts. Retained articles were present in those extracts, but only changed passages/direct interactions were evaluated. No fresh r2i raw TSV lines were sampled; the earlier R1 report's exact raw-sampling coverage remains unchanged and is not expanded by reading comparison JSON. No external dictionary pages, additional full families, raw stroke geometry, repository source files or other reviewers' reports were accessed during this recheck.

## Limits and inherited observations

All command results are **supplied execution evidence**, not commands/tests run by this reviewer. I executed no Git, scripts, tests, builds, device import, Android screen/IME/handwriting/scheduler trial or publication. Publisher ledgers and short source clauses support the changed claims but do not replace independent retrieval of the complete original pages or certify every source claim.

The supplied r2i gates report eight zero exits and lint exit 1. The raw scanner context additionally retains its failed strict assertion. The literal-installed receipt records **28,800 unavailable draws**, which are not successful questions. It also reproduces the pre-existing 竜 りん collision in both published and proposed arms; its differing N1 sample frequency is not proof of a new B231 defect or a fix. No finite seeds, byte-identical bounded outputs, link-presence checks or receipts establish safety for arbitrary future decks, donors, seeds or handset presentation.