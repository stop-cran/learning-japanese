Snapshot: a870776226caada6fad347052cb1a1ea1fd79057

Independent B231 R1 consistency/quiz-safety and scoped-coverage review against b3024d7ec3f3d5b2a1b3d9cb1ef75f6383d67131. Model: GPT-6.1 Sol (gpt-6.1-sol). Read-only packet review; I ran no commands, Git operations, tests, imports, or device trials and made no edits. No other reviewers or agents were consulted.

Conclusion: I found no demonstrated introduced lexical, navigation, reading-selection, or quiz-answer defect in the nineteen article scopes. The five new kanji have an unresolved supplied lint/schema mismatch, so their combined consistency/quiz-safety verdict is UNVERIFIED rather than an unconditional CLEAN. Their linguistic content and sampled quiz evidence are otherwise clean. This is not final project acceptance.

| Path | Consistency / quiz-safety | Scoped coverage |
|---|---|---|
| kanji/萌.md | UNVERIFIED — V1; content/projection clean | CLEAN |
| kanji/萩.md | UNVERIFIED — V1; content/projection clean | CLEAN |
| kanji/葵.md | UNVERIFIED — V1; content/projection clean | CLEAN |
| kanji/蒼.md | UNVERIFIED — V1; content/projection clean | CLEAN |
| kanji/蓮.md | UNVERIFIED — V1; content/projection clean | CLEAN |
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
| kanji/秋.md | CLEAN — changed scope only | CLEAN |
| kanji/芽.md | CLEAN | CLEAN |
| kanji/華.md | CLEAN | CLEAN |
| words/芙蓉.md | CLEAN | CLEAN |

CLEAN means no actionable defect found in the assigned scope and evidence reviewed, not exhaustive assurance over all possible quiz decks or retained article content. UNVERIFIED here identifies the specific unresolved integration contract below, not a finding that the Japanese is incorrect.

Actionable validation finding

V1 — Medium; unresolved validator/content contract on all five new kanji. Precise passages: front matter `phonetic: 明/秋/癸/倉/連` and the `phonetic-compound` tag. Evidence: `-gates-r1/results.json` reports `lint: 1`; `lint.txt` reports an unknown `phonetic` key and an expected `structure-unclassified` tag prefix for each of the five cards (ten diagnostics). The eleventh diagnostic is retained 秋's missing とき table row. The former ten are newly exercised by the new articles; the latter is visibly inherited because neither 秋's metadata nor its existing とき treatment changes in `03-retained.diff`. Impact: the supplied repository lint is not green, so schema compatibility cannot be asserted from the other zero-exit reports. Remedy: reconcile the intended supported schema/formation taxonomy with the validator and obtain a scoped passing result or an explicit, evidence-backed disposition of an obsolete validator. Do not remove the source-backed formation explanations merely to silence a stale check. Confidence: high in the observed mismatch and nonzero result; UNVERIFIED whether the defect is in the validator or intended content contract because those implementation/policy files were outside this packet review. This is an integration-verification finding, not a reproduced native parsing failure.

Consistency and safety assessment

Identities/labels/navigation: all thirteen new articles' front-matter identities, headings, primary readings, component lists and local link directions agree. I manually traced all thirteen required kanji↔word pairs in the supplied text, including both components of 萌芽, 秋萩, 山葵, 蒼白 and 蓮華. The retained 芙蓉 change only turns the existing 蓮 mention into a link. The supplied pair summary separately reports no missing required pairs or failed directions. I did not independently verify every linked target file or the signed manifest bytes; manifest/content-version/hash binding is supplied evidence, corroborated by the parser/installed-order outputs, not execution by me.

Reading boundaries: the six selected prompts are 萌 ホウ; 萩 はぎ; 葵 あおい; 蒼 ソウ; 蓮 レン and はす. Recognition-only and source-only readings are explicitly separated. 萌 めばえ and 萩 シュウ are not represented as checked JMdict practice words. 萌's もえる and 蒼's あおい remain recognition-only with concrete source-attested alternate-reading collision explanations. The metadata agrees with that policy. Retained 芽 still does not select ガ; retained 華 still selects カ, not ゲ, despite adding correct compound examples. No new standalone reading is smuggled into 山 or 葵: all three articles label 山葵 わさび as a whole-word reading and expressly prohibit splitting its sound. サンキ is separately identified as a dictionary Sino-Japanese reading, not selected as the everyday word reading.

Support selection/scope: 秋萩 is an attested, accurately explained plant word, not an invented substitute. It lacks 萩's priority tags and is not presented as the more frequent spelling; the text explicitly explains the relative evidence and poetic/seasonal context. Withdrawing practice word 萩 alone is justified by the supplied small-pool 榛 interaction: JMdict family 2447960 gives archaic 榛 はぎ, and the draft probe emits はぎ as a wrong option for retained 榛 in 64/64 draws in both two-card orders and the four-card arm. The no-萩 small arm emits no such option. The all-deck zero is therefore not evidence that the draft was safe. This probe belongs to an earlier draft/head, not the R1 candidate; it supports the selection rationale, not a candidate execution claim. Current typing output identifies 萩 as absent, and the articles retain it only as recognition/background. No need was demonstrated to add city, pottery, food, slang, obsolete-reading, or botanical-family practice cards to complete these five kanji. The eight support words are a reasonable bounded scope.

