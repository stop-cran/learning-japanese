# B234 review and reconciliation: 諒・輔・迪・遥

Reviewed snapshot `3f8ddf7c99403dbcdf172a81267c5ffe1ead3f5e`, content version `ea4f5d06bc43072d`, a child of public `main` at `16a739383572541779839c503c0ba6d8b900635e`, which did not move while the batch was selected, drafted and reviewed. The reviewers reviewed `59230ef08293e50b4af071d2c73f55407a789032` (r4) in full, compared `54674d5942860b09df944a2ac82d366fa4cd5b12` (r5) with it, and confirmed `3f8ddf7c99403dbcdf172a81267c5ffe1ead3f5e` (r6), whose only change from r5 is one sentence in the batch ledger. Earlier freezes r1 to r3 were machine-checked but not reviewed. After the reviews closed, integrated snapshot `b1be3e2d1f894d93935f2a5b4dcab71b520e66a4` (content version `3b4d02610b8993f5`) merges `main` at `c444fdca62d86e4cb1d6ce25cc7a0155ee7f7bc3`; see [Integration with newer main](#integration-with-newer-main). Review closure is not delivery; private draft ancestry is not published.

Practise 諒's リョウ through 諒とする (りょうとする, to accept something as reasonable) and 迪's テキ through 啓迪 (けいてき, enlightening guidance). 輔 and 遥 have no reading question: in a practice set with 簿 or 陶, their readings ほ and よう would be offered as wrong choices although Kanjipedia gives 簿 the reading ホ and 陶 the reading ヨウ, and 遥's はるか question would offer とおい and ながい, which Kanjipedia gives for 遥 itself. Their readings stay on the cards, and the words 輔翼 (ほよく, aid), 遥か (はるか, far away; by far) and 遥拝 (ようはい, worshipping from afar) keep their own reading exercises. The five support words are new, unlevelled identities, and the eight word-kanji pairs, including retained 啓 (啓迪), 翼 (輔翼) and 拝 (遥拝), link in both directions.

赳 was investigated with this window and is held: its family in the pinned JMdict is empty. That is not a claim that any reading of 赳 is invalid.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/諒.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/輔.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/迪.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/遥.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/諒とする.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/啓迪.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/輔翼.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/遥か.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/遥拝.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/啓.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/拝.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/翼.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On r5 each received its own findings, the actual diff and the unchanged-file bindings; on r6 each received the one-line ledger diff and the bindings showing that no article, stroke file or manifest changed. The final cells come from the r6 reports. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r5](reports/correctness-delta-r5-1.md), [confirm-r6](reports/correctness-confirm-r6-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r5](reports/consistency-delta-r5-1.md), [confirm-r6](reports/consistency-confirm-r6-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r5](reports/comprehensibility-delta-r5-1.md), [confirm-r6](reports/comprehensibility-confirm-r6-1.md).

## Integration with newer main

After the r6 confirmation rechecks, `main` gained three signed owner commits, pushed directly without a pull request. `01a96ea5` adds pointers to the writing-system series in word cards and articles and fixes a stale fragment in くらい, だけ and ばかり; `250f9d01` rewords the kana-table instructions in `articles/japanese-verb-foundations.md` and labels the long-o links on four word cards; the merge `c444fdca` joins them with `16a73938`. Together they change 42 word cards, 6 articles and `manifest.json`. None of these paths is a B234 path, every changed word card keeps its front matter, and the CI run on `c444fdca` passed. The writer merged `main` at `c444fdca` into the confirmed snapshot as `b1be3e2d`, re-rooted the membership and progress records, recorded the merge in the progress record's integration entry and regenerated the manifest.

At `b1be3e2d` the kanji/ and strokes/ trees equal the confirmed `3f8ddf7c` trees, and every reviewed B234 blob is byte-exact. words/ and articles/ differ from the confirmed tree only in those 48 upstream paths, each equal to its `c444fdca` blob. The reviews were therefore not repeated. Gates, unit tests, links, reciprocal pairs, packages, the native witnesses, the spelling (Type) trial, the reverse screens, the reading projection and the local render were rerun on the merge. The native, Type and projection outputs are byte-identical to r6, and the word witness and Type input records differ only in the hashes of the 42 upstream word cards. The local previews differ only in the content-version line and the base commit in links, which changes the screenshot bytes. The [integration record](evidence/integration-r6i/record.json) and its [evidence index](evidence/integration-r6i/index.json) bind those results. The upstream edits were not reviewed in B234; their runtime hashes are verified only as preserved upstream blobs.

