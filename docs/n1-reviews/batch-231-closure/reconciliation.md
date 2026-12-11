# B231 review and reconciliation: 萌・萩・葵・蒼・蓮

Reviewed snapshot `66dbf38032243b78a957c48139b55d7a954eae13`, content version `0ab70d7193f146ec`. It is a signed merge of the signed correction candidate `2278bfc7d1b0285c62c286a6613aa7207fbf7b00`, a child of public `main` at `b3024d7ec3f3d5b2a1b3d9cb1ef75f6383d67131`, with public `main` at `2f706df9821c0d293aa6eecc10d025319b9eca71`. Main moved during review through pull request #85, which touches only words/暑い.md and manifest.json. The batch was selected at `5dd3e27a65232480015adc692f52b93034dba951`. `2278bfc7d1b0285c62c286a6613aa7207fbf7b00` was frozen and checked but never reviewed on its own; the reviewers compared the merge with the first snapshot they reviewed, `a870776226caada6fad347052cb1a1ea1fd79057`. After review, integrated snapshot `27704419393671a551e528dd71ec69b1281da7b6` (content version `13f4bc508687df96`) merges `main` at `d29ebdae2c928324220ad9efe763d3537506dbee`; see [Integration with newer main](#integration-with-newer-main). Review closure is not delivery; private draft ancestry is not published.

Practise 萌's on reading ホウ through 萌芽 (ほうが, sprouting; an early sign), 萩's はぎ through 秋萩 (あきはぎ, bush clover), 葵's あおい through the word 葵 (hollyhock and related plants), 蒼's ソウ through 蒼白 (そうはく, deathly pale), and 蓮's レン and はす through 蓮華 (れんげ) and 蓮 (はす). 萌's もえる and 蒼's あおい stay recognition-only: sources also give 萌 the readings めぐむ, たみ and はじめ, and 蒼 あお, しげる and みどり, so a choice that is actually right could be marked wrong. 山葵 (わさび) is a whole-word reading taught on the 葵 and 山 cards, not a reading of either kanji. The word 萩 alone is not a practice card: in a small deck its はぎ was offered as a wrong reading for the retained 榛. The eight support words are new, unlevelled identities, and the thirteen word-kanji pairs, including retained 芽, 秋, 山, 白 and 華, link in both directions.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/萌.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/萩.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/葵.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/蒼.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/蓮.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/萌芽.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/萌える.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/秋萩.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/葵.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/山葵.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/蒼白.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/蓮.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/蓮華.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/山.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/白.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/秋.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/芽.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/華.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/芙蓉.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On the revised snapshot they received their own findings, the actual diff, the merge binding and unchanged-file bindings. Where a delta report carries an unchanged article's verdict forward, the cell above comes from that reviewer's r1 report at the identical runtime hash. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r2i](reports/correctness-delta-r2i-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r2i](reports/consistency-delta-r2i-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r2i](reports/comprehensibility-delta-r2i-1.md).

## Integration with newer main

After the r2i rechecks, `main` gained two owner commits. `8f7aa962` adds a comparison paragraph to `words/交差点.md` and a hand-off rule to `.github/copilot-instructions.md`; `6df1a770` adds an その次 example to `words/次.md`. `6df1a770` did not regenerate `manifest.json`, so its Validate content run failed at the manifest check and the B231 audit, which compares the batch with its base manifest, failed on the same stale hash. The writer pushed `d29ebdae`, which changes only that hash and the content version in `manifest.json`; its CI run passed. Apart from the manifest, none of these paths is a B231 path. The writer then merged `main` at `d29ebdae` into the reviewed snapshot as `27704419`, re-rooted the membership and progress records and regenerated the manifest.

At `27704419` the kanji/ and strokes/ trees equal the reviewed `66dbf380` trees, and every reviewed B231 blob is byte-exact. words/ differs from the reviewed tree only in `words/交差点.md` and `words/次.md`, each equal to its `d29ebdae` blob. The reviews, render captures and Type-grading trials were therefore not repeated. Gates, unit tests, links, reciprocal pairs, packages and the native witnesses were rerun on the merge; the native outputs are byte-identical to r2i, and the word witness reports differ only in the hashes of those two words. The [integration record](evidence/integration-r3i/record.json) and its [evidence index](evidence/integration-r3i/index.json) bind those results. The two upstream word edits were not reviewed in B231; their runtime hashes are verified only as preserved upstream blobs.

## Findings and decisions

**moega-example — resolved.** words/萌芽.md's first example no longer has seeds as the subject. It now reads 春になると、木々が萌芽する。 (はるになると、きぎがほうがする。), "In spring, the trees put out new shoots," which fits the botanical sense that Kanjipedia and Digital Daijisen give: plants putting out buds. At delta-r2i the correctness reviewer confirmed its reading, kana and translation, and the comprehensibility reviewer checked it in the desktop and mobile captures.

**moeru-register — withdrawn.** Not changed. JMdict 2013060 gives the plant sense of 萌える no register tag, and neither Kanjipedia nor Digital Daijisen labels it written or poetic, so the proposed note would have been an unsourced judgment. The reviewer accepted the decline and withdrew the suggestion at delta-r2i.

