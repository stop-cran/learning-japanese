Snapshot: a4f584ffc1bde27c3be4d705d3015ba09f09c8d6

Independent read-only consistency/quiz-safety and scoped-coverage review, against base 6735099a5976ee409abd097dccb1c2ccdbb5d859. Model: GPT-6.1 Sol (gpt-6.1-sol).

Result: one actionable typing-disambiguation finding on words/蕗.md, plus an unresolved repository-lint compatibility concern affecting the five new kanji. No additional content identity, reciprocal-link, selected-reading or demonstrated new distractor collision found in the inspected evidence. This is not publication approval or a device-test result.

## Per-path verdicts

CLEAN means no defect found within the stated read scope and supplied finite evidence, not exhaustive quiz safety. UNVERIFIED below specifically concerns repository-schema conformance; the prose/reading consistency checks themselves found no blocker.

| Path | Consistency / quiz-safety | Scoped coverage | Reason |
|---|---|---|---|
| kanji/蔦.md | UNVERIFIED | CLEAN | Identity, 14 strokes, 艸/鳥 explanation, selected つた versus source-only チョウ, 蔦 reciprocal support and 藤 exclusion agree. Raw lint rejects phonetic and structure tag; see L1. |
| kanji/蕉.md | UNVERIFIED | CLEAN | Identity, 15 strokes, 艸/焦, selected ショウ, no invented kun reading, 芭蕉 pairing and plant/poet distinction agree. L1 unresolved. |
| kanji/蕗.md | UNVERIFIED | CLEAN | Identity, 16 strokes, 艸/路, selected ふき, recognition-only ロ and source-only ル agree. L1 unresolved; T1 is on its word support, not a kanji-reading collision. |
| kanji/蘭.md | UNVERIFIED | CLEAN | Orchid/Holland senses, 19 strokes, ラン/ラ recognition examples, empty quiz projections and flower exclusions agree. Withholding and withdrawn standalone word are justified by supplied probes. L1 unresolved. |
| kanji/衿.md | UNVERIFIED | CLEAN | Identity, 9 strokes, 衣/衤, 金-versus-今 attribution, recognition-only キン/えり and source-only コン are internally consistent. Reuses retained 襟, correctly not a new article. L1 unresolved. |
| words/蔦.md | CLEAN | CLEAN | つた, ivy/Boston ivy, kana-usual flag, examples, reciprocal navigation and 植物/草 exclusions are consistent. Distinguishes 木蔦 and 藤 rather than declaring them equivalent. |
| words/芭蕉.md | CLEAN | CLEAN | ばしょう, plant head sense, explicitly separated poet use, 芭+蕉 explanation, kana-usual flag and comparison with 場所 agree. No need to add an 芭 card merely because the compound contains it. |
| words/蕗.md | NEEDS FIX | CLEAN | Family, examples and ふき are sound, but documented alternative spellings are rejected without an in-quiz spelling discriminator; T1. |
| words/蘭学.md | CLEAN | CLEAN | らんがく and historical Dutch-mediated Western learning agree with JMdict 1549440. 蘭/学 reciprocal navigation and distinctions from orchids, 欄 and broader 洋学 are sound. |
| kanji/学.md | CLEAN | CLEAN | Reviewed only the added 蘭学 common-word line, expanded citation and their direct interaction. They agree with the new word and do not alter reading selection or meaning labels. |
| words/襟.md | CLEAN | CLEAN | Reviewed changed hint, 衿 equivalence/link and citation with direct interactions. Hint explicitly selects 禁-right 襟 although grading rejects same-family 衿/領. No claim that these are semantically invalid spellings. |

## Actionable finding

T1 — P2: disambiguate the required 蕗 spelling in typing practice.

Passages: words/蕗.md has no typing_hint; “JMdict also lists the spellings 苳, 款冬 and 菜蕗” under How the kanji combine, and “In the spelling exercise, write 蕗, with 路, ‘path,’ under 艹” under Distinctive meaning.

