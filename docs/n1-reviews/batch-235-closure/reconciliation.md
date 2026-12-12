# B235 review and reconciliation: 遼・邑・郁・銑・錘

Reviewed snapshot `2082185e3ef578a18e740e98d86f69454aa8dec6`, content version `a38218bd26af2e92`, a child of public `main` at `929b7783ccad87f4aac36b58698778c085eeb65a`, which did not move while the batch was selected, drafted and reviewed. The reviewers reviewed `9a74cbf81320f539a4983677e2e48111010cec4f` (r2) in full and compared `2082185e3ef578a18e740e98d86f69454aa8dec6` (r3) with it. The earlier freeze r1 was machine-checked but superseded by a writer fix before any review. Review closure is not delivery; private draft ancestry is not published.

Practise 遼's リョウ through 遼遠 (りょうえん, far distant; remote), 郁's イク through 郁郁 (いくいく, richly fragrant; culturally flourishing) and 銑's セン through 銑鉄 (せんてつ, pig iron). 邑 and 錘 have no reading question: in a practice set with a kanji such as 王, 央 or 往, the reading おう would be offered as a wrong choice although Kanjipedia gives 邑 the reading オウ, and with 対, 追 or 椎, つい would be offered although 字通 gives 錘 the reading ツイ. Their readings stay on the cards, and the words 都邑 (とゆう, towns; a city) and 紡錘形 (ぼうすいけい, spindle shape) keep their own reading exercises. The five support words are new, unlevelled identities, and the ten word-kanji pairs, including retained 遠 (遼遠), 都 (都邑), 鉄 (銑鉄), and 紡 and 形 (紡錘形), link in both directions.

The support candidate 紡錘 was not added: JMdict also reads it つむ, which the retained 積む and 摘む would supply as a wrong choice in its reading question.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/遼.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/邑.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/郁.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/銑.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/錘.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/遼遠.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/都邑.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/郁郁.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/銑鉄.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/紡錘形.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/形.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/紡.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/遠.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/都.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/鉄.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On r3 each received its own findings, the actual diff and the unchanged-file bindings. The final cells come from the delta-r3 reports. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r3](reports/correctness-delta-r3-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r3](reports/consistency-delta-r3-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r3](reports/comprehensibility-delta-r3-1.md).

## Procedure exceptions

**correctness initial.** The reviewer ran in a child chat that started in autopilot mode, as the writer's own session was, and after sending its report it ended the turn through the task-completion tool with a short summary that restates the report. The writer's prompt asked for one report and did not set the child's mode. The summary names the report it restates, adds no verdict, and was sent after the report, so it changes nothing that was reviewed. The other two reviewers did not do this. It is recorded rather than hidden.

**correctness delta-r3.** The reviewer ran in a child chat that started in autopilot mode, as the writer's own session was, and after sending its report it ended the turn through the task-completion tool with a short summary that restates the report. The writer's prompt asked for one report and did not set the child's mode. The summary names the report it restates, adds no verdict, and was sent after the report, so it changes nothing that was reviewed. The other two reviewers did not do this. It is recorded rather than hidden.


## Findings and decisions

**ryouen-written-texts — resolved.** At r2 the Distinctive meaning section of words/遼遠.md said that the dictionary examples of 遼遠 all come from written texts, but the card's first two examples are the dictionaries' own short phrases with 前途遼遠 (Kanjipedia's and Digital Daijisen's). r3 says "Apart from their own short examples with 前途遼遠, the dictionaries quote 遼遠 from written works"; the quotations are Miyake Setsurei's 真善美日本人 (Digital Daijisen) and the diary 兵範記 of 1167 (Seisenban Nihon Kokugo Daijiten). The reviewer confirmed it at delta-r3, and the other two facets found no regression.

**ryouen-repeat — optional.** Not applied. The new sentence names 前途遼遠 twice; the second mention tells the learner which set phrase to recognize, and the reviewer offered the rewording as optional.

**you-sui-withheld-readings — resolved.** The Notes of kanji/邑.md and kanji/錘.md now end "...would offer おう as a wrong choice even though it is a reading of 邑" and "...would offer つい as a wrong choice even though it is a reading of 錘", so the learner sees why those questions are withheld. Kanjipedia gives 邑 オウ; 字通 and Kanjipedia's account of the sound give 錘 ツイ. All three facets confirmed it.