**renge-usage — withdrawn.** Not changed. Neither JMdict nor the Digital Daijisen and Kanjipedia headings rank 蓮華's senses by everyday frequency, and the card already names the lotus-flower, milk-vetch (蓮華草) and spoon (散り蓮華) senses that the publishers give. The reviewer accepted the decline and withdrew the suggestion at delta-r2i.

**moe-readings-wording — resolved.** kanji/萌.md's Notes now say "Kanjipedia lists four readings that KANJIDIC2 does not: ボウ, めぐ.む, も.やし and たみ." The correctness reviewer checked this against both inventories: めばえ appears in both and is not a fifth difference.

**aoi-myogisho — resolved.** kanji/葵.md's Notes now add that 字通 quotes the old Japanese character dictionary 名義抄 glossing 葵 itself as ワサヒ as well as アフヒ, and that this is a historical gloss, not a reading the card teaches. The correctness and consistency reviewers matched it to 字通's old-dictionary gloss field; the whole-word reading 山葵 わさび and the reading allocation are unchanged.

**shiro-dash — resolved.** kanji/白.md's 青白い common-word line now uses an em dash like the neighbouring lines. All three delta reviewers confirmed the change is cosmetic.

**v1-phonetic-lint — withdrawn.** The frozen 2026-11-25 hand-off linter rejects the optional phonetic field and the phonetic-compound tag on the five new cards. docs/content-format.md documents both (lines 107 and 110), tools/validate.py accepts phonetic, and the repository validator reports 0 errors. Published kanji cards already carry both, and the lean linter gives the same errors on the published B230 controls 茅, 茜, 莞, 菖 and 菫. The reviewer withdrew V1 as a content defect at delta-r2i. The linter still exits 1 with 11 errors and 14 warnings, including the inherited 秋 とき diagnostic outside the changed passages; this is recorded as a limit, not described as a pass.

**aki-entry-id — resolved.** kanji/秋.md now has a Metadata line citing JMdict 2846113 for the added word 秋萩 (あきはぎ). The missing-Metadata warning is gone from the r2i lint, and the consistency reviewer matched the entry to the added row and link.

**scanner-bibliography — resolved.** The writer's metadata context report classifies the eight whole-run scanner leads left on the new cards: 字通 five times, 説文解字 twice and 名義抄 once. Each names a dictionary that the card cites as a source, not a practice word, so no card was added. The scanner still prints them and the raw assertion still exits 1; the 15 other whole-run leads are inherited on retained 白, 秋 and 華. The consistency reviewer accepted this classification at delta-r2i.

**moega-kana — resolved.** words/萌芽.md's second example had kana (…みんしゅしゅぎのほうがみられる。) that dropped the subject particle after 萌芽. It now reads (このじだいには、すでにみんしゅしゅぎのほうががみられる。), matching この時代には、すでに民主主義の萌芽が見られる。 All three delta reviewers confirmed it; the correctness reviewer had missed the omission at r1.

**houga-link — resolved.** words/萌芽.md now links the homophone [邦画](邦画.md) (ほうが, Japanese film; JMdict 1518220) and ends its Distinctive meaning with "In the spelling exercise, write 萌芽: 萌, with 明 under 艹, then 芽," like the other new word cards. Grading and hints are unchanged.

**hasu-link — resolved.** words/蓮.md now links the homophone [斜](斜.md) (はす, diagonal; JMdict 2085880). The correctness and consistency reviewers confirmed that it is a different word with the same reading.

**explanatory-word-ids — resolved.** The r1 scan reported 秋萩 on 秋, 秋の七草 on 萩, 古びる on 蒼 and 芙蓉 on 蓮 as words named without their JMdict entries. r2 added 2846113, 2520180, 1265100 and 1625090 to the Metadata lines, and the whole-run leads fell from 26 to 23. 名義抄 is a new lead from the 葵 note and names a source dictionary.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r2i-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision involved the inherited 竜 reading りん, on the published parent and on the candidate alike (N1 pool: 14 of 128 draws on the parent, 11 on the candidate); no B231 member supplies リン. Its 28,800 unavailable draws are not passes.

The [restricted pools](evidence/adjudication/r2i-pool-boundary.json) and [Type comparison](evidence/adjudication/revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. The homophones 邦画 and 方が, 燃える, 青い and 斜, the near-synonyms 発芽, 青白い and 真っ青, and the alternative spelling 蓮花 grade Wrong against the requested words; hints name the requested spelling but do not change grading. The four selector outputs and the Type output at r2i are byte-identical to r1. These are JVM results, not native UI, font, scheduler, or handset acceptance.

The [historical classification](evidence/adjudication/r2i-historical-classification.json) and [citation delta](evidence/adjudication/r2i-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (11 errors, 14 warnings): ten errors reject the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits, and one is the inherited 秋 とき diagnostic outside the changed passages. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local 541-test result nor the 2,387 required reciprocal pairs constitutes overall N1 completion or public delivery.
