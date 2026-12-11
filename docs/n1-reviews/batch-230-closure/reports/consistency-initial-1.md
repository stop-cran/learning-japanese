Snapshot: 295c43bb6b69ec2d906e9cdbc71de3750c582078

Independent consistency/quiz-safety and scoped-coverage review, against base 3be75931523c3e62bef4453ab4e756b8294b34ea. Model: GPT-6.1 Sol (gpt-6.1-sol). Read-only packet review; I ran no commands, tests, Git operations, or app/handset trials and made no edits. All execution results below are supplied evidence, not execution by me.

## Verdicts

CLEAN means no actionable defect found in the inspected scope, not exhaustive safety. The five UNVERIFIED consistency verdicts concern unresolved validator compatibility, not a demonstrated wrong quiz answer or rejection by the production parser. All ten new articles were read fully; retained verdicts cover only changed passages/direct interactions, not whole-card acceptance.

| Path | Consistency / quiz-safety | Scoped coverage |
|---|---|---|
| kanji/茅.md | UNVERIFIED — article/quiz evidence coherent; integration disposition G1 outstanding | CLEAN |
| kanji/茜.md | UNVERIFIED — article/quiz evidence coherent; G1 | CLEAN |
| kanji/莞.md | UNVERIFIED — article/quiz evidence coherent; G1 | CLEAN |
| kanji/菖.md | UNVERIFIED — article/quiz evidence coherent; G1 | CLEAN |
| kanji/菫.md | UNVERIFIED — article/quiz evidence coherent; G1 | CLEAN |
| words/茅.md | CLEAN, with exact-spelling limitation T1 below | CLEAN |
| words/茜.md | CLEAN | CLEAN |
| words/莞爾.md | CLEAN | CLEAN |
| words/石菖.md | CLEAN | CLEAN |
| words/菫.md | CLEAN | CLEAN |
| kanji/爾.md | CLEAN — changed passages/direct interactions only | CLEAN |
| kanji/石.md | CLEAN — changed passages/direct interactions only | CLEAN |

## Actionable validation issue / acceptance limit

**G1 — Supplied lint does not pass; resolve schema-versus-authoring-contract disagreement before reporting full integration clean.** Severity: medium acceptance/validation issue, not established runtime/content breakage. Precise passages: all five new kanji front matters contain `phonetic:` and third tag `phonetic-compound`. `-gates-r1/results.json` reports `lint: 1`; `lint.txt` reports an unknown-key error and an expected-`structure-unclassified` tag error for each of these five files (ten newly introduced diagnostics). It also reports three retained-card diagnostics: 爾's `pictograph` tag and 石's absent シャク/コク table rows. The supplied retained diff confirms those retained passages were not changed here; do not charge them to B230. Impact: an unqualified “all repository gates passed” or schema-compatible acceptance is unsupported. Remedy: establish the applicable validator/schema policy and obtain either schema-aware successful validation or an explicit documented disposition of these diagnostics. Do not remove source-backed formation classifications merely to satisfy a potentially stale checker. Confidence: high in the recorded failure and introduced-versus-retained distinction; UNVERIFIED whether the validator or the authored metadata is out of contract, because validator source/policy was not in my inspected scope.

No confirmed introduced semantic-answer collision or article identity/navigation inconsistency found in the inspected evidence.

## Consistency and quiz-safety assessment

Identities, English labels, JLPT/community qualification, raw reading metadata and selected projections agree between the full articles and declarations. The direct curated meaning distractor labels are distinct from their targets. The seven declared reciprocal kanji–word pairs are present in both article directions, including retained 爾 ↔ 莞爾 and 石 ↔ 石菖; changed retained prose gives the same segmentation as the word articles (かん + じ; せき + しょう). I verified the link text and relative paths in the packet, not live navigation/resolution for every ancillary link.

茅/茜/菫 explicitly select no kanji reading in either category, explain why, and retain reference readings/examples. That is a deliberate safety tradeoff, not a missing article or evidence that these readings are unavailable in the word quiz. `Installed.kt` explicitly distinguishes present empty quiz arrays from absent arrays and contains checks for empty quiz keys, queue eligibility and null questions on the three no-prompt cards. The supplied installed-output rows show null/no-question draws for both categories on all three. Those are intentional absences, not successful available reading questions. The two selected prompts remain 莞 カン and 菖 ショウ; source-only い, セン, ミョウ and recognition-only examples are not represented as selected prompts.

The supplied boundary JSON reports 64/64 available four-distinct-option draws for each of the two selected prompts in N1-only and N1-and-easier pools, with no attested-wrong-choice matches in those arms. The inspected raw reading TSV agrees. Installed source/output also exercises selected-key donor interactions on retained targets; my raw sampling was not exhaustive. Its receipt reports the same 竜/りん collision already present in the published parent, with N1 sampled collision counts changing from 9 to 14 out of 128 seeds. This is a pre-existing collision whose random incidence changes with the pool, not evidence that B230 newly introduces the りん reading. Do not claim identical per-seed outcomes or zero collisions globally. The receipt's 34,048 unavailable draws must not be counted as passes; its isolated/pair pools often cannot produce a question.

