**Snapshot:** B179 `de18b6e7b941b2d742d67675f97ef8278ae0bf46` against `fcc8760acefe51cf63654b5eda239c0ae0318fdb`. **All three original findings are resolved.** No new regression was established in the bounded review.

**Scope:** Read-only confirmation of all `confirm-*` files, the seven revised articles and their exact diff, and the full 人命・関連・議論 comparison articles. I checked the actual labels, exclusions, forward and reverse fallback, reading options, navigation, source records, counts, and manifest. I used the 142 pinned families from the initial review and inspected the three additions, for 145 total.

**Verdicts**

| Revised articles | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| `kanji/添.md`, `kanji/漂.md`, `kanji/漆.md` | **CLEAN** | **CLEAN** |
| `words/交渉.md`, `words/淑女.md`, `words/漂流.md`, `words/生涯.md` | **CLEAN** | **CLEAN** |

**Correctness:** Not reviewed. **Comprehensibility:** Not reviewed.

**Findings**

1. **Resolved — 生涯 / 人命.** `words/生涯.md` changes the actual quiz title from “life; lifetime” to “a person's whole lifetime,” excludes 人命, and links to the comparison. The new passage distinguishes the whole time span from human life that can be saved or lost (JMdict `1378840`, senses 1–2; `1369400`, sense 1). Both directions reached the initial full-pool cutoff; neither reaches the revised one.
2. **Resolved — 交渉 / 関連 and 議論.** `words/交渉.md` excludes and links both comparisons without dropping either taught sense. The original full-pool cutoff admitted 関連 for 交渉 and 交渉 for 議論, but not the opposite directions. Both pairs are now blocked symmetrically. The distinctions match JMdict `1272110`, sense 2, and `1216060`, sense 1, for connection; `1272110`, sense 1, and `1226160`, sense 1, for discussion.
3. **Resolved — 添 source citation.** `kanji/添.md` now cites `1440810`, senses 1–2, for meeting expectations and accompanying. Its policy-or-standard wording is separately supported by the supplied Daijisen recheck of 沿う, sense 2, not generalized to physical routes. 寄り添う remains the linked support word for `そ.う`.

`confirm-meaning-regressions-1`–`4` compare the three pairs against **actual initial metadata**, including 生涯’s old title: **1,200 full-pool draws and 600 four-word partial-pool draws** across six target directions. All six partial cases could draw the pair before; afterward they retained two wrong choices without restoring the excluded word. The separate **46-pair, 18,400 full / 9,200 partial** proof removes exclusions from the revised tree as a counterfactual; it is not the initial snapshot. I reviewed both fallback-label files, including samples outside the printed cutoff. No newly exposed equivalent answer was established. For example, 才媛 and 美人 test talent and appearance, not 淑女’s refinement; 生きる is a verb, not the noun 生命.

The only front-matter changes are the three exclusions and 生涯’s title. The 27 reciprocal support pairs remain intact; all 16 principal spellings retain qualifying priority and no new word has a JLPT assignment. The 22 reading rows still yield 16 selected rows, 15 offered stems (添 shares `そ`), and six source-only rows. The revised 漂 card retains the bleaching example 漂白 (`1489280`, sense 1) without changing reading metadata; 漂流 adds a source for its qualified waterborne use; 淑女 names the slang sense separately (`1337350`, sense 2), without changing the ordinary-sense quiz label.

`confirm-manifest-1.txt` records exactly seven changed runtime hashes versus the initial draft, with the ten stroke hashes unchanged. Revised version `78008dfe2d662113` has 10,465 verified runtime hashes and no missing or mismatched paths. Against the batch base, the footprint remains **36 additions, 14 modifications, zero removals**. Delivery remains **808/1,228**; the 420 undelivered include these ten local drafts.

**Optional:** 添付’s unchanged “attachment; appending” label could foreground files and documents (JMdict `1440880`, sense 1). Reachable 追加 “addition; supplement” is related, but the revision does not establish a second defensible answer. No fix is required.

**Limits:** The reading concern is **resolved only for the modeled pools**. The unchanged Android `Words.kt` source separates meaning exclusions (lines 169–206) from exact-string reading deduplication (256–267). Across the 16 full-pool word-reading targets, 溝 never draws `こう` or `どぶ`, 漆 draws only `うるじ`, `うし`, and `しっき` as wrong keys, and the reverse 湿気/`しっき` case remains nondrawable. The conservative kanji 漆/`しち` flag **remains**: the exact full, Starter, and tested one-holder cases fill all three slots with 本・休・来, but that does not clear arbitrary pools. The prior 11 reverse kanji-meaning and 22 reverse kanji-reading checks remain bounded. The **37 inherited lint errors and 54 surviving warnings remain**; the two removed 添う metadata-scan warnings are separate.

Independent live dictionary access and modern standalone 渓/`たにがわ` remain **unverified**. The five Daijisen rechecks are supplied author observations, not fresh access by me; 渓/`たにがわ` remains explicitly source-only and unquizzed. The archive and static models do not verify deployment, native execution, or device behavior.