Meanings/exclusions: the five curated kanji distractor label sets are distinct from their targets. The 21 kanji and 31 word exclusion pairs in declarations match the articles' front matter. The meaning outputs support symmetric protection in the inspected partial/full, forward/reverse arms, including the direct retained interactions with 芽, 華 and 芙蓉. Exclusions around 花/植物 and other broad categories are conservative ambiguity avoidance, not proof that a species and its hypernym are synonyms. Similarly, 葵/芙蓉 have a sourced general-name relationship, not interchangeable senses everywhere; 蓮/芙蓉/蓮華 have explicitly delimited plant/blossom/older-use senses. Distinct plant distractors such as chrysanthemum versus bush clover or lotus versus mallow are not made equivalent merely by shared flower semantics.

Word reading/typing: inspected output shows four-option all-deck reading arms with no reported protected-reading collisions for all eight words. Sparse arms for 萌える, 葵 and 蓮華 only produce two options; that is a limitation, not a four-option pass. The two complete 84-case typing outputs show the same grades with/without target declarations: hints clarify target spelling but do not change the grader. Exact forms are Exact; hiragana/katakana primary readings are KanaOnly. Named homophones are Wrong, and the cards disclose the requested spellings. 蓮花 is a genuine same-word spelling in JMdict; its rejection is disclosed both by the typing hint and prose, so I do not misclassify it as an unattested answer. Likewise, 萩 for 秋萩 is a semantic alternative but not the requested spelling/reading. 青白い/真っ青 versus 蒼白 are overlapping meanings, not the same written word. The packet does not establish that the typing UI accepts arbitrary semantic equivalents, so these Wrong grades alone are not new grader defects.

Source/manifest/strokes: frozen character identities, primary stroke counts 11/12/12/13/13, source reading inventories, and the supplementary publisher formation markers agree with the new cards. Alternate source stroke counts for 蒼 and 蓮 are disclosed rather than silently discarded. The five stroke receipts report matching dictionary/path counts and sixteen points per stroke. I reviewed those receipts, not geometry or animations. JMdict restrictions for 蓮 はちす/rose-of-Sharon and the usual-kana/rare/obsolete flags are respected where material to the taught senses. The source-check report matches cited publisher URLs/headings; it is not proof of every sentence on the original pages, which I did not fetch.

Pre-existing and unavailable results: installed-order evidence compares actual ordered parent/candidate inputs and includes a check that candidate equals sorted parent plus additions. Its parent is selectionBase 5dd3e27…, not directly integration base b3024d7…; the receipt asserts kanji-tree equivalence. Retained 竜's りん collision exists in both published and proposed evidence, so it is not a newly introduced B231 defect. The receipt reports 28,800 unavailable draws overall. The raw sample also contains singleton/sparse arms with all draws unavailable. Neither those nor intentionally disabled prompt kinds count as safe available questions. Finite 64/128-seed clean arms do not prove all seeds/decks safe.

Optional suggestions, not acceptance defects

1. In kanji/秋.md's added 秋萩 row/common-word bullet, consider adding JMdict 2846113 to a local entry-id citation. The supplied metadata scan newly reports this whole-word gap; the XML source and declarations already establish the identity, so this is traceability polish, not a demonstrated missing lexical source. The other fifteen retained whole-run gaps listed as unchanged should not be attributed to this batch.
2. New kanji prose could distinguish supplementary bibliography vocabulary from practice-word evidence in future scanner output: entries such as 字通 and 説文解字 are book names, not reasons to expand this batch. The source scan's zero exit status does not mean it emitted no observations.

Exact review coverage

I first read `-blind/shared-read-list.json`, then read all fourteen files it lists fully, in that exact order, one direct view per response: 01-snapshot.json; 02-articles-01.txt through 02-articles-07.txt; 03-retained.diff; 04-declarations.json; 05-relevant-families-01.xml through 05-relevant-families-03.xml; 06-publisher-evidence.json. This covers all thirteen new articles in full. Retained article text was present in the shared reads; my substantive retained review is limited to changed passages and their direct interactions.

Additional full reads: sibling b231-r1-pool-boundary.json, b231-r1-type-boundary.json, b231-r1-metadata-delta.json, b231-r1-source-check.json, b231-r1-pairs-summary.txt; `-literal-installed/receipt.json` and Installed.kt; `-gates-r1/results.json`, lint.txt, meta_scan.txt and quiz_safety.txt; `-blind/withdrawn-hagi-probe.json`, withdrawn-hagi-probe.tsv, 07-strokes.json and family-index.json. I did not read every full family behind family-index.json.

TSV coverage, using physical 1-based lines: kanji reading stdout 1–70 (entire file); kanji meaning stdout 1–175 (entire file); word reading stdout 1–33 (entire file); installed typing stdout 1–85 and without-target-declarations typing stdout 1–85 (both entire files). Word meaning stdout intentionally sampled at 1–110, 370–386, 435–454, and 457–482; requests for longer ranges were truncated, and I do not claim the omitted lines were reviewed. Literal-installed stdout intentionally sampled at 1–35, 175–215 and 570–684. Summaries in receipts were read, but unsampled raw rows were not independently inspected. No tests were executed by me, no live publication/device/IME/scheduler behavior was observed, and no claim of exhaustive source, manifest-signature, runtime, stroke-geometry or all-pool verification is made.