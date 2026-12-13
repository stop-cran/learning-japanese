# B238 review and reconciliation: 黎・黛

Reviewed snapshot `0fd8178ab3f4903f843f7ad8f78c5eb2c6ee7d3c`, content version `59ed5d0ffecb62da`, a child of public `main` at `314cc2cd46f49b45232bf99576754ff68a822d41`, the B237 checkpoint, which did not move while the batch was selected, drafted and reviewed. The reviewers reviewed `d1a4767a8cb91308aa8c3de32746fa8db4d2a09b` (r2) in full and compared `0fd8178ab3f4903f843f7ad8f78c5eb2c6ee7d3c` (r4) with it. The freezes r1 and r3 were machine-checked but superseded by writer changes before any review. Review closure is not delivery; private draft ancestry is not published.

Practise 黎's レイ through 黎明 (れいめい, daybreak; the dawn of a new age) and 黛's タイ through 翠黛 (すいたい, the hazy green of distant mountains). 黎's readings リ and くろ.い are source-only, and 黛's まゆずみ is taught for recognition; none of them has a reading question. The two support words are new, unlevelled identities, and the four word-kanji pairs, including retained 明 (黎明) and 翠 (翠黛), link in both directions.

黎明 carries the priority tag news2; 黎明期 is untagged and only adds 期, and 黎民 and 黎元 are marked archaic. No written form containing 黛 in the pinned JMdict carries a priority tag. 翠黛 was chosen over 黛青 because Digital Daijisen's 黛 entry gives 翠黛 under both of its senses and 黛青 only under the second, and the Seisenban Nihon Kokugo Daijiten quotes Japanese texts for 翠黛's mountain sense but only a Chinese poem for 黛青. These are editorial choices from the recorded sources, not a frequency ranking.

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/黎.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/黛.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/黎明.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/翠黛.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/明.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/翠.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

The three reviewers worked separately and serially on the same initial sample. On r4 each received its own findings, the actual diff and the unchanged-file bindings. The final cells come from the delta-r4 reports. [Execution records](review-execution.json) distinguish the response/usage model, returned text ranges and requested images; image requests alone do not prove pixel exposure.

- correctness: `claude-opus-5.5` — [initial](reports/correctness-initial-1.md), [delta-r4](reports/correctness-delta-r4-1.md).
- consistency: `gpt-6.1-sol` — [initial](reports/consistency-initial-1.md), [delta-r4](reports/consistency-delta-r4-1.md).
- comprehensibility: `gemini-4-neon` — [initial](reports/comprehensibility-initial-1.md), [delta-r4](reports/comprehensibility-delta-r4-1.md).

## Findings and decisions

**rei-sound-element — resolved.** At r2 kanji/黎.md called the older sound-bearing component "禾 with a shortened right-hand part", and the ledger said that the publishers show these characters only as images. The correctness reviewer found that Kanjipedia prints the component (U+25762) as text and shows only its shortened form as an image. r4 says that the component is written with 禾 on the left and 勿 on the right and that in 黎 the 勿 is shortened to 勹 with one stroke inside; the ledger's glyphImages.limits is corrected and a correction field records the change. The card does not print U+25762, which lies in Android's rare-glyph range, where RareHanTest fails unless the code point is in its covered set. The reviewer's further description of the component as the old form of 利 was not added, as neither cited page says it. At r4 the correctness reviewer viewed the writer's enlargements of both publisher images and found the wording faithful; the consistency reviewer viewed them too and found the prose consistent with the corrected limit.

**mayuzumi-surname — withdrawn.** Not applied. Digital Daijisen's 黛 entry has no name-reading field, and the only surname evidence found was a Wikipedia section reproduced on Weblio; the card makes no claim about names. The reviewer accepted this at r4 and withdrew the suggestion.

**suitai-register — resolved.** r2 said that the dictionaries' examples of 翠黛 come from written texts. No cited dictionary labels the word literary or poetic, so the writer did not add a register label; r4 says that the examples come from literary works, that the Seisenban quotes the poetry anthology 新撰朗詠集, and links Digital Daijisen's entry for that anthology (W1). The correctness reviewer checked that entry live at r4 and found "poetry anthology" and "early twelfth century" fair; the consistency reviewer found the new link and its ledger binding consistent.

**reikoku-sunburnt — withdrawn.** Not applied. 字通 says only that 黎 had the sense of 黎黒 (dark), from which it came to name farmers; "sunburnt" would be the writer's inference. The reviewer accepted this at r4 and withdrew the suggestion.

**link-targets — resolved.** No text change. The r4 link check resolves all 78 relative links on the six articles, including words/夜明け.md, 暁.md, 曙.md and 緑.md and kanji/代.md, 眉.md and 墨.md, and all 33 external links returned HTTP 200. 明's unlinked 夜明け is in an unchanged passage outside this batch's scope. The correctness reviewer closed the limit on this supplied evidence at r4.

**seitai-gloss — resolved.** kanji/黛.md named 青黛 without a gloss before the reader meets 翠黛 in the Readings table. r4 reads 青黛 (せいたい), "blue eyebrow ink", following Digital Daijisen's 青黛 sense 1 and JMdict 2631380 sense 1, both already cited on the card. The correctness and consistency reviewers checked the gloss against both sources at r4.

