# B240 review and reconciliation: 勺・只

Reviewed snapshot `c7413dddc70027ccc3cd87da6c906fac3ea5d995`, content version `695d362adbef3ffd`, a child of public `main` at `bd649f2008fc9d48be8883d065ffb434cf2656df`, the B239 checkpoint. The three reviewers reviewed `48fe19a6a4036a0a7004b32925c8070e9ae2eec9` (r1) in full, then compared r2 `3854bd0e0c965b4deebee32a37d5f38088763315` with r1 and r3 with r2. No freeze was superseded before review, and public `main` did not move while the batch was selected, drafted and reviewed, so there is no integration merge. Review closure is not delivery; private draft ancestry is not published.

勺 and 只, the two rows B204 held for reading collisions, are taught for recognition. Each card keeps its readings visible and stays in the meaning quiz but has no reading question. With reading questions, 勺's しゃく question offered せき, a reading the dictionaries give for the unit 勺, against cards read セキ, and 只's ただ question offered しばらく, a reading 字通 quotes for 只, against 暫; B204 had also found the 只 card offering ただ against the questions of retained 但 and 徒. The progress record gives the screens. The support words show シャク through 一勺 (いっしゃく, one shaku, about 18 ml) and ただ through 只今 (ただいま, I'm home!; now; just now; right away); 只's シ is source-only. The four word-kanji pairs, including retained 一 and 今, link in both directions. In the typing exercise, the eight retained cards whose prompts fit a sense of 只今 (今, 現在, さっき, 先程, すぐに, 早速, まもなく and 直) accept it as an alternative. The reverse does not hold, because 只今's prompt also names the greeting.

只今 carries the priority tag ichi1. No written form containing 勺 in the pinned JMdict carries a priority tag; 一勺 is untagged, and it cites the *Seisenban Nihon Kokugo Daijiten* under the B221 dictionary fallback, with a dated note on where Digital Daijisen was checked. These are editorial choices from the recorded sources, not a frequency ranking.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/勺.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/只.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/只今.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/一勺.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/一.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/今.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/さっき.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/すぐに.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/ただ.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/まもなく.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/今.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/先程.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/早速.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/現在.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/直.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On each recheck the reviewer received its own findings, the actual diff and the unchanged-file bindings. The final cells come from the delta-r3 reports. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r2](reports/correctness-delta-r2-1.md), [delta-r3](reports/correctness-delta-r3-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r2](reports/consistency-delta-r2-1.md), [delta-r3](reports/consistency-delta-r3-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r2](reports/comprehensibility-delta-r2-1.md), [delta-r3](reports/comprehensibility-delta-r3-1.md).

## Procedure exceptions

**correctness delta-r2.** The reviewer ran in a child chat that started in autopilot mode, as the writer's own session was, and after sending its report it ended the turn through the task-completion tool with a summary that restates the report. The writer's prompts asked for one report and did not set the child's mode. The summary names the report it restates, adds no verdict, and was sent after the report, so it changes nothing that was reviewed. It is recorded rather than hidden. Every B240 review stage ended the same way; the other seven summaries named no verdict or coverage cell, so the capture did not classify them as reports.

**correctness delta-r3.** The reviewer ran in a child chat that started in autopilot mode, as the writer's own session was, and after sending its report it ended the turn through the task-completion tool with a summary that restates the report. The writer's prompts asked for one report and did not set the child's mode. The summary names the report it restates, adds no verdict, and was sent after the report, so it changes nothing that was reviewed. It is recorded rather than hidden. Every B240 review stage ended the same way; the other seven summaries named no verdict or coverage cell, so the capture did not classify them as reports.

## Findings and decisions

**shaku-shinjigen-attribution — resolved.** At r1 kanji/勺.md said that Kanjipedia's Shinjigen account calls 勺 a pictograph of a ladle scooping something up. The correctness reviewer found that the packet's capture of the Shinjigen note showed only the ladle shape, and that the scooping detail matched Nipponica. That capture was truncated; the complete Shinjigen paragraph, from the same raw response, describes a ladle with something scooped into it. From r2 the card says exactly that, and the packet carries the complete paragraph. At r2 the correctness reviewer opened the live Kanjipedia page, found the wording faithful and withdrew the premise that came from the truncated capture; the consistency reviewer found it consistent.

**isshaku-sense-order — resolved.** At r1 words/一勺.md called the ladle-scoop sense "older", which the Seisenban Nihon Kokugo Daijiten does not say; one of its two citations is from 1911–13. From r2 the card says only that the dictionary lists that sense of 一勺 first. The correctness reviewer confirmed the fix at r2.

