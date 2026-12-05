B200 independent review — facet: linguistic CORRECTNESS + SCOPED COVERAGE (first blind reviewer, read-only)

## Snapshot
Candidate 98790369cb1f6a32d6b6d3f6b303dcd237744721; base 07b940e6fa74080a213b242ed3933f0698a1aae4; contentVersion 0b9ae15a0c09faaf. Primary source: the immutable packet b200-packet-98790369cb1f. I did not read the worktree or the mechanical supplement.

## Scope (actual reads)
- **Packet files read:** snapshot.txt, inventory.json, rubric-01, format-01, common-01..04 (the 26 new articles in full), reused-01/02 (the 12 retained articles in full), changed-01 (retained diffs), frozen-01 (KANJIDIC rows), primary-01 (all 18 primary JMdict entries), families-01/02/03 in full, external-01 (the Kanjipedia records for all 10 kanji, the formation notes and the Kotobank word observations; I did not read external-02) and kanji-須.md in full.
- **Targeted family reads:** families-06 (分かつ 1502920, 分ける 1503000), families-07 (翔る/駆ける 1570710, 齣 1575510), families-08 (餓死 1587980, 飢饉 1591080, 髭 1601810 head) and families-09 (須らく 2008440, しくしく 2121270, すべし 2146380, 頻く頻く 2426010, 騎 2516940, 齣 2614010/2614020, 頒つ あかつ 2760620, 須臾 2835322).
- **Targeted greps:** content-contract-01, format-01 and rubric-01 for the tag and phonetic rules, plus the article files for line evidence.
- **Not read:** families-04, families-05 except one grep hit, the rest of families-06..09, source-record-*, pin-01, article-bindings-01, quiz-readingDispositions (seen only through grep hits) and comparison-01..36. I made no network fetches; the stored source observations are treated as supplied evidence.
- **Model identity:** not exposed to me.

## Verdicts
Each line gives correctness, then scoped coverage.

**New kanji cards**
- 韻: CLEAN / CLEAN
- 須: CLEAN / CLEAN
- 頑: CLEAN / CLEAN
- 頒: CLEAN / CLEAN
- 頻: CLEAN / CLEAN
- 顧: CLEAN / CLEAN
- 餓: CLEAN / CLEAN
- 駆: CLEAN / CLEAN
- 駒: CLEAN, with one Low wording nit (F1) / CLEAN
- 騎: CLEAN / CLEAN

**New word articles**
- 韻, 余韻, 必須, 頑固, 頑な, 頒布, 頻繁, 顧客, 顧みる, 飢餓, 駆使, 駆ける, 駆る, 駒, 騎手, 騎士: all CLEAN / CLEAN.

**Retained articles (changed edits only)**
- Kanji 余 使 固 士 客 布 必 手 繁 飢: CLEAN / CLEAN. The edits only add Common-words links and metadata.
- しきりに: CLEAN / CLEAN. The 頻 = しき allocation matches 頻りに in 1005480.
- 飢える: CLEAN / CLEAN. 餓える is an unflagged kanji form, 饑える is rare, and かつえる is restricted to 飢える/餓える, all as 1224080 shows.
- 飢餓 gloss "starvation; hunger": within JMdict 1224090.

## Verified claims
All of these are confirmed against the packet evidence.

**KANJIDIC metadata.** Front matter matches frozen-01 for all 10 kanji: strokes, radicals, and on/kun rows. Every non-quiz reading is labeled source-only.

**須**
- すべからく: 須らく/須く, "usu. with べし/べき", sense 2 tagged "non-standard usage", usually kana (2008440).
- すべし is a kana expression meaning "should/ought/must do" (2146380).
- 須臾 しゅゆ is "moment" (2835322).
- 髭/鬚/髯 family (1601810).
- Kanjipedia: ま.つ, もち.いる, もと.める. The formation is the meaning-based 頁+彡 account, with 須 as the original graph of 鬚; the `compound` tag fits it.