Evidence: complete JMdict family 1500170 lists 蕗/苳/款冬/菜蕗 as spellings for ふき without restrictions excluding 苳 or 款冬. Supplied -type-r2/installed-stdout.tsv rows 20–21 grade 苳 and 款冬 Wrong for 蕗 with hint “-”; without-target-declarations-stdout.tsv does the same. In contrast, the changed retained 襟 card supplies “One kanji with 禁 on the right.” before continuing to reject its alternative spellings. The prose discriminator on 蕗 is not a parsed typing hint.

Impact: a learner can give a dictionary-supported spelling of the displayed lexical item and receive Wrong without a corresponding in-quiz discriminator. The article explains the intended spelling, but does not establish that the typing prompt carries that explanation. This is introduced exposure through a new word card atop existing exact-spelling grading, not evidence that the grader changed in B232.

Remedy: add a concise typing_hint selecting 蕗, e.g. “One kanji with 路 below 艹.” Preserve the exact-spelling exercise rather than treating plant relatives or broader semantic overlaps as interchangeable answers. Confirm that the actual typing prompt displays the hint. 菜蕗 is attested but was not among the supplied typing cases; do not claim its observed grade.

Confidence: high on attested spelling equivalence, observed supplied grading and absent parsed hint; medium on learner-visible ambiguity because I did not inspect the native screen. If the production prompt already independently shows an equivalent mandatory spelling discriminator, demonstrate that and this need not block.

## Unresolved integration concern

L1 — P2 acceptance concern; repository-schema compatibility UNVERIFIED, not a demonstrated linguistic error.

Evidence: -gates-r2/results.json reports lint: 1. The entire lint.txt reports nine errors: unknown phonetic on 蔦/蕉/蕗/蘭, plus expected structure-unclassified rather than phonetic-compound on all five new kanji. The supplied publisher evidence supports the phonetic-compound analyses, so removing correct information just to satisfy this output is not justified.

Impact: the packet cannot support an all-repository-checks-green claim; the named new article paths fail the supplied linter. The reason could be an outdated validator rather than invalid deck metadata. No validator source or baseline execution was inspected, so I cannot establish whether the underlying incompatibility predates B232.

Remedy: reconcile the intended schema with the actual validator, or supply an explicit, evidence-backed acceptance exception/current authoritative validation. Do not silently relabel these as linguistically unclassified. Confidence: high that this supplied gate is red, medium on whether tooling versus metadata needs correction.

## Quiz and integration assessment

Reading projections match the article labels: only 蔦 つた, 蕉 ショウ and 蕗 ふき are selected. チョウ/ル/コン are explicitly source-only; ロ/ラン/ラ/キン/えり have recognition examples without being selected. 蘭/衿 are not missing-reading accidents: their empty projections are deliberate and Installed.kt explicitly checks empty quiz keys, queue eligibility and null questions for the withheld declarations. Its actual installed inputs are compared with the ordered parent plus five additions. The supplied installed stdout confirms null/unavailable withheld prompts rather than successful quiz draws.

The expanded preselection receipt demonstrates conservative historical-gloss hazards if the withheld prompts were enabled: 蘭 ラン versus タク from 卓 and other donors, and 衿 えり versus 包 つつむ. Publisher captures attribute these to old-dictionary glosses, not standard modern on/kun pronunciations. This supports a conservative safety decision; it does not prove that every historical gloss is an equivalent modern reading. The supplied final installed receipt reports only the inherited 竜/りん collision, present on both parent and candidate. Its N1 count changes from 11/128 to 8/128; neither is a clean pass or proof of a new defect. Sparse null draws are unavailable, not passes.

The withdrawn standalone words/蘭.md is correctly not counted among the four new words. JMdict family 2647530 explicitly reads 卵 as らん for a zoological ovum. The draft probe has 64/64 collisions in the two-card 卵+蘭 pools and 21/64 in the four-card pool, despite zero in the full-pool sample. Published 欄 produces the same sparse-pool issue: withdrawal avoids adding another donor but does not fix that pre-existing product limitation. There is no reason to restore the standalone card for coverage; 蘭学 supplies ラン recognition/practice at word level.

