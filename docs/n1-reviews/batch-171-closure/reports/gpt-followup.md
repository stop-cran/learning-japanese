**Snapshot:** B171 revision `3460524449213393dde54edca395a526e0e5bd8f`, compared with `7ec982034f0d9b1e8add4c90f83921eb867cc336`. **All original findings are resolved.** No new regression was established in the assigned facet.

**Scope:** Read-only confirmation of all 12 changed articles, the teaching diff, source evidence, and the word-option, reverse-quiz, manifest, and batch records. General linguistic correctness and comprehensibility were not reviewed.

**Verdicts:** **CLEAN** for consistency, meaning and reading quiz safety on the supplied paths, navigation, source records, and committed manifest integration. **CLEAN** for scoped coverage. The revision preserves the teaching examples, all 20 required reciprocal links, 21 reading dispositions, and 11 selected keys. The batch is still 10 new kanji, 10 new words, and nine reused articles. The delivery tally remains 728 of 1,228; the 10 B171 drafts are still among the 500 undelivered.

**Findings:**

| Original finding | Disposition and evidence |
|---|---|
| 把握–抑制 and 把握–支配 | **Resolved.** `words/把握.md` adds both exclusions. The labels retain the overlapping “control” branch (JMdict 1470910 s1, 1547290 s1, 1310270 s1), but `confirm-word-pairs.json` shows both target orientations blocked in the shared meaning option set. The option diff removes 抑制 from 把握, 把握 from 抑制, and 把握 from the legacy 支配 prompt. |
| 扶養–応援 and 扶養–維持 | **Resolved.** `words/扶養.md` adds both exclusions without changing “supporting dependents.” JMdict 1496990 s1, 1179840 s1–2, and 1158450 s1 substantiate the original “support” and “maintenance” overlap. Neither candidate remains drawable for 扶養, and the pair audit confirms the block in reverse. The word-option diff adds no replacement choices; reverse meaning pairs decrease from 1,467 to 1,465. |
| 握 source date | **Resolved.** The metadata block now reads “KANJIDIC2, 2026-11-02 snapshot” before the separate JMdict citations. |
| 本 surname citation | **Resolved.** The citation block removes JMdict 1755110, which describes a non-name homograph, and cites the separate names entry `やまもと【山本】`. The JMdict-only scanner still flags the homograph match; that is not a missing surname citation. Its other four flags are substring matches. |

The revised passages preserve the intended scope. The supplied author-fetched Daijisen evidence supports **曲 sense 7** in 戯曲 and **抹 sense 3** in 抹茶. Physical Jōyō PDF page 124 confirms `一把（ワ）`, `三把（バ）`, and `十把（パ）` as readings of 把 within those expressions, not whole-expression readings. 戒め’s added “precept” gloss matches JMdict 1609250 s2; 戯 retains the restriction of the old refinement sense to ざれる. 披露 now states the long vowel explicitly, and 暴露 stays within the disclosure examples while noting the recorded 曝露 spelling.

**Optional:** Citation deduplication and mirrored exclusions such as 披↔露 remain optional. 警戒–防止 and 披露–通知 remain non-findings: their reachable labels distinguish vigilance from prevention, and presenting or unveiling from notification.

**Limits:** The reverse meaning extract prints the actual fallback ties for all 11 legacy prompts; no B171 card enters them. The reverse reading port found no new non-name collision in the supplied KANJIDIC2/JMdict inventory and modeled pools. It does show `ろ` becoming drawable for **納・ナッ** when Starter borrows **露** as an additional holder; `ろ` is a KANJIDIC2 name-only reading of 納, outside on/kun coverage. The port does not cover arbitrary pools or a fresh character-dictionary sweep of older cards.

The supplied local Git archive audit verified **10,203 runtime hashes** with no missing or mismatched paths, and accounts for 30 additions, nine modifications, and no removals at content version `336a37e902bed5fc`. That closes the committed-manifest question, not live loading, a future remote ZIP, or publication. I did not recompute the hashes, fetch the cited sources afresh, or perform native-speaker, phone, or Android acceptance.
