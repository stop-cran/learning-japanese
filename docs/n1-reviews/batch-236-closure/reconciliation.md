# B236 review and reconciliation: 阿・霞・靖・鞠・頌

Reviewed snapshot `445b979a495bebb5d86999a7a76eb881cb1a739e`, content version `670153e877b5ae14`, a child of public `main` at `b4c3a210c112314c51c0a3b18c2c7bb7c4770ee7`, which did not move while the batch was selected, drafted and reviewed. The reviewers reviewed `3cd7535f5e9e4034009e0940f75f41b3a73ccaed` (r2) in full and compared `445b979a495bebb5d86999a7a76eb881cb1a739e` (r3) with it. The earlier freeze r1 was machine-checked but superseded by a writer fix before any review. Review closure is not delivery; private draft ancestry is not published.

Practise 阿's ア through 阿鼻叫喚 (あびきょうかん, agonizing cries; pandemonium), 霞's かすみ through the word 霞 (かすみ, haze; spring mist) and 頌's ショウ through 頌春 (しょうしゅん, a written New Year greeting). 靖 and 鞠 have no reading question. 靖's only linked word, 靖国神社 (やすくにじんじゃ, Yasukuni Shrine), reads 靖 as やす, which KANJIDIC2 does not list, and the spelling 靖国 can be read either せいこく or やすくに. For 鞠, the reading question for 球 offered まり as a wrong choice although JMdict lists 球 as an irregular spelling of まり, and 鞠's own question offered readings that 字通 and Digital Daijisen give for 鞠, such as しらべる and つぐ. Their readings stay on the cards, and the words 靖国神社 and 手鞠 (てまり, temari; a thread-wound ball) keep their own reading exercises. The five support words are new, unlevelled identities, and the thirteen word-kanji pairs, including retained 鼻, 叫 and 喚 (阿鼻叫喚), 国, 神 and 社 (靖国神社), 手 (手鞠) and 春 (頌春), link in both directions.

The support candidate 靖国 was not added: JMdict has two entries for that spelling, せいこく (pacifying the nation) and やすくに (short for Yasukuni Shrine), so a 靖国 card would show a spelling with two valid readings while its reading and typing exercises accept one.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/阿.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/霞.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/靖.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/鞠.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/頌.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/阿鼻叫喚.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/霞.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/靖国神社.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/手鞠.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/頌春.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/叫.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/喚.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/国.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/手.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/春.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/毬.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/社.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/神.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/鼻.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On r3 each received its own findings, the actual diff and the unchanged-file bindings. The final cells come from the delta-r3 reports. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r3](reports/correctness-delta-r3-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r3](reports/consistency-delta-r3-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r3](reports/comprehensibility-delta-r3-1.md).

## Findings and decisions

**abikyoukan-novels — resolved.** At r2 the Distinctive meaning section of words/阿鼻叫喚.md said that 四字熟語を知る辞典 quotes the word "in novels about an atomic bombing and an air raid". Ibuse's 黒い雨 is about Hiroshima, but Agawa's 雲の墓標 is about student naval aviators who become special-attack pilots; only the quoted passage describes a B-29 raid. r3 says it "quotes it from two novels, in passages describing the atomic bombing of Hiroshima and a B-29 air raid", and the ledger binds the dictionary's own clauses about the Hiroshima residents and the Usa naval air unit under the same capture hash. The reviewer confirmed it at delta-r3, and the other two facets found no regression.

**yasukuni-gokoku — resolved.** At r2 the Synonyms section of words/靖国神社.md said that 護国神社 names the shrines that Mypedia says were "set up" in each prefecture from 1939, which suggests new foundations. Digital Daijisen's 護国神社 entry says that the 招魂社 founded around the country after the Meiji Restoration were renamed 護国神社 in 1939. r3 follows Daijisen, introduces 招魂社 first (Yasukuni was first called 東京招魂社), adds the Daijisen 護国神社 link to the Dictionary line, and drops Mypedia from the card and its ledger binding. The reviewer checked the live Daijisen page at delta-r3; the readings ごこくじんじゃ and しょうこんしゃ match JMdict 1829560 and 2827545.

**kasumi-sky — resolved.** Both 霞 cards had added "trailing across the sky" to Digital Daijisen's definition, and the word card glossed the example 霞がたなびく "haze trails across the sky". Daijisen says only that mist or smoke looks like a thin band, and glosses たなびく as drifting long and horizontally. r3 removes "across the sky" and glosses the example "haze drifts in long bands". All three facets accepted it.