## Procedure exceptions

**consistency delta-r5.** The writer's delta-r5 prompt to the consistency reviewer asked for the report "as your final chat reply" instead of a send_session_message call, so the reviewer ended its turn with the report as its final message and sent nothing. The execution record binds that report by its assistant-message event and hash, and the closure times it by that event. The reviewer made one call per response with no overlaps and had read every file on the shared read list in full before the message. It was not asked to resend, because by then the comprehensibility recheck had started, and a resend would have broken the serial order of the reviews. The deviation is the writer's and is recorded rather than hidden; the confirmation prompts asked for a send_session_message call.


## Findings and decisions

**jiu-hold-reason — resolved.** Ledger only; no learner card changes. At r4 the hold reason for 赳 said Digital Daijisen has no heading for it on Weblio, but the bound Weblio capture has Digital Daijisen's kanji item きゅう【×赳】 with the reading キュウ and the example 赳赳. r5 rewrote the reason, and the delta recheck found that the new wording put 赳赳 in Kanjipedia's Shinjigen account, while on Kanjipedia 赳赳 is the example in the meaning section and the Shinjigen account gives only the character's components. r6 says 赳赳 "is given in 字通's entry for 赳, in the meaning section of Kanjipedia's page for 赳 and as an example in Digital Daijisen's kanji item きゅう【×赳】 (［音］キュウ)", and that Weblio's Digital Daijisen has no word heading for 赳赳. The reviewer confirmed it at r6. 赳 stays held because its family in the pinned JMdict is empty; that is not a claim that any reading of 赳 is invalid.

**ryou-to-suru-register — resolved.** Raised independently by two facets. The card's tag `formal` is not shown on the page, and the prose never said that 諒とする is formal. Distinctive meaning in words/諒とする.md now adds: "諒とする is formal and is a word to recognize when reading: the dictionary examples above concern a formal proposal and an imperial rescript, and JMdict does not mark it as common. To accept something in everyday speech or at work, 了承する and 承知する are the usual words." JMdict 1553300 has no priority tag, and 了承 (1606280) and 承知 (1349480) carry ichi1. No dictionary register label was found, so the sentence states what the examples show rather than citing a label. Both reviewers resolved it at delta-r5.

**yoku-help-sense — resolved.** How the kanji combine in words/輔翼.md now says that Kanjipedia and Digital Daijisen also give 翼 the sense "to help" (たすける), as in 扶翼, so the learner sees that 翼 contributes a help sense of its own, not only a wing metaphor. The reviewer confirmed it against Kanjipedia, Digital Daijisen and JMdict 1691010 扶翼.

**kyuujou-youhai-note — withdrawn.** Not added. No bound dictionary capture covers 宮城遥拝 or 遥拝所; the only page found was an encyclopedia article without citations, and a historical claim without a cited dictionary source is not added. Both reviewers accepted the decline.

**haruka-common — resolved.** words/遥か.md now says "JMdict marks it as a common word that is usually written in kana, so you will often see はるか." Entry 1546930 has ichi1, news2 and nf39 on both 遥か and はるか and marks both senses as usually written in kana. The reviewer confirmed it.

**daifu-tayuu — withdrawn.** Not changed. The フ row of kanji/輔.md uses 大輔 たいふ to show 輔's フ (タイ + フ). JMdict 2830349 also reads 大輔 たゆう, which does not divide into 輔's listed readings, so naming it in that row would blur what the row shows. The card has no reading question at all (the Notes give the collision with 簿 as the reason), so no たすける question is withheld separately, and the たす.ける row already says JMdict lists 輔ける as a rarely used spelling of 助ける. The reviewer accepted the decline.

