# B237 review and reconciliation: 颯・馨・駿・魁・麿

Reviewed snapshot `b3e156ff425b4ffb8d23397e0407db3a94e5ef93`, content version `e18cb6757eb839f8`, a child of public `main` at `86a3ef21951c9f328b0e12f0c709a650251b3510`, the B236 checkpoint. The reviewers reviewed `2cd5ba6373e4eeb83ff27cb14a1cd77578eaa492` (r3) in full and compared `b3e156ff425b4ffb8d23397e0407db3a94e5ef93` (r5) with it. The freezes r1, r2 and r4 were machine-checked but superseded by writer fixes before any review. After the reviews closed, integrated snapshot `2cc51ee053b4029dd37f4a17be0f9095e6d14c68` (content version `26f07febc52b4a3e`) merges `main` at `61c2f5223875d3dcd03b87af8b5fb372f237964c`; see [Integration with newer main](#integration-with-newer-main). Review closure is not delivery; private draft ancestry is not published.

Practise 駿's シュン through 優駿 (ゆうしゅん, a fine racehorse) and 麿's まろ through the word 麿 (まろ, an old pronoun for "I" and a suffix in men's names). 颯, 馨 and 魁 have no reading question. In the native screens 颯's さつ question offered ふく and 馨's けい question offered か as wrong choices, readings that 字通 quotes for them from the old dictionary 字鏡集; and a 魁 カイ question would have put 魁's かい among the wrong options of 賄's わい question, although Kanjipedia gives 賄 the reading カイ. Their readings stay on the cards, and the words 颯爽 (さっそう, dashing), 馨香 (けいこう, fragrance) and 首魁 (しゅかい, ringleader) keep their own reading exercises. The five support words are new, unlevelled identities, and the nine word-kanji pairs, including retained 爽 (颯爽), 香 (馨香), 優 (優駿) and 首 (首魁), link in both directions. 呂 and 麻 link to the word 麿 as the parts of its other spelling 麻呂.

The support candidate 駿馬 was not added: 優駿 carries a priority tag and has one reading, while 駿馬 is untagged and has two (しゅんめ and しゅんば). 馨香 is kept although JMdict also reads it けいきょう, because no written form containing 馨 carries a priority tag; the card names that reading and says that its exercises use けいこう.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/颯.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/馨.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/駿.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/魁.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/麿.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/颯爽.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/馨香.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/優駿.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/首魁.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/麿.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/優.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/呂.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/爽.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/首.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/香.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/麻.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On r5 each received its own findings, the actual diff and the unchanged-file bindings. The final cells come from the delta-r5 reports. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r5](reports/correctness-delta-r5-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r5](reports/consistency-delta-r5-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r5](reports/comprehensibility-delta-r5-1.md).

## Integration with newer main

While B237 was reviewed, `main` moved from `86a3ef21` to `61c2f522` in 15 commits. Three are signed owner commits pushed directly without a pull request: `05588df5` explains the sun, moon and planet origins of the weekday names on the eight 曜日 word cards, `a2dfd30f` limits the 曜日 card's reading claim to the five planets, and `af174fcf` adds a どうぞごゆっくり hospitality note to the ゆっくり card. The rest arrived through four pull requests that the owner merged: [#88](https://github.com/stop-cran/learning-japanese/pull/88) scopes article reviews in the repository instructions and reviewer agents and records kana rollout evidence; [#89](https://github.com/stop-cran/learning-japanese/pull/89) reorganizes the README into a concise entry point and moves detail from it into documentation pages, four of them new; [#91](https://github.com/stop-cran/learning-japanese/pull/91) excludes near-identical word titles from shared quiz questions, adding `quiz_exclusions` to eight word cards and closing [#90](https://github.com/stop-cran/learning-japanese/issues/90); [#92](https://github.com/stop-cran/learning-japanese/pull/92) checks link fragments against GitHub heading anchors in `tools/validate.py` and the CI workflow. Together they change 17 word cards, the README, 12 documentation pages, the repository instructions, three reviewer agents, the CI workflow, `tools/validate.py` and its tests, and `manifest.json`. None of these paths is a B237 path, and no added exclusion names a B237 word. GitHub verifies every upstream commit, and the CI run on `61c2f522` passed. The writer merged `main` at `61c2f522` into the reviewed snapshot as `2cc51ee0`, re-rooted the membership and progress records, recorded the merge in the progress record's integration entry and regenerated the manifest.

At `2cc51ee0` the kanji/ and strokes/ trees equal the reviewed `b3e156ff` trees, and every reviewed B237 blob is byte-exact. words/ differs from the reviewed tree only in those 17 upstream word cards, each equal to its `61c2f522` blob; the nine 曜日 and ゆっくり edits leave front matter unchanged. The reviews were therefore not repeated. Gates, unit tests, links, reciprocal pairs, packages, the native witnesses, the spelling (Type) trial, the reverse screens, the reading projection and the local render were rerun on the merge. The four native witness outputs, the Type output and the reading projection are byte-identical to r5. The native word input differs only in the eight records whose exclusions changed, and the Type input only in the 17 upstream rows. The unit-test count rises from 541 to 546 with the five tests that #91 and #92 add. The local previews differ only in the content-version line and the base commit in links, which changes the screenshot bytes. Eight witness, Type and reverse-screen records hashed the checked-out `manifest.json`, which Git had written with CRLF line endings; the integration record binds that copy to the committed manifest. The [integration record](evidence/integration-r5i/record.json) and its [evidence index](evidence/integration-r5i/index.json) bind those results. The upstream edits were not reviewed in B237; their runtime hashes are verified only as preserved upstream blobs.

#91's exclusions also reshape the ties among deictic distractors that the word-quiz audit lists; reverting only those eight front-matter changes on the merge reproduces the r5 listing byte for byte. One new pair results: 麿 ("I; me (archaic); name suffix") can now be drawn as a wrong meaning choice for こっち ("this way"). Like the reviewed 麿 → こちら pair and the published 私 → こちら and こっち pairs, it overlaps the speaker-side "I" or "we" use that the こちら and こっち cards teach. No B237 reviewer saw this pair. It is not curated here; one decision for 私, 僕 and 麿 against こちら and こっち is left to the final reconciliation.

## Procedure exceptions

**correctness initial.** The reviewer ran in a child chat that started in autopilot mode, as the writer's own session was, and after sending each report it ended the turn through the task-completion tool with a short summary that restates the report. The writer's prompts asked for one report and did not set the child's mode. The summaries name the report they restate, add no verdict, and were sent after the reports, so they change nothing that was reviewed. The other two reviewers also ended their turns through that tool, with one-sentence summaries that the capture does not count as reports. It is recorded rather than hidden.

**correctness delta-r5.** The reviewer ran in a child chat that started in autopilot mode, as the writer's own session was, and after sending each report it ended the turn through the task-completion tool with a short summary that restates the report. The writer's prompts asked for one report and did not set the child's mode. The summaries name the report they restate, add no verdict, and were sent after the reports, so they change nothing that was reviewed. The other two reviewers also ended their turns through that tool, with one-sentence summaries that the capture does not count as reports. It is recorded rather than hidden.


## Findings and decisions

**keikou-two-readings — resolved.** At r3 words/馨香.md taught けいこう and named the other reading けいきょう, while the ledger rejected 駿馬 as 駿's support word because a card with two valid readings would accept only one in its reading and typing exercises. The correctness reviewer saw a conflict, and the consistency reviewer asked that the 駿馬 reason be stated as a comparison rather than a rule. The writer kept 馨香 (the reviewer's remedy b): no written form containing 馨 in the pinned JMdict carries a priority tag, whereas 優駿 (1955060) carries news2 and has one reading. r5 rewrites the 駿馬 reason as that comparison and says that two readings are not a rule on their own, ends 馨香's Meaning with "this card's reading and typing exercises use けいこう", and records in the mapping that no reading question offered けいきょう as a wrong choice and that the Type exercise, whose prompt shows けいこう, grades kana けいきょう Wrong. Accepting けいきょう (remedy a) would need an app change. Both reviewers accepted this at r5; the correctness reviewer relied on the writer's account of the harness rows, which the consistency reviewer read.

