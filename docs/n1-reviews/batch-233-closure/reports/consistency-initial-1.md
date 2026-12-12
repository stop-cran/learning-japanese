Snapshot: 1ee4cb8f02d0a81a61c4ca0b786a6d96457d45e1

Independent read-only consistency/quiz-safety and scoped-coverage review against fa9043600f38145b32d425f23fe720a052e24d87. Model: GPT-6.1 Sol (gpt-6.1-sol). No commands, Git, edits, agents, other reviewers, live dictionary fetches, or publication used. All execution results below are supplied evidence, not execution by me.

## Per-path verdicts

CLEAN means no actionable defect found in the reviewed article scope; it is not acceptance of every runtime pool, the raw manifest, or the failing repository lint. Scoped coverage concerns the requested authored content/retained interactions, not completion of the N1 project.

| Path | Consistency/quiz-safety | Scoped coverage |
|---|---|---|
| kanji/袈.md | CLEAN | CLEAN |
| kanji/裟.md | CLEAN | CLEAN |
| kanji/詢.md | CLEAN | CLEAN |
| kanji/誼.md | CLEAN | CLEAN |
| words/袈裟.md | CLEAN | CLEAN |
| words/大袈裟.md | UNVERIFIED | CLEAN |
| words/友誼.md | NEEDS FIX | CLEAN |
| words/諮詢.md | NEEDS FIX | CLEAN |
| kanji/友.md | CLEAN | CLEAN |
| kanji/大.md | CLEAN | CLEAN |
| kanji/諮.md | CLEAN | CLEAN |

## Actionable findings

1. **P2 — Same-word alternative spellings are rejected without an exercise hint: words/諮詢.md and words/友誼.md.** Precise passages: 諮詢, “How the kanji combine,” acknowledges 咨詢, but its front matter has no typing_hint; 友誼 likewise has no typing_hint. Supplied full JMdict entries 1312680 and 1605650 list 咨詢 and 友宜, respectively, as unrestricted alternative spellings of the same words/readings. Installed typing stdout rows 28 and 20 grade those inputs Wrong with no hint; removing target declarations gives the same grades. This is stronger evidence than synonym overlap: these are same-entry spellings, not merely related meanings. Impact: an otherwise correct spelling can fail an exercise whose supplied metadata does not distinguish the required form. The article sentence “In the spelling exercise, write 諮詢/友誼” is not evidence that the actual exercise displays that instruction. Remedy within content scope: add non-answer-revealing typing hints identifying the desired character form, as 大袈裟 already does; alternatively explicitly support the spelling aliases if the product permits it. Confirm the cue is displayed in the actual exercise. Confidence: high in source equivalence, missing hints, and supplied rejection; medium-high in end-user ambiguity because no native typing screen was available. Introduced exposure on new cards, not a claim that this change introduced the underlying strict grader.

2. **P2 verification blocker — words/大袈裟.md has an attested other-sense reading in its wrong-option pool.** Precise passage: “How the kanji combine” explicitly notes noun おおけさ, while the selected adjective is おおげさ. Word reading stdout rows 5–8 include おおけさ among options. An adjective sense cue can distinguish these, so I am NOT claiming that おおけさ is an equivalent reading for the selected adjective. However, the supplied stdout does not establish that the real reading prompt displays that sense cue. Impact if the prompt is bare 大袈裟: an attested reading of the displayed spelling is treated as wrong. Remedy: demonstrate that the reading prompt visibly constrains the adjectival sense, or suppress the attested alternative as a wrong option. Confidence: high in the option/source overlap, unresolved in actual presentation; hence UNVERIFIED rather than an unconditional defect verdict.

## Integration blocker, not a reason to falsify the linguistic data

Supplied gates results report lint=1. lint.txt contains eight errors on the four new kanji (unknown phonetic and expected structure-unclassified prefix), plus the same two kinds of errors on retained 諮. The retained diff proves those 諮 fields predate this change. Thus the raw lint does NOT pass, but its output also does not establish that documented phonetic compounds are linguistically wrong. Reconcile validator/schema policy or obtain the appropriate explicit disposition before acceptance; do not silently relabel these compounds merely to green the stale-looking gate. Confidence high in the observed failure; validator intent is unverified. Other listed gates return 0 in supplied results; I did not rerun them.

## Positive checks and boundaries