**tada-particle-verification — resolved.** The correctness reviewer could not verify, from the truncated capture, that Shinjigen calls 只 a particle added at the end of a phrase. The complete Shinjigen paragraph says so; from r2 the packet carries it, and at r2 the reviewer opened the live Kanjipedia 只 page and verified the clause. The card text was already correct and did not change.

**tada-rare-spellings — resolved.** At r1 words/ただ.md named only 只 and 唯 as kanji spellings. From r2 it names 只, 唯, 徒 and 但 as rare kanji forms of the same JMdict entry 1538900, with JMdict's sense-local note that 只 is used especially for free of charge and 但 for the conjunction, and keeps its caution that this is not an absolute spelling boundary. This matches the 只 card's note on 但 and 徒. Both reviewers found it accurate at r2.

**isshaku-tsubo-example — optional.** The reviewer suggested writing 一坪 in the second 一勺 example to parallel 一合 in the first. Not changed: both forms are natural and the arithmetic is right; the reviewer accepted the decline at r2.

**roha-register — resolved.** At r1 kanji/只.md said that 只 is jokingly called ろは. From r2 it says colloquially, which follows Digital Daijisen's label. The correctness and comprehensibility reviewers confirmed it at r2.

**tadachini-exclusion — optional.** The reviewer asked whether 直ちに should be excluded from accepting 只今 only because its Type prompt shows the reasoning tag, while 早速 accepts it. Kept as designed: the content format judges the whole displayed clue, and that tag points to 直ちに's sense of a direct consequence, which 只今 does not have. The reviewer accepted the rationale at r2.

**reasoning-tag-wording — resolved.** The comprehensibility reviewer suggested saying that 直ちに's prompt includes a reasoning tag, for learners who do not know where tags appear. From r2 words/只今.md says so. The reviewer confirmed it at r2.

**yuu-outdated-spelling — resolved.** From r2 kanji/勺.md adds that JMdict marks the spelling of the unit with 夕 as outdated (entry 1324100). Both reviewers confirmed it at r2.

**type-ablation — resolved.** The r1 Type comparison removed only the declarations of the two new words, which declare none, so its two stages were identical and did not show the effect of the eight retained typing_alternatives: [只今] declarations. The writer added a retained-declaration ablation that removes exactly those eight declarations from the installed content and adds ただいま probes: in 71 cases per stage, 只今 grades Alternative with the declarations and Wrong without them on each of the eight cards, ただいま grades KanaOnly matched to 只今 with them and Wrong without them, and the other 55 cases are unchanged. No article changed for this finding. The consistency reviewer found E1 resolved at r2 and judged KanaOnly for ただいま correct partial recall of the accepted alternative.

**shikan-gloss-and-shi-row — resolved.** At r1 kanji/只.md mentioned 只管 in Meaning and origin without a reading or gloss, and listed it in the シ row although JMdict reads it only ひたすら. From r2 the first mention reads 只管 (ひたすら, "single-mindedly", a rare spelling read as a whole word), and the シ row cites 只管打坐 (しかんたざ) and the archaic 只今 (しこん), which 字通 gives with a line by Li Bai, while saying that the 只今 word card teaches ただいま. The ledger's シ disposition cites JMdict 2135780 and 1880250. The three reviewers confirmed the fix at r2; the consistency reviewer noted that it also removes a misleading association its own r1 verdict had not flagged.

**isshaku-titles — resolved.** At r1 words/一勺.md named 空華集 and Mori Ōgai's 雁 without readings, and did not say how that novel's 一杓 is read. From r2 it gives 空華集 (くうげしゅう) and 雁 (がん, "wild goose") and says that the novel writes the word 一杓, read いっしゃく. The two title readings are cited to Yamakawa's Nihonshi Shōjiten and Digital Daijisen on the card's Dictionary line, and the reading of 一杓 to the Seisenban's ruby. Both reviewers confirmed the fix at r2.

**ichi-contraction — resolved.** At r1 words/一勺.md said that いち shortens to いっ before the next sound, which would wrongly predict いっごう for 一合. From r2 it says that before k, s, t and p sounds いち often shortens to いっ, as here and in 一斗 (いっと), and to compare 一合 (いちごう), which agrees with the retained 一 card. The three reviewers confirmed it at r2.