**kasumi-and-or — optional.** Not applied. kanji/霞.md says "mist and smoke that look like a thin band" and words/霞.md "mist or smoke looks like a thin band"; Digital Daijisen's 霧や煙 lists examples without making them exclusive, and the reviewer judged both renderings acceptable.

**yasukuni-1939 — optional.** Not applied. The reviewer noted that a reader might wonder whether the 1939 renaming also covered Yasukuni. The sentence names the 招魂社 founded around the country, follows Digital Daijisen's wording, and the card's Meaning section already gives Yasukuni's own renaming from 東京招魂社 in 1879; the consistency reviewer read the two dates as consistent. The reviewer offered leaving the text as it is.

**shou-six-kinds — withdrawn.** No change. kanji/頌.md calls 頌 "one of the six kinds of poems in the Classic of Poetry", which follows Digital Daijisen: its 頌 entry calls 頌 one of the 六義, and 六義 sense 1 is the six-way classification of the Classic's poems. The reviewer accepted this at delta-r3 and withdrew the suggestion to say that 頌 is one of three genres.

**mari-notes — optional.** No change. The Notes of kanji/鞠.md explain why 鞠 has no reading question: trial runs offered readings that dictionaries also give for 鞠 (しらべる from 字通, つぐ from Digital Daijisen's name readings) as wrong choices, and 球's question offered まり although JMdict lists 球 as an irregular spelling of まり. This matches the B235 notes on 邑 and 錘, and the reviewer accepted keeping it.

**praise-haze-exclusions — withdrawn.** No exclusions added. There is no 讃 or 靄 kanji card; 頌 already excludes 賛, 褒, 称, 嘉 and 彰; and 誉 is titled "honor; good reputation", which does not offer praise as an answer. The reviewer withdrew the suggestion.

**mugen-reading — optional.** No change. Kanjipedia reads 無間 ムゲン and Digital Daijisen むけん; the card's むけん follows Daijisen, which the reviewer judged correct.

**prompt-declarations-label — resolved.** The writer's correctness prompt placed the rejected support candidate 靖国 in 04-declarations.json; it is in 06-publisher-evidence.json under rejectedSupportCandidates. The reviewer found it there and confirmed it in the r3 packet. No card text was affected.

**r2-residuals — resolved.** No text change. The reviewer left three points UNVERIFIED without raising them as findings, because the packet held only matched terms: the rest of Kanjipedia's 阿鼻叫喚 example after its opening words about an explosion site, the Shinjigen account on kanji/阿.md of the sound of 可 changing from カ to ア, and the cotton core and colored rubber surfaces that words/手鞠.md attributes to Digital Daijisen. After the delta review the writer located all three in the hashed captures already bound in the packets: Kanjipedia's whole example, its Shinjigen clause on 可 with カ changing to ア, and Daijisen's own definition, which has both the rolled-cotton core and today's rubber balls with colored surfaces. The clauses are archived as writer evidence; the reviewers did not see them.

**whole-run-leads — resolved.** No change. The eight new whole-run leads name cited works (字通 on all five kanji cards and 説文解字 on 阿, 霞 and 鞠), not taught vocabulary. The r1 leads 阿鼻 on 阿 and 鼻 and 詩経 on 頌 were fixed in r2 by adding their IDs to the cards' Metadata lines. The 30 inherited leads on retained 叫, 社, 手 and 春 are reported at the base too. The consistency reviewer agreed that no new citation gap exists.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r3-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 9 of 128 draws on the parent, 11 on the candidate); no B236 member supplies リン. Its 31,744 unavailable draws, including the absent reading questions for 靖 and 鞠, are not passes.

The [restricted pools](evidence/adjudication/r3-pool-boundary.json) and [Type comparison](evidence/adjudication/r3-revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. In the spelling exercise the dictionary spellings 手毬 and 手まり grade Wrong against the requested 手鞠, whose hint asks the learner to write 鞠, not 毬; the old form 靖國神社, shorter forms such as 靖国, 阿鼻 and 叫喚, single kanji, the verb 霞む and related words such as 霧, 靄 and 護国神社 grade Wrong against the requested words, and kana answers grade KanaOnly. Hints name the requested form but do not change grading. From r2 to r3 the four selectors, the Type output and the literal trial are byte-identical. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r3-historical-classification.json) and [citation delta](evidence/adjudication/r3-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (14 errors, 29 warnings): twelve errors reject the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits, on the five new cards and on retained 毬, and two are reading-row gaps inherited on retained 神. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,430 required reciprocal pairs constitutes overall N1 completion or public delivery.
