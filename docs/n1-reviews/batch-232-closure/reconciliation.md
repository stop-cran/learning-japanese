# B232 review and reconciliation: 蔦・蕉・蕗・蘭・衿

Reviewed snapshot `41d1a977a99ec19435412d9df51003915df24b1c`, content version `529dd9bf19d8b263`, a child of public `main` at `6735099a5976ee409abd097dccb1c2ccdbb5d859`, which did not move while the batch was selected, drafted and reviewed. The reviewers first reviewed `a4f584ffc1bde27c3be4d705d3015ba09f09c8d6` and then compared `41d1a977a99ec19435412d9df51003915df24b1c` with it. An earlier freeze, `e168801d0e907dd0aa34a4981f7b28dd7d5ee7b0`, was checked but never reviewed: its audit failed because two cards had no quiz-exclusion line. Review closure is not delivery; private draft ancestry is not published.

Practise 蔦's つた through the word 蔦 (つた, ivy), 蕉's ショウ through 芭蕉 (ばしょう, the Japanese banana plant, and the haiku name of 松尾芭蕉), 蕗's ふき through 蕗 (ふき, butterbur), and 蘭's ラン through 蘭学 (らんがく, Western learning through Dutch books). 蘭 and 衿 have no reading question: 名義抄, an old Japanese character dictionary quoted by 字通, glosses 蘭 as タク and 衿 as ツツム, so a wrong choice such as タク (卓) or つつむ (包) could count as a reading of the kanji in that source. 衿 is another spelling of えり, collar; the usual spelling is the retained word 襟, which now names 衿 and has a typing hint that selects 襟. There is no standalone 蘭 word card: JMdict reads 卵 as らん in zoology, and on an earlier draft 蘭's らん was offered as a wrong reading for 卵 in small decks. The four support words are new, unlevelled identities, and the six word-kanji pairs, including retained 学 (蘭学) and 衿-襟, link in both directions.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/蔦.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/蕉.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/蕗.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/蘭.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/衿.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/蔦.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/芭蕉.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/蕗.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/蘭学.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/学.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/襟.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On the revised snapshot each received its own findings, the actual diff and the unchanged-file bindings. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r3](reports/correctness-delta-r3-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r3](reports/consistency-delta-r3-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r3](reports/comprehensibility-delta-r3-1.md).

## Findings and decisions

**kin-sound-element — resolved.** kanji/衿.md named both 金 and 今 as the sound element in Kanjipedia's Shinjigen account, while the packet's formation field held only 音符金. The full Shinjigen formation text on the captured Kanjipedia page names 金, or alternatively 今, so both stay. r3 adds which form each belongs to: 金 in a variant form written with 金 in place of 今 (the form 字通 pairs with 衿 in its 名義抄 citation), and 今 in the usual form. The correctness reviewer resolved F1 at delta-r3.

**hanneri-heading — resolved.** kanji/衿.md said 半衿 is also written 半襟 without a source for 半襟. The line now says 半襟 is the spelling Digital Daijisen uses as its heading (はん‐えり【半襟】 on the captured page), and Metadata adds that Daijisen page and JMdict 1479200 (半襟) beside 1902370 (半衿). The ledger gains the supplementary heading row. Both reviewers resolved it at delta-r3.

**erikubi-source — resolved.** No text change. The captured Kanjipedia 衿 page lists えりくび among the meanings of 衿, as the card's Notes say; the packet's meaning field had held only part of that text. The delta evidence supplied the clause and the reviewer resolved G2.

**araragi-daijisen — resolved.** No text change. The captured Digital Daijisen あららぎ subentry gives both senses the card names: another name of the yew イチイ and an old name of the wild onion ノビル. JMdict 2448060 agrees. The reviewer resolved G3.

**tsuwabuki-whole-word — resolved.** words/蕗.md now adds "石蕗 is read as a whole word: 石 is not read つわ on its own," after naming 石蕗 (つわぶき) as an example of ふき becoming ぶき. JMdict 2060110 marks the reading as gikun, a reading given to the whole spelling.

**haseo-old-kana — resolved.** words/芭蕉.md now says Digital Daijisen also lists はせお, from the old kana spelling はせを, in which せを is an old way of writing しょう (蕉), following Daijisen's は‐せお〔‐セヲ〕 subentry. The correctness reviewer withdrew a concern that the usual historical kana for 蕉 is セウ, since the card says "an old way", as Daijisen does.

**ran-word-card-wording — resolved.** kanji/蘭.md's Notes now say "a 蘭 word card" instead of "a 蘭 card", so the sentence about 卵 らん clearly refers to the withdrawn word card, not the kanji card.