- All eleven identities/headings and direct new navigation/pairs agree. I manually matched all nine declared reciprocal kanji–word pairs against the complete articles. Supplied pairs summary reports no missing required/frozen pairs or failed directions. Raw manifest/source integration is supported by snapshot bindings, installed receipt/driver, and that summary, not by an independent raw-manifest read or hash computation.
- Selected ケ, サ, ギ agree with the prose and curated projection. カ, シャ, シュン, はか.る, まこと, よい remain source-only; 誼 よしみ and 詢 ジュン are recognition-only. Keeping frozen readings while withholding 詢 reading questions is coherent. Installed driver checks empty queues/null questions, and sampled installed rows 651–660 show unavailable On/Kun prompts for 詢 across the named pools. Those null draws are intentional unavailability, NOT passing questions. 詢 still has a meaning card and 諮詢 word practice.
- Forward/reverse meaning exclusions cover the declared 21 kanji and 18 word pairs in supplied trials. Broad exclusions such as garment/closeness/consultation overlap are conservative quiz protection, not assertions that 衣, 褐, 友, 参考, etc. are interchangeable dictionary equivalents. The shown curated meaning distractor labels are distinct from their targets.
- 大袈裟’s hint explicitly distinguishes 大袈裟 from 大げさ. Full paired typing outputs confirm that the hint changes presentation metadata, not grading. This is a legitimate constrained-spelling exercise, not evidence that 大げさ is linguistically incorrect. 今朝 vs 袈裟 and 遊戯 vs 友誼 are homophones, not alternate spellings of the same word. Synonyms 友情/友好/諮問/相談 likewise do not automatically merit identical spelling grades.
- 諄 remains outside membership. Its declaration specifically distinguishes rare-kanji/usually-kana flags, reading-level priority, and the unfrozen ジュン. That is a reasonable conservative hold, not a claim that ジュン or 諄い is invalid. The four complete held families and frozen 諄 row were not independently read, so the factual exhaustion of its support window remains UNVERIFIED.
- Retained 友, 大, 諮 changes are limited to new word navigation and source IDs; I found no new selected-reading changes or unrelated rewrite. The inherited 竜 collision is reported for both parent and candidate, including 8 vs 15 observed N1 draws. It is pre-existing, with changed sampling incidence; it is neither a clean global reading result nor proof of a newly introduced collision identity.

## Optional editorial/source improvements

Add entry 1750420 for the explicit 情誼 mention in 誼 and 1249270 for the newly explicit 袈裟 mention in 大 if metadata policy requires every mentioned lexical headword. These are small introduced citation-coverage gaps, not evidence of incorrect readings. Scanner hits for 字通 are dictionary-title false positives; the eight retained whole-run gaps listed as sameAsBaseline should not be attributed to this batch. The wago classification on mixed native-plus-on 大袈裟 is explicitly qualified by mixed-reading and the prose; without an applicable taxonomy rule I do not call it a defect.

## Exact read coverage and limits

First read shared-read-list.json, then all nine listed files fully and in order: 01-snapshot.json; 02-articles-01/02/03/04.txt; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml; 06-publisher-evidence.json. This covers all eight new articles in full and the retained excerpts/diff; I evaluated only changed passages/direct interactions on retained articles.

Additional full reads: blind 07-strokes.json and family-index.json; literal-installed receipt.json and Installed.kt; all five sibling reports b233-r1-pool-boundary.json, type-boundary.json, metadata-delta.json, source-check.json, pairs-summary.txt; gates results.json, lint.txt, meta_scan.txt, quiz_safety.txt; both type-r1 stdout files (47 cases plus summary each).

TSV coverage: kanji reading-r1 rows 1–85 (entire returned file); kanji meaning-r1 rows 1–169 (entire file, via ranges 1–100 and 101–240); words reading-r1 rows 1–17 (entire file); words meaning-r1 rows 1–238 and 300–305 ONLY (first requests were truncated; rows 239–299 not reviewed); literal-installed stdout rows 590–670 ONLY. I do not imply review of unsampled rows. No preselection files, additional full-family files, raw stroke geometry, repository source files, raw manifests, phone/native UI, IME, handwriting, scheduler, exhaustive decks, or fresh execution reviewed. Supplied stroke metadata agrees with 11/13/13/15 article counts; geometric stroke correctness was not independently checked. No permission denial encountered.