**頒**
- 分かつ sense 2 carries "also written as 頒つ" (1502920).
- 頒ける is search-only, with "also written as 頒ける" on the "to sell" sense (1503000).
- An archaic yodan 頒つ reads あかつ (2760620).
- Kanjipedia: し.く, まだら; 分 as phonetic.

**頻**
- 頻く頻く/頻々 しくしく is archaic, "incessantly" (2426010), distinct from しくしく "weeping" (2121270).
- Kanjipedia: ビン, しき.る. The formation is meaning-based, so `compound` with no phonetic is correct.

**必須.** The readings ひっす (P), ひっしゅ and ひっすう are all in 1487540. Its POS includes adj-no, adj-na and n, and Kotobank supports both 必須な and 必須の.

**駆ける / 駆る**
- 翔る (1570710) is a godan かける: "usu. 翔る" for soar/fly, and sense 2 is a "rare term", "usu. 駆ける", run. The article's wording is accurate.
- 駆ける (1244720) has senses run, gallop, and archaic charge; 駈ける is another spelling.
- 駆る (1244840) has senses spur/impel and "drive at high speed (e.g. a car)"; 駈る is another spelling.

**駒 / 騎**
- 駒 (1244930): 1 is piece, 2 is archaic horse/foal, 3 is bridge. "Older or literary" is a fair learner paraphrase of "archaic".
- 齣 こま is a film or comic frame (1575510).
- 騎士 (1224110) is a historical term: medieval knight, and samurai on horseback.

**Other word glosses**
- 頻繁: "incessant" is in 1491050.
- 余韻: senses 1–3 (1543930).
- 顧みる: senses 1–3, sense 3 "usu. in the negative", so 危険を顧みず fits (1267870).
- 顧客: こきゃく (P) with こかく as an alternative (1578540).
- 頑な: the bare spelling 頑 is listed (1217650).
- 飢饉: sense 2 is "chronic shortage" (1591080).
- 駆使: sense 2 is working someone hard (1244850).

**Phonetics.** 員, 元, 分, 雇, 我, 區 (old form 驅), 句 and 奇 all match the Kanjipedia formation notes.

**Example sentences.** All of these are natural, with correct translations and readings: 野原を駆けている, 馬を駆って, 好奇心に駆られて, 会場で小冊子を無料で頒布した, 騎手が馬に乗った, 映画の余韻に浸る, 危険を顧みず, 頑なに拒んだ, 頑固な汚れ.

## Findings
**F1 — Low — correctness (wording) — kanji/駒.md:46** (packet kanji-駒.md:46)
- **Claim:** The note says 拘 and 釣 have "similar hooked right-hand outlines". In fact 拘 (扌+句) contains exactly the full 句 component; only 釣 (金+勺) is merely similar.
- **What still holds:** The conclusion that only 駒 combines 馬 with the full 句 is true.
- **Learning impact:** Small. A learner might not realise 拘 shares 句 exactly, which is the very reason it is a good distractor.
- **Remedy (optional):** Say something like "拘 has the same 句 with 扌; 釣 has 金 with a similar-looking 勺."
- **Confidence:** High on the glyph facts; the impact is low.

No other findings.

## Optional
- 駆 `phonetic: 區` gives the old-form phonetic. It agrees with Kanjipedia's 驅 account, and the body explains the modern shortened 区. Acceptable; noted only so the integration reviewer is aware.
- The 須 card omits Kanjipedia's しばら.く. This is not required because there is no encyclopedic-completeness mandate, and the 須臾 note already conveys the "moment" link.

## Limits
- I did not read the 241 comparison articles (comparison-01..36), so I did not verify the correctness of linked comparison targets beyond the claims made in the new or changed articles.
- I did not read external-02, source-record-*, pin-01 or article-bindings-01. Families-04/05 and most of 06–09 were read only for targeted entries.
- I made no fresh network retrieval. Kanjipedia and Kotobank observations are as stored in the packet.
- Quiz-code/integration and visual comprehensibility are unreviewed and assigned to others.
- My confirmation that the dictionary evidence supports these claims is not a native-speaker naturalness certification beyond my own judgment of the example sentences.