**trial-run-notes — optional.** Not applied. The Notes on 颯, 馨 and 魁 tell the learner why the card has no reading question and where its reading is practised, as the published notes on 邑, 錘 and 鞠 do. The reviewer accepted keeping them.

**keikou-second-example — resolved.** The second example on words/馨香.md was a sentence about the word (that 馨香 is also read けいきょう) rather than a use of it. r5 removes it and moves its content into Meaning instead of inventing a usage sentence; the remaining example is Digital Daijisen's quotation from 思出の記, now introduced as "The example". All three reviewers confirmed it at r5.

**shunshu-shunpu — resolved.** The スン row of kanji/駿.md said "Digital Daijisen also gives 駿州 and 駿府 (すんぷ) for the province of Suruga": 駿州 had no reading, and 駿府 is not the province. Digital Daijisen defines 駿州 as another name for Suruga and 駿府 as the seat of Suruga's provincial government, now Shizuoka City. r5 says so, adds すんしゅう, links both Weblio entries, and the ledger binds both clauses. The correctness reviewer checked the 駿府 entry live.

**kanjidic2-source-only — resolved.** The source-only rows for 駿 すぐ.れる and 魁 かしら now begin by saying that KANJIDIC2 lists the reading, as the ledger's evidence limits already did. The reviewer confirmed the KANJIDIC2 values at r5.

**exclusion-directions — optional.** No change. docs/content-format.md says that a declaration on either card excludes the direct pair both against the target and among chosen distractors, and that exclusions are symmetric but not transitive; 馨 declares 香 and 颯 declares 爽. The reviewer accepted this.

**shinjigen-sound-shifts — resolved.** No text change. The packet recorded only Shinjigen's sound-element markers, so the reviewer left the sound shifts on 颯 (リフ to サフ) and 魁 (クヰ to クワイ) UNVERIFIED. At r5 the reviewer read both Kanjipedia pages live, which give those shifts with 角川新字源 改訂新版 as the source, and found the cards faithful.

