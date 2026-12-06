B205 confirmation — CONSISTENCY/QUIZ-SAFETY + SCOPED COVERAGE (original reviewer). Read-only. One direct tool call per turn throughout this follow-up. No access denials.

Snapshot: 87919d6d087083f727bf01fd30513ef7aa9c5110. contentVersion 0f55c38aad02f21e. Accepted main 03ab49d3. Packet inventory SHA256 d23c7831…199ed verified, and all 28 listed file hashes match.

Verdicts for the seven corrected articles (consistency/quiz-safety | scoped coverage)
- kanji/啄: CLEAN | CLEAN. つつ.く is now a qualified source-only character reading. Selection is unchanged (quizOnyomi [タク], kun []). Line 48 still says to learn きつつき as a whole-word reading when the bird name キツツキ is written 啄木鳥. That matches the corrected words/啄木.md and is no regression.
- kanji/喬: CLEAN | CLEAN.
  - The 喬い たかい reference spelling rests on the carried Kanjipedia observation C3. It is not a JMdict pair.
  - Frozen たか.い is unchanged, quizKunyomi stays [], and native protection of たかい is unchanged.
  - The 高木 production advice matches the carried Nikkoku observation C2.
- kanji/嘉: CLEAN | CLEAN. 嘉日/佳日 is verified in family 1189840 (かじつ). 1617650 lists no 佳納. The new ID sits on the single Metadata line. The よい qualification matches 1605820, whose spellings do not include 嘉. The 佳 quiz exclusion stays coherent.
- kanji/圭: CLEAN | CLEAN. These are wording-only changes; the 字通 identification is carried observation H1.
- words/啄木: CLEAN | CLEAN. F1 is resolved.
- words/喬木: CLEAN | CLEAN. The only header change is quiz_exclusions [木, 大木, 杏]. The ledger exclusion record and scope match it. Native exclusions are symmetric, so declaring it on one side is enough. The new examples are recognition-in-text; I did not judge their naturalness.
- words/圭角: CLEAN | CLEAN. F2 is resolved.

Finding dispositions
- F1/S1: resolved. words/啄木.md now limits the whole-word allocation to きつつき. It names the regular たくぼくちょう and cites 1415740 and 1486250. Fresh family check:
  - 1415740 flags きつつき, けら and けらつつき as gikun/jukujikun, while たくぼくちょう is unflagged.
  - 1486250 is 琵琶 びわ, "Japanese lute", which matches the new biwa gloss.
- F2/S2: resolved. The 圭角 Dictionary line cites 1206110 sense 3 (角). The synonym line now states that the linked 角 article teaches corners and edges, separately from the figurative sense. Fresh checks: 1206110 sense 3 glosses are rough edges, abrasiveness, harshness and sharpness; comparison-01 words/角.md cites only senses 1–2.
- O2: my original "small tree" rationale is withdrawn as unsupported. The carried botanical sources classify the apricot as a medium/tall tree, a tall tree, or explicitly 喬木. The current 杏 label includes the tree, and 杏 already excludes the hypernyms 木, 植物 and 植木. The 喬木/杏 guard is a sound category/member exclusion; it is not synonymy.
  - Native witness, carried and partly read: the red/green file shows result lines 838 before the guard and 0 after. I did not recount the 768 partial plus 70 full-pool split.
  - Correction to my original O2: my own delivered projection (serial-projection-01) already showed 杏 in 喬木's forward tier as well as the reverse. O2 described only the reverse, so it under-reported the exposure.
- O1, O3, O4: they remain optional and unchanged. I agree with not promoting them.

Regressions
- None found in the changed passages or metadata.
- The runtime delta is still 19 additions and 4 modifications, with no removals, over the same 23 paths. 11309 runtime hashes verify.
- The committed packages are 4 zips with 11310 files at 87919d6d.
- The native current runs exit 0 at the corrected contentVersion, with the same Android source fb79ecd8:
  - kanji reading: 4928 draws, 0 failures;
  - kanji meaning: 0;
  - word meaning: 38 pairs, 0;
  - word reading: 0.
- These are finite selector witnesses only. They do not prove synonymy, Type grading, importer behaviour or arbitrary pools.
- Frozen metadata, selections, titles and levels are unchanged within the diff I read. I did not re-diff the four retained bodies or the 12 reciprocal pairs here; the runtime proof shows the same modification set.

Process correction
- My original report's claim of "strictly serial calls" was false.
- My shell commands did run one after another. However, three of my original responses each contained two parallel view calls:
  1. support-policy-01 and rubric-01 (13:54:46Z);
  2. the two reviewer-temporary b205reach.txt ranges, 1278–1300 and 1715–1750 (14:00:35Z);
  3. comparison-19 [45,120] and comparison-17 [162,270] (14:04:29Z).
- I reinspected each of the six serial-* excerpts one at a time:
  - Four are exact excerpts from the immutable original packet.
  - The two projection files are retained historical tool output. The temporary file was deleted, so they are not fresh reads of it and not a rerun.
- Their content matches what I relied on, and no finding changes except the O2 under-report noted above.
- This serial follow-up does not make the original run compliant. The original report stays as written, with this correction attached.

Evidence
- Fresh, complete reads:
  - snapshot, original-consistency-01, serial-process-correction-01;
  - common-kanji-01 and common-words-01;
  - review-diff-01 and review-diff-02;
  - family-index-01 and families-01 (all 15 complete entries);
  - source-addendum-01, comparison-01 (杏, 角), ledger-diff-01;
  - native-current-01, committed-packages-01, committed-runtime-01;
  - all six serial-* files.
- Partial: word-pair-red-green-01 (header plus matching lines only).
- Carried: publisher and botanical observations C1–C4, S-O2 and H1; the native JVM results; and the package and runtime proof outputs.
- Deliberately unread:
  - original-correctness-01 and original-comprehensibility-01, to keep my judgement independent;
  - word-cases-01, mechanical-summary-01, proof-bindings-01, render-locations-01;
  - all images;
  - the ten byte-identical shared articles. I make no new-read claim for those.

Limits
- Not certified: linguistic correctness and naturalness, comprehensibility, Kanjipedia and Nikkoku content (carried), rendering, fonts, Android, the importer, Type grading, and arbitrary custom pools.
- Limit L2 still applies: 哉/か and 叶/かの are protected only by pool composition, because they are absent from the metadata.