Meaning evidence exercises the five declared kanji exclusion pairs and thirteen new-word exclusion pairs in both directions. The displayed new-card labels and observed full word option unions contain no additional clearly synonymous wrong answer I can substantiate. 植物/草/野菜 and the broad study words are conservative overlap exclusions, not claims that ivy equals vegetation or 蘭学 equals all learning. 藤 and 蔦 are distinguished at word level; their kanji titles overlap on vine. No scope expansion is needed merely to turn every family-index member into a card.

Typing evidence shows the four new target spellings Exact and hiragana/katakana readings KanaOnly; same-family orthographic alternatives must be distinguished from merely related words. 蕗→苳/款冬 and 襟→衿/領 are genuine spelling-equivalence cases; 蘭学→洋学/学, 芭蕉→場所/水芭蕉/松尾芭蕉, and 蔦→藤/木蔦 are not established equivalent answers by those relationships. The 襟 hint changes no grade, only disambiguation.

Packet-level integration bindings are consistent: candidate and manifest hash agree between snapshot, installed receipt, pool/type boundaries and source-check summary; five kanji increase 2157 to 2162, four words increase supplied retained 5920 to 5924. Pair summary reports no missing required/frozen pairs or failed directions. I directly checked the six requested reciprocal article links, including 衿↔retained 襟 and 学↔蘭学. I did not independently recompute signatures, manifest hashes or pair totals, or read the raw manifest/source-selection files. Stroke summary agrees with declared counts 14/15/16/19/9; no geometry/animation execution was performed.

## Scoped coverage and optional observations

The full family packets support reasonable selection: high-value native plant words, one central 芭蕉 compound, 蘭学 instead of an unsafe standalone 蘭 word, and retained 襟 instead of a duplicate 衿 word. Rare plant taxa, obsolete/ateji country spellings, organization names and search-only forms do not warrant scope creep. No mandatory extra article identified.

Metadata scanner findings are not automatically missing-content defects. Its eight retained 学 gaps are explicitly unchanged in the supplied delta. New 字通/説文解字/名義抄 mentions are source titles, not additional teaching targets; 伽羅 is used inside the supported 伽羅蕗 explanation, not asserted to need a standalone article. Optional citation cleanup: 半襟 in kanji/衿.md is a whole spelling not included in its listed JMdict IDs; supply its direct dictionary citation if stronger traceability is desired. This does not presently establish a false statement or missing card.

## Exact review coverage and limits

Read shared-read-list.json first, then its ten files completely in listed order: 01-snapshot.json; 02-articles-01.txt through -04.txt; 03-retained.diff; 04-declarations.json; both 05-relevant-families XML files; 06-publisher-evidence.json. Nine new articles were examined in full. Retained article analysis was restricted to changed passages/direct interactions, although their supplied context was read.

Also read completely: blind inventory.json, family-index.json, families-01.xml through families-07.xml, 07-strokes.json, withdrawn-ran-probe.json and its entire nine-row TSV, word-donor-screen.json, preselection-expanded-native.json; literal-installed receipt.json and Installed.kt; all five supplementary b232-r2 files named in the assignment; gates-r2 results.json, lint.txt, meta_scan.txt and quiz_safety.txt.

Exact TSV coverage: kanji reading stdout requested lines 1–100, returned the complete file through its result line; kanji meaning 1–120, complete through result; words reading 1–120, complete through result; both typing outputs 1–100, complete 58 cases plus summary each. Words meaning read 1–160, then 161–197 as actually returned before truncation, then 198–EOF, completing the 210-line file. Literal-installed stdout was intentionally sampled only at 1–45 and 470–602; other installed arms are represented by the supplied receipt, not a claim that I read every raw arm. No initial/selected preselection raw TSVs were reviewed, and no claim is made to have reviewed them.

All executions and hashes cited above were supplied evidence. My activity was direct file reading only: no Git, commands, edits, agents, other-reviewer consultation, external dictionary fetch, native app/handset execution or publication. Finite sampled options do not guarantee all seeds, pools or future content. Manifest cryptography, actual rendered hint visibility, stroke shapes and final project-wide acceptance remain outside my independent verification.