The full kanji meaning output supplies both direction flags and partial/full-pool checks for all 14 declared pairs. The word meaning samples inspect JpToEn and EnToJp, with both order flags and target/reverse-target interactions; excluded targets disappear from each other's inspected question options. Co-occurrence of two excluded items as distractors for unrelated カメラ is not itself a multiple-correct-answer collision. Exclusions such as 植物–石菖 or 花–菫 are conservative semantic-overlap guards, not dictionary evidence that the two words are interchangeable. Likewise smiling-related words do not become Type alternatives merely because the meaning quiz excludes their pair.

The full word reading output contains all five target words in full/reversed/small/undersized arms, with no reported protected-reading collisions. Undersized word pools sometimes yield only two or three options; that is visible evidence, not proof of four-option availability. No new requirement for four options in every word pool was established here.

The two complete Type outputs show exact target spellings graded Exact and corresponding hiragana/katakana graded KanaOnly. Declared homophone hints are parsed for 茅 and 莞爾. Removing target declarations changes hints, not grades, in the supplied cases. Exclusions and hints must therefore not be described as enabling alternate-spelling acceptance. 石匠 is Wrong without a hint; its absence from the installed corpus does not demonstrate a current competing corpus card.

**T1 — Optional quiz-prompt clarity improvement, not a confirmed blocker:** `words/茅.md` correctly teaches 萱 as another spelling of the same かや word and explicitly tells learners to write 茅 in the spelling exercise. Both Type outputs nevertheless grade 萱 Wrong; the live parsed hint only says `Not 蚊帳, a mosquito net`. JMdict 1209310 supports genuine orthographic equivalence here, unlike the mere semantic-overlap exclusions. Consider making the hint state that this exercise requires the 茅 spelling (rather than implying 萱 is an incorrect Japanese spelling). The article already states that exact-spelling requirement, so I did not classify the observed exact-target grading alone as a defect. Whether the actual Type screen communicates it sufficiently remains UNVERIFIED without UI inspection.

## Scoped coverage and source integration

The five-member batch has five kanji articles and five appropriately bounded support-word articles; the two retained additions are limited reciprocal examples/segmentation/source IDs. No gratuitous extra family cards or application changes are shown in the snapshot. Full JMdict entries support the selected support-word senses and kana-usual qualifications. Broad family-index alternatives need not all become articles: recognized 菖蒲 readings and the missing 蒲 card are explained, 莞然 is correctly marked archaic, and mineral/color/plant-family extensions remain recognition material. Thus all twelve scoped-coverage verdicts are CLEAN, including the deliberate absence of practiced kanji readings on three cards. This does not certify completion of the owner's entire N1 mission.

Snapshot/declarations, stroke receipt, installed receipt and boundary receipts agree on candidate identity, additions and manifest digest. Stroke counts in the receipt agree with the five article counts, including 菫's explained 11/12 source alternative. I did not inspect the actual manifest, stroke coordinates, signatures, or complete source-selection/progress files and did not recompute any hash; their integrity/integration is supplied evidence only. Publisher-evidence/source-check JSON gives heading matches and hashes, not independently fetched full publisher texts. I did not independently verify every etymological or botanical detail. Metadata-delta scanner hits on 字通/説文解字 etc. alone are not demonstrated missing learning cards; 石菖's entry ID is visibly present in 石's updated source list.

## Exact reading coverage

First read `-blind/shared-read-list.json`, then read all ten listed files fully in that exact order, each via a single direct view: 01-snapshot.json; 02-articles-01.txt through -04.txt; 03-retained.diff; 04-declarations.json; both 05-relevant-families XML files; 06-publisher-evidence.json. This covers all ten new articles fully and the supplied retained text/diff. Additional full reads: four sibling b230-r1 JSON files (pool-boundary, type-boundary, metadata-delta, source-check); literal-installed receipt.json and Installed.kt; gates results.json, lint.txt, quiz_safety.txt; blind family-index.json. `07-strokes.json` was read with requested lines 1–120 and returned the complete file through its closing brace.

TSV coverage, using 1-based physical lines: kanji/reading-r1 stdout requested 1–90, returned complete through result; kanji/meaning-r1 requested 1–130, returned complete through result; words/reading-r1 requested 1–100, returned complete through result; both Type stdout files requested 1–100, returned complete through summary (71 cases each). Literal-installed stdout sampled only lines 1–70 and 600–710. Words/meaning-r1 stdout inspected only lines 1–248, 273–278 and 281–326: requests for 201–350, 273–282 and 300–330 were truncated, and coverage stops at the last complete line returned; I do not claim their requested-but-unreturned tails. No complete broad-family XML beyond the two shared relevant-family extracts was inspected; family-index.json was read in full. No external dictionary fetches, commands, edits, agents, other reviewer material, or publication used.