**sen-shuowen — resolved.** kanji/銑.md called the Shuowen Jiezi "the oldest Chinese character dictionary", a ranking that earlier word lists contest. r3 says "the ancient Chinese dictionary *Shuowen Jiezi* (説文解字, せつもんかいじ)", the wording already published on 苑, 莞, 蓮 and 蒼; 字通's entry quotes the 説文 for metal with a lustre.

**sentetsu-common — optional.** No change. JMdict marks 銑鉄 news2 and spec2, but the card makes no claim about how common the word is. The reviewer accepted the no-change.

**prompt-declarations-label — resolved.** The writer's correctness prompt placed the rejected support candidate 紡錘 in 04-declarations.json; it is in 06-publisher-evidence.json under rejectedSupportCandidates. The reviewer found it there. The consistency prompt was corrected before that review started; the comprehensibility prompt did not name the file. No card text was affected.

**r2-residuals — resolved.** No text change. The reviewer had checked two points only through publisher notes: 字通's statement that 郁 was first the name of a place and that its senses are borrowed from same-sound characters, and the Shinjigen and 字通 accounts of 邑 as a walled area with a seated person that became 巴. The delta evidence supplied short clauses from hashed captures, and the reviewer accepted both at delta-r3.

**exclusion-breadth — optional.** No change in B235. Some exclusions are broader than synonymy (錘 with 柾 and 檀, 紡錘形 with shape words, 銑鉄 with metalworking words); the cards describe them as overlapping titles, not synonyms, and the exclusions are deliberately conservative quiz guards. The reviewer accepted the no-change and left any narrowing to a later editorial pass.

**ikuiku-adverb — withdrawn.** Not added. The captured dictionaries give no modern adverbial example of 郁郁と: Kanjipedia's are 郁郁とした and 郁郁たる, Digital Daijisen's are from Setsurei and the set phrase with 青々, and the Seisenban's adverbial examples come from 16th-century classical texts (1520 and 1525). Adding one would mean inventing a modern collocation or a classical sentence; the card keeps the labels and 郁郁とした. The reviewer accepted the decline.

**to-entry-singular — resolved.** The word-pair note on the Dictionary line of kanji/都.md now says "entry 1653850", as on 射, 玉, 笛 and 薄, and the ledger records the same text.

**tengu-gloss — resolved.** words/都邑.md now glosses the tengu in 天狗の礫 as "a red-faced, long-nosed goblin said to live deep in the mountains", following JMdict 1438850 ("red-faced and long-nosed goblin said to reside deep in the mountains"), and its Dictionary line cites that entry. There is no 天狗 card, so the gloss adds no link.

**whole-run-leads — resolved.** No change. Of the eight new whole-run leads, six name cited works (字通 on all five kanji cards and 説文解字 on 銑) rather than taught vocabulary, and two (都邑 1653850 on 都's Dictionary line and 紡錘形 1710680 on the wrapped second line of 形's Sources note) are present on lines the scanner does not read, as at B230. 遼's Metadata line was extended at r2 with 遠い 1177800 and 契丹 2714430. The consistency reviewer agreed that no new citation gap exists.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r3-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 8 of 128 draws on the parent, 9 on the candidate); no B235 member supplies リン. Its 19,840 unavailable draws, including the absent reading questions for 邑 and 錘, are not passes.

The [restricted pools](evidence/adjudication/r3-pool-boundary.json) and [Type comparison](evidence/adjudication/r3-revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. In the spelling exercise the iteration-mark spelling 郁々 grades Wrong against the requested 郁郁, whose hint asks the learner to repeat 郁 without 々; related words, single kanji, shorter compounds and inflected forms such as 遼遠な grade Wrong against the requested words, and kana answers grade KanaOnly. Hints name the requested form but do not change grading. From r2 to r3 the four selectors, the Type output and the literal trial are byte-identical. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r3-historical-classification.json) and [citation delta](evidence/adjudication/r3-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (14 errors, 17 warnings): nine errors reject the documented optional `phonetic` field or the `phonetic-compound` and `compound` classifications that the current [content format](../../content-format.md) permits, and five are reading-row gaps inherited on retained 形, 遠 and 都. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,417 required reciprocal pairs constitutes overall N1 completion or public delivery.
