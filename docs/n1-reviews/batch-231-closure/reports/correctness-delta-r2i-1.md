Snapshot: 66dbf38032243b78a957c48139b55d7a954eae13
Model: Claude Opus 5.5 (claude-opus-5.5)

B231 R2 delta recheck: correctness and scoped coverage. Read-only.

## 1. My six R1 optionals
1. 萌芽 example 1: **resolved.** 春になると、木々が萌芽する。 (はるになると、きぎがほうがする。), "In spring, the trees put out new shoots." Plants as the subject fits Kanjipedia's and Digital Daijisen's definitions, both of which describe plants putting out buds. Reading, kana and translation are correct, and it is more idiomatic than the seed sentence. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
2. 萌える register note: **withdrawn; I accept the decline.** JMdict 2013060 sense 1 has no register tag. Kanjipedia and Digital Daijisen define the plant sense as plants putting out buds, without a written or poetic label. My suggestion was an unsourced judgment. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
3. 蓮華 everyday-usage note: **withdrawn; I accept the decline.** Neither JMdict nor the Daijisen or Kanjipedia headings rank the senses by everyday frequency. The card already names the ハスの花, 蓮華草 and 散り蓮華 senses that the publishers give.
4. 萌 Notes wording: **resolved.** "Kanjipedia lists four readings that KANJIDIC2 does not: ボウ, めぐ.む, も.やし and たみ" matches the two inventories exactly. Kanjipedia has ボウ, ホウ / めぐ.む, めば.え, きざ.す, も.える, も.やし, たみ. KANJIDIC2 has ホウ / も.える, きざ.す, めばえ, きざ.し. めばえ is in both.
5. 葵 名義抄: **resolved.** The new sentence matches 字通's field of old-dictionary glosses, which cites 名義抄 glossing 葵 as アフヒ and ワサヒ, and 山葵 as ワサビ. This is in 06-publisher-evidence jitsuReadingFields and the revision-sources short clause, capture sha 75d1cd99…. The card says "glosses 葵 itself", which correctly separates the 葵 entry from the 山 (山葵) entry. Calling it a historical gloss, not a taught reading, is accurate and does not change the reading allocation. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
6. 白 dash: **resolved.** The 青白い line now uses " — ".

## 2. Regression check of 08-article-delta.diff
The diff has 9 files and every hunk matches your description. No other passages changed. 09-revision-bindings lists the 10 unchanged paths.
- **白:** dash only. No regression.
- **秋:** new line "Metadata: Additional word pair: [JMdict]…, continuation snapshot 2026-12-01, entry 2846113." It sits before "Dictionary data:". 2846113 is 秋萩 あきはぎ (xref 萩・1), which is correct and supported.
- **萌 Notes:** the rewritten sentence is correct. The rest of the paragraph (萌む, 萌やし, 萌黎) is unchanged. The preceding paragraph still says "Kanjipedia also lists めぐむ and たみ" in the collision rationale. That overlap is harmless.
- **萩 Metadata:** adds 2520180 秋の七草 (あきのななくさ). JMdict's gloss includes bush clover, and the card mentions 秋の七草. Supported.
- **葵 Notes:** see item 5. Supported. The next sentence, "Sunflowers and wasabi are not mallows", still reads correctly after the insertion.
- **蒼 Metadata:** adds 1265100 古びる ふるびる ("to look old"), which the card already uses. Supported.
- **蓮 Metadata:** adds 1625090 芙蓉 (sense 1 cotton rose, uk; sense 2 lotus blossom). Supported.
- **萌芽:**
  - Example 1: see item 1.
  - Example 2: the kana "…みんしゅしゅぎのほうががみられる。" now matches 「…民主主義の萌芽が見られる。」 exactly. This fixes an R1 kana omission that I missed.
  - [邦画](邦画.md): JMdict 1518220 gives ほうが, sense 1 "Japanese film". The film sense alone is enough for a homophone note.
  - "In the spelling exercise, write 萌芽: 萌, with 明 under 艹, then 芽." This is structurally correct and matches Kanjipedia's 音符明.
  - The dictionary line already cites 1518220.
- **蓮 (word):** [斜](斜.md) links to JMdict 2085880 斜, which has readings はす and しゃ and the gloss "diagonal" (xref 斜め・1). The homophone claim is correct.

No new claim is unsupported, and there are no regressions. I did not open words/邦画.md or words/斜.md themselves. The packet says they exist (revision-sources, 06c), and link-target presence is outside my facet.

## 3. Verdicts (correctness / scoped coverage)
| Path | Correctness | Coverage |
|---|---|---|
| kanji/萌.md | CLEAN | CLEAN |
| kanji/萩.md | CLEAN | CLEAN |
| kanji/葵.md | CLEAN | CLEAN |
| kanji/蒼.md | CLEAN | CLEAN |
| kanji/蓮.md | CLEAN | CLEAN |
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
| kanji/秋.md | CLEAN | CLEAN |
| kanji/芽.md | CLEAN | CLEAN |
| kanji/華.md | CLEAN | CLEAN |
| words/芙蓉.md | CLEAN | CLEAN |

The ten unchanged paths carry my R1 verdicts. Their r2i texts in 02-articles match what I reviewed in R1, and 09-revision-bindings lists them as unchanged.

## 4. New actionable findings
None.

## 5. Optional suggestions
None new. One stylistic point you may ignore: 萌 Notes mentions めぐむ and たみ in two consecutive paragraphs, once for the collision rationale and once in the reading inventory. Both statements are correct.

## 6. Exact material read and limits
**Blind packet** `...\files\b231-66dbf3803224-blind\`, each viewed in full, one direct view per file, in this order:
- shared-read-list.json (17 entries)
- 01-snapshot.json
- 02-articles-01.txt to 02-articles-07.txt
- 03-retained.diff
- 04-declarations.json
- 05-relevant-families-01.xml, -02.xml and -03.xml
- 06-publisher-evidence.json (full, forceReadLargeFiles)
- 06c-integration.json
- 08-article-delta.diff
- 09-revision-bindings.json

**Delta evidence** `...\files\b231-66dbf3803224-delta-evidence\`, each in full:
- revision-sources.json
- jmdict-entries.xml (1603340, 1477190, 1518220, 2085880, 2520180, 1265100, 1625090, 2846113)

**Live pages:** none in R2. I relied on the publisher notes and hashed-capture short clauses in the packet. My R1 live checks are carried over: Kotobank 蒼白 553047 (Digital Daijisen) and 蓮 601328 (Digital Daijisen, 日国, 字通).

**Not done:** no Git, commands or other reports. I did not check rendering, handset behavior or the content of the linked cards 邦画 and 斜.