**r4-unverified-residuals — resolved.** No text change. The delta evidence supplied short clauses from hashed captures for the seven residuals: the Nikkoku 1881 rescript example for 諒とする; the Nikkoku 天柱集 (about 1348) example and the 書経 citation for 啓迪; Shinjigen's weighing-the-other's-meaning account of 諒; 字通's まことに and さとる for 諒; 字通's cart-wood view of 輔; Digital Daijisen's 逍遥 example; and Kanjipedia's tread, advance and arrive senses of 迪. The reviewer accepted all seven at delta-r5.

**meaning-neighbours — resolved.** Each observation was checked against the displayed titles. 教授 includes "instruction", 応援 "support", and とっくに "long ago", so each overlaps the new word's taught sense. The writer also checked the other displayed titles and published neighbours' own lists (補佐, 崇拝, 教授, とっくに, 応ずる and 承る) and added direct overlaps: 諒とする +応ずる, 承る, 嘉納, 許諾, 分かる; 啓迪 +案内, 教授, 教育; 輔翼 +手伝い, 手伝う, 世話, 支える, 応援, 守る, 天佑, おかげ; 遥か +とっくに; 遥拝 +お参り, 祭る; and on the kanji, 輔 +丞, 匡, 陪, 諒 +肯 and 迪 +率, each named in the card's Notes. The kanji meaning check covers 32 declared pairs and the word check 40, each with 0 violations, and every new pair is exercised in the partial arms. The exclusions are quiz guards, not claims that the words are synonyms. Both reviewers accepted them at delta-r5.

**ritsuryou-and-ho-contrast — resolved.** kanji/輔.md now glosses the ritsuryō system as "the government of ancient Japan based on Chinese-style law codes" (JMdict 1551190 律令 and 1738990 律令制) and adds "補 has 衣 (written 衤) on the left instead of 車, with the same 甫 on the right." Both reviewers confirmed it.

**you-glyph-cue — withdrawn.** Not added. The number of dots on 辶 and the shape of the top component vary by font, so a stroke-shape cue could contradict what a learner sees, and no bound source gives a component breakdown of 遥 and 遙. The stroke counts (12 and 14) and the typing hints already distinguish the forms. The reviewer accepted the decline.

**ryou-compound-readings — resolved.** Meaning and origin in kanji/諒.md now reads "諒解 (りょうかい), 諒察 (りょうさつ) and 諒恕 (りょうじょ)", matching JMdict 1553310, 1614990 and 2832537. Both reviewers confirmed it.

**yoku-naritachi — optional.** Not applied. kanji/翼.md is retained text outside B234's changes, and the reviewer called a citation of Kanjipedia's Shinjigen account of 翼 an optional later improvement, not a B234 defect.

**whole-run-leads — resolved.** No change. The five new whole-run leads name cited sources, 字通 on all four kanji cards and the classical 春秋左氏伝 on 輔, not taught vocabulary, so no support entries are added for them. The substring leads (唇歯 in 唇歯輔車, 春秋 in 春秋左氏伝, 助け in 助ける, 見す in 拝見する and 郊外 inside the 逍遥 example) are not independently taught words, and the retained 啓/拝啓 lead is inherited. The consistency reviewer agreed.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r6-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 15 of 128 draws on the parent, 8 on the candidate); no B234 member supplies リン. Its 14,720 unavailable draws, including the absent reading questions for 輔 and 遥, are not passes.

The [restricted pools](evidence/adjudication/r6-pool-boundary.json) and [Type comparisons](evidence/adjudication/r5-revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. In the spelling exercise the other spellings 補翼, 遙か and 遙拝, the related words 了承, 承知, 啓発, 指導, 扶翼, 補佐, 参拝 and 拝む, and the single kanji grade Wrong against the requested words, and kana answers grade KanaOnly; hints name the requested form but do not change grading. From r4 to r5 the kanji- and word-reading selectors, the Type output and the literal trial are byte-identical, and the kanji- and word-meaning selectors differ because of the added exclusions. From r5 to r6 [every output](evidence/adjudication/r6-revision-comparison.json) is byte-identical. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r6-historical-classification.json) and [citation delta](evidence/adjudication/r6-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (7 errors, 3 warnings): every error rejects the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,407 required reciprocal pairs constitutes overall N1 completion or public delivery.