**tadaima-typing-layout — resolved.** At r1 the typing paragraph of words/只今.md was a single dense block on a phone, and several words had no inline reading, so 直ちに could be misread as じきに. From r2 it has a lead sentence, four bullets grouped by time sense with inline readings for every card, a short paragraph on direction and non-interchangeability, and a separate paragraph on the three words that do not accept 只今, with ただちに and いまに. No declaration changed. The three reviewers confirmed it at r2, the comprehensibility reviewer on the 390-pixel render.

**gou-milliliters — optional.** The reviewer suggested stating that one 合 is about 180 ml on kanji/勺.md. Not added: the card gives a tenth of a 合 as about 18 ml, from which the size of a 合 follows, and the 一勺 card's first example states the ratio. The reviewer accepted this at r2.

**tadaima-bullet-senses — optional.** The reviewer noted that the bullets "right away" and "soon" correspond to one dictionary sense, the very near future, and suggested saying so. Not changed: the bullets group the retained cards by the near-synonym each matches, the meaning paragraph names the senses, and JMdict's sense 4 itself glosses both. The reviewer accepted the decline at r3.

**shi-row-jmdict-gloss — optional.** The reviewer suggested noting JMdict's gloss "just now" for the archaic 只今 しこん beside 字通's "now". Not changed: the row attributes "now" to 字通, and JMdict 1880250 is cited on the card's Metadata line and in the ledger's シ disposition. The reviewer accepted the decline at r3.

**W1-kumu-metadata-id — resolved.** kanji/勺.md directs the learner to the everyday verb 汲む, but its Metadata line did not list 汲む's JMdict entry 1229610, as other cards do for words they direct the learner to (B223 幸い, B226 織り, B228 長い, 干し肉 and 修理). The batch-137 citation scanner reported the omission in the r1 and r2 gate runs, but the writer did not reconcile that lead until after the r2 reviews; the context report built then lists it as a pending author fix at r1 and r2 and as resolved at r3. r3 adds the ID; nothing else changed, and the ledger and the Type output are byte-identical to r2. The three reviewers rechecked r3 against r2 and found it correct and clean; the scanner no longer reports it. The two remaining scanner leads name 字通, the dictionary cited for a formation account, which is a named work and not a vocabulary item. The consistency reviewer read the raw r2 and r3 scanner outputs and confirmed both points.

**W2-correctness-r3-capture — resolved.** The first capture of the correctness delta-r3 report was bound to the initial-review receipt instead of the delta-r2 receipt, so it spanned the delta-r2 and delta-r3 turns and recorded four reports. It was set aside unchanged and the report was captured again with the delta-r2 receipt as its prior. The archived receipt is the second capture; its report 1 is byte-identical to report 3 of the set-aside capture.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r3-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision is inherited and occurs on the published parent and on the candidate alike: retained 竜's りゅう question offered its protected reading りん in 7 of 128 N1-pool draws on both, and retained 錯's さく question offered そ or おく in 4 of 128; eight 竜 pairs and fourteen 錯 pairs, which show two options, offered a protected reading in every draw. The two members form no reading question. The trial's 12,544 unavailable draws are not passes.

The [restricted pools](evidence/adjudication/r3-pool-boundary.json), the [retained-declaration ablation](evidence/native/type-retained-ablation-report.json) and the Type comparisons of [r2 with r1](evidence/adjudication/r2-from-r1-revision-comparison.json) and [r3 with r2](evidence/adjudication/r3-from-r2-revision-comparison.json) separately test selected reading keys and spelling grades. In the spelling exercise 只今 grades Alternative against each of the eight retained cards and Wrong against them once their declarations are removed; typing ただいま there grades KanaOnly, partial recall matched to the accepted alternative. 只今 grades Wrong against 直ちに, もうすぐ and 今に, and 今, さっき and すぐに grade Wrong against 只今. Between revisions the Type output, the selector outputs and the complete literal reading output are byte-identical. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r3-historical-classification.json) and [citation delta](evidence/adjudication/r3-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (2 errors, 23 warnings): both errors reject the `pictograph` and `compound` structure tags that the current [content format](../../content-format.md) permits, on 勺 and 只, and the warnings concern fields B240 did not change: retained 一 and 今 are outside the N1 source index and declare no quiz reading lists (six warnings), and seventeen retained word articles, まもなく among them, have a Dictionary line without a JMdict entry ID or no Dictionary line. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,457 required reciprocal pairs constitutes overall N1 completion or public delivery.