**maro-eyebrow-sense — optional.** No change. words/麿.md says that JMdict also gives the sense "a person with thin or shaved eyebrows", which the Japanese dictionaries checked here do not give, and that the article teaches the pronoun and the suffix. The reviewer confirmed the sense in JMdict 1525740 at r5; the statement about the other dictionaries is bounded by "checked here" and remains the writer's, not independently verified.

**maro-typing-hint — resolved.** The typing hint on words/麿.md, "Write 麿, not 麻呂", printed the answer on the Type prompt. r5's hint is "One kanji joining 麻 and 呂", following published hints that describe a kanji by its parts (森, 柳); the body sentence says the same. In the Type output only the eight hint cells of the 麿 rows change; 麿 stays Exact, まろ and マロ KanaOnly, and 麻呂, 丸, まる, 私 and 僕 Wrong. The writer rated the defect Medium rather than High, because it affects one card's spelling task, and fixed it all the same. At r5 the comprehensibility reviewer found that the hint no longer prints the answer and still tells the learner to write one kanji rather than 麻呂.

**yuusou-reading — resolved.** words/颯爽.md gave 字通's gloss 勇壮で快い without a reading, unlike every other Japanese phrase in the article. r5 adds (ゆうそうでこころよい), following JMdict 1539850 勇壮 and 1199970 快い.

**satsuzen-gloss — resolved.** kanji/颯.md named 颯然 (さつぜん) without a gloss. r5 says that Kanjipedia equates it with 颯颯 and links that Kanjipedia page; Digital Daijisen also lists the two words together. The correctness reviewer found the facts correct and suggested optional rewording (satsuzen-wording, below); the comprehensibility reviewer found the passage clear.

**satsuzen-wording — optional.** Not applied. The reviewer suggested punctuating the two-senses sentence on kanji/颯.md so that 颯然 cannot be taken for a third sense, with medium confidence that a learner might stumble on it. The comprehensibility reviewer, reading the same r5 text on the desktop and phone renders, found it clear and raised nothing, so the writer keeps the wording rather than freeze another revision for an optional change.

**houkei-gloss — resolved.** kanji/馨.md named 芳馨 (ほうけい) without a gloss. r5 adds 字通's gloss 芳香 (ほうこう), "fragrance", links the 字通 entry on Kotobank, and adds JMdict 1517760 (芳香) to the Metadata line (see W2). The correctness reviewer checked the 字通 entry live.

**kou-kyou-row — optional.** Not applied. The コウ row of kanji/香.md already names 馨香 and its other reading けいきょう, with 香 read キョウ, so a second mention in the キョウ row would repeat it. The reviewer accepted this at r5.

**lint-metadata-dispositions — resolved.** The failing hand-off lint and the strict metadata assertion are stated in the limits below and in acceptance.json, not described as passing.

**japan-derby — optional.** No change. words/優駿.md calls 東京優駿 the Japanese Derby; JMdict glosses it "Japan Derby; Japanese Derby". The reviewer said no change was needed.

**W1-native-receipts — resolved.** The ledger's parentBinding note spoke of four native receipts; a fifth, corrected stage was added in R2. r5's ledger says five; the bound hashes were already correct. The consistency reviewer found the corrected wording consistent with the five recorded stages.

**W2-houkou-metadata — resolved.** r4 (9d238bb7) added 字通's gloss 芳香 to kanji/馨.md without JMdict 1517760 on the Metadata line, and the metadata scanner reported it. r5 adds the ID and differs from r4 in nothing else; r4 was superseded before any review.

**whole-run-leads — resolved.** No change. Of the 19 whole-run gaps, nine name cited works (字通 on all five kanji cards and 説文解字) rather than taught vocabulary, and ten are inherited on retained cards. Substring hits such as 解字 inside 説文解字 and 本人 inside 柿本人麻呂 are not taught words. The consistency reviewer agreed that no new citation gap exists.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r5-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 11 of 128 draws on the parent, 9 on the candidate); no B237 member supplies リン. Its 15,488 unavailable draws, including the absent reading questions for 颯, 馨 and 魁, are not passes.

The [restricted pools](evidence/adjudication/r5-pool-boundary.json) and [Type comparison](evidence/adjudication/r5-revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. In the spelling exercise the two-kanji spelling 麻呂 grades Wrong against the requested 麿, whose hint asks for one kanji joining 麻 and 呂; kana けいきょう grades Wrong against 馨香, whose prompt shows けいこう; forms such as 颯々, 颯と, 馨り, 魁首 and 巨魁, and related words such as 爽快, 芳香, 駿馬, 競走馬 and 首謀者, grade Wrong against the requested words, and the requested readings in kana grade KanaOnly. Hints describe the requested form but do not change grading. From r3 to r5 the four selectors and the literal trial are byte-identical, and the Type output differs only in the eight hint cells of the 麿 rows. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r5-historical-classification.json) and [citation delta](evidence/adjudication/r5-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (11 errors, 15 warnings): eight errors reject the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits, on 颯, 馨, 駿 and 魁, two are reading-row gaps inherited on retained 優, and one rejects retained 麻's `compound` classification. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,439 required reciprocal pairs constitutes overall N1 completion or public delivery.