**no-reading-question-notes — withdrawn.** Kept. The 蘭 and 衿 Notes explain why the card has no reading question; five published N1 kanji cards at base, among them 茅, 茜 and 菫, carry the same explanation. The reviewer accepted this at delta-r3.

**ran-katakana — withdrawn.** Not added. JMdict 1549430 gives ラン as a kana-only form with the same spec1 tag as 蘭 and no usually-kana tag, which supports recognising the form but not a claim that the flower is often written ラン; no packet source states that frequency. The reviewer accepted the decline at delta-r3.

**ran-transliteration — resolved.** kanji/蘭.md's Meaning now says 蘭 is used only for its sound "in spellings of foreign words, such as the country name 阿蘭陀 (オランダ)", matching Digital Daijisen's description of 蘭 as a character used to transliterate Sanskrit and other foreign words, rather than country names alone.

**fuki-typing-hint — resolved.** JMdict 1500170 lists 苳 and 款冬 as spellings of ふき, and the Type task grades them Wrong for 蕗, but the card had no typing hint. words/蕗.md now has typing_hint: 路 under 艹; not 苳 or 款冬, in the form of published hints such as 茅's "矛 under 艹; not 萱 or 蚊帳". The r2-to-r3 comparison shows 0 grade changes over 58 Type cases and exactly 7 hint changes, all on 蕗. 菜蕗 is not among the Type cases and no grade is claimed for it; native screen display of the hint was not observed.

**l1-phonetic-lint — withdrawn.** The frozen 2026-11-25 hand-off linter rejects the optional phonetic field and the phonetic-compound tag on the five new cards. docs/content-format.md documents both (lines 107 and 110), tools/validate.py accepts phonetic, and the repository validator reports 0 errors. At base 201 kanji cards carry phonetic and 245 the tag, and the lean linter gives the same errors on the published B231 controls 萌, 萩, 葵, 蒼 and 蓮. The reviewer withdrew L1 as a content defect at delta-r3. The linter still exits 1 with 9 errors and 6 warnings, recorded as a limit, not described as a pass.

**sho-shu-lookalike — resolved.** kanji/蕉.md's 集 look-alike now says 集 has no 艹, shares only 隹 with 焦, and has 木 below it instead of 灬, so the comparison no longer reads as if 集 and 蕉 shared their top part.

**basho-poet-pointer — resolved.** words/芭蕉.md's Meaning now ends "芭蕉 is also the name of a famous haiku poet; see Distinctive meaning," before the 松尾芭蕉 example, so the poet sense is introduced before the example uses it.

**basho-spelling-sentence — resolved.** words/芭蕉.md's Distinctive meaning now ends "In the spelling exercise, write 芭蕉," like the other new word cards. Grading is unchanged.

**gaku-pair-label — withdrawn.** Not changed. "Additional word pair:" is the fixed Metadata label on 215 published kanji cards at base, including lines that list two entries; changing one card would make it inconsistent. The reviewer accepted the decline at delta-r3.

**hanneri-link-label — optional.** Not changed. The Metadata label names the heading cited, 半襟, while the URL is the address of that entry, weblio.jp/content/半衿; the consistency reviewer found no identity mismatch. The reviewer called it cosmetic.

**nafuki-hint — optional.** Not changed. 菜蕗 contains the target character 蕗 itself, so the hint's "路 under 艹" still points to it, and its Type grade was not observed. The reviewer raised it only conditionally and not as a finding.

**explanatory-word-ids — resolved.** The r2 scan reported お盆 on 蘭 and 半襟 on 衿 as words named without their JMdict entries. r3 adds 1002690 and 1479200 to the Metadata lines and the whole-run leads fall from 20 to 18. The rest are inherited on retained 学, or name source dictionaries (字通, 説文解字, 名義抄), or the constituent 伽羅 of the cited 伽羅蕗.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r3-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 11 of 128 draws on the parent, 8 on the candidate); no B232 member supplies リン. Its 27,648 unavailable draws, including the absent reading questions for 蘭 and 衿, are not passes.

The [restricted pools](evidence/adjudication/r3-pool-boundary.json) and [Type comparison](evidence/adjudication/revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. The alternative spellings 苳 and 款冬 (for 蕗) and 衿 and 領 (for 襟), and the related words 藤 and 木蔦, 場所, 水芭蕉 and 松尾芭蕉, and 洋学 and 学, grade Wrong against the requested words; hints name the requested spelling but do not change grading. The four selector outputs at r3 are byte-identical to r2, and the Type output differs only by the new hint on the seven 蕗 cases. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r3-historical-classification.json) and [citation delta](evidence/adjudication/r3-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (9 errors, 6 warnings): every error rejects the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,393 required reciprocal pairs constitutes overall N1 completion or public delivery.