**seitai-obsolete-note — optional.** Not applied. The reviewer also suggested noting on kanji/黛.md that JMdict marks the eyebrow-ink sense of 翠黛 and 青黛 obsolete. words/翠黛.md already explains that its eyebrow-ink sense is obsolete, and the 黛 paragraph follows Digital Daijisen's senses. The comprehensibility reviewer accepted this at r4.

**yoake-readings — resolved.** words/黎明.md named 夜明け and 明け方 without readings in Meaning, two sections before Synonyms and antonyms gives them. r4 adds 夜明け (よあけ) and 明け方 (あけがた) at first mention, following JMdict 1537150 and 1532300, which the card already cites.

**sui-compounds — resolved.** kanji/翠.md said to read 翠 as スイ "in the gemstone name", although the card now teaches two スイ compounds. r4 names them, "in 翠玉 and 翠黛", rather than saying "in compounds", since those are the two compounds the card teaches with スイ; the ledger records the changed reused passage.

**W1-anthology-source — resolved.** r3 (18369ec0) called 新撰朗詠集 "the poetry anthology" on words/翠黛.md without linking a source for that description. r4 links Digital Daijisen's 新撰朗詠集 entry on the Dictionary line and binds it in the ledger's supplementaryWordHeadings; r4 differs from r3 in nothing else. r3 was superseded before any recheck.

**W2-checks-log — resolved.** b238-r3-checks.log and b238-r4-checks.log hold only the per-mode exit banners, each preceded by an Add-Content error. The r3 and r4 runs redirected the runner's own output into the log the runner appends to, which held the file open; the r2 run had no redirect and its log is complete. b238-r4-check-index.json binds each of the 14 r4 banners to the write-once record that mode wrote, by hash, and asserts its result fields: 13 modes exit 0, and the gates exit 1 only for the hand-off lint. A rerun into a separate log was refused by the write-once guards, and none of the 684 hashed B238 artifacts changed. The runner now takes a log path and refuses an existing file.

**W3-revision-limits-wording — resolved.** The limits string in b238-r4-revision-comparison.json and b238-r4-revision-allowed.json says "the r2->r3 prose changes", copied from the r3 record; both files' stage fields name r2 and r4, and the byte-identity statement is about r2 to r4. The reviewed files are kept unchanged; this record is the correction.

**W4-manifest-delta — resolved.** r2-r4.diff, which the reviewers read, has no manifest.json hunk. b238-r4-manifest-delta.json records the manifest delta mechanically: of 10695 entries, only the five changed runtime articles (kanji/翠.md, 黎.md and 黛.md, words/翠黛.md and 黎明.md) change, each to the LF SHA-256 of its r4 blob, and contentVersion changes from e8e9168e0ff61c5e to 59ed5d0ffecb62da; kanji/明.md is unchanged. This is a writer record, not a reviewer's check.

**lint-metadata-dispositions — resolved.** The failing hand-off lint and the strict metadata assertion are stated in the limits below and in acceptance.json, not described as passing. Both consistency reviews accepted the lint disposition on the schema evidence and the metadata classification below.

**whole-run-leads — resolved.** No change. Of the 17 whole-run gaps, 15 are inherited on retained 明 and are also reported at the base, and two name the cited dictionary 字通 rather than taught vocabulary. Part-of-run hits such as 文明 inside 文明本節用集 and 鮮やか inside the quoted 黛青 example are not taught words. Adding a vocabulary ID only to silence the 字通 hits would mislead, and the consistency reviewer agreed.

## Evidence boundaries

The [literal parent/candidate trial](evidence/reading/r4-literal-installed-receipt.json) uses the actual Android core, reconstructing ordered, manifest-verified inputs on both sides. Every observed collision is inherited and occurs on the published parent and on the candidate alike: 竜's りゅう question offered its protected reading りん (N1 pool: 9 of 128 draws on the parent, 7 on the candidate, and every draw of eight two-card pairs, which show two options), and 霊's りょう question offered its protected reading ろう (5 of 128 draws on the parent, 7 on the candidate). Neither B238 member supplies りん or ろう. The trial's 18,816 unavailable draws are not passes.

The [restricted pools](evidence/adjudication/r4-pool-boundary.json) and [Type comparison](evidence/adjudication/r4-revision-comparison.json) separately test selected reading keys, spelling grades and displayed hint data. In the spelling exercise kana りめい grades Wrong against 黎明, whose prompt shows れいめい; 黎明期 and the related words 夜明け, 明け方, 暁 and 曙 grade Wrong against 黎明; the homophone 衰退 and the related 黛青, 青黛, 緑, みどり and 翠 grade Wrong against 翠黛; and the requested readings in kana grade KanaOnly. Neither new word declares a typing hint. From r2 to r4 the four selectors, the Type output and the literal trial are byte-identical. These are JVM results, not native UI, font, scheduler or handset acceptance.

The [historical classification](evidence/adjudication/r4-historical-classification.json) and [citation delta](evidence/adjudication/r4-metadata-delta.json) distinguish older assumptions and inherited diagnostics from current authoring errors. The frozen hand-off linter still exits 1 on this snapshot (13 errors, 5 warnings): five errors reject the documented optional `phonetic` field or the `phonetic-compound` classification that the current [content format](../../content-format.md) permits, on 黎, 黛 and retained 翠, and eight are reading-row gaps inherited on retained 明. The repository validator reports no errors. [Acceptance](acceptance.json) records remaining limitations. Neither the local test result nor the 2,443 required reciprocal pairs constitutes overall N1 completion or public delivery.
