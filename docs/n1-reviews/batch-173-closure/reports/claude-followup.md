## Snapshot
- **Revision confirmed:** 160418ccc5225d39910ef606eac43bd8eec30228.
- **Original snapshot:** 247c12b5c0f271d2117086e4c27e03d3f3e6f62a.
- **Reviewer:** Claude Sonnet 5.5 (model ID claude-sonnet-5.5).

## Scope
- **Facet:** correctness and scoped coverage only, limited to the revised passages and regressions.
- **Read:**
  - confirm-articles-1 and 2 (8 complete articles).
  - confirm-diff-1.
  - confirm-source-evidence.json.
  - confirm-comparison-families.xml.
  - confirm-comparison-1.txt, which holds the existing 乗車, 配達, 電話, こらえる and 代わり articles.
  - primary-1 and primary-2, for the pinned JMdict entries 1279050, 1481300, 1250680, 1250650, 2021030 and 1594520.
- **Not reviewed:** the other confirm-* files, quiz safety, consistency and comprehensibility.

## Verdicts
The diff touches only the eight listed word articles. No kanji card changed.

| Article | Correctness / scoped coverage | Basis |
|---|---|---|
| 控え | CLEAN | The added 代わり comparison matches JMdict 1590770 sense 1 ("substitute; replacement") and the existing 代わり.md. The reserve/backup sense matches 1279050 sense 1. |
| 控える | CLEAN | The added こらえる comparison matches 2827352 sense 1 (endure) and sense 2 (restrain), and the existing こらえる.md (笑いをこらえる). |
| 搬送 | CLEAN | "搬送 also has a delivery sense" is supported by 1481300 sense 1 ("transportation; conveyance; delivery"). 配達 1473140 is "delivery", and 配達.md agrees. はんそう is correct. |
| 搭乗 | CLEAN | The 乗車 gloss matches 1355270 ("boarding a train, bus, etc.; getting into e.g. a taxi") and 乗車.md. The comparison does not claim that the two words are exclusive. |
| 携える | CLEAN | The explanation now names the actual 訪ねてきた (たずねてきた, "came to visit"), which matches example 2. The 携えていった explanation matches example 1. Sense 2, "take along (someone)", supports the closing remark about taking a person along. |
| 携帯 | CLEAN | The 電話 comparison matches 1443840 (sense 1 phone call, sense 2 telephone device). ケータイ is a kana-only reading in 1250680 and fits sense 2. |
| 摂る | CLEAN | "We get vitamins from meals." is declarative, matches the plain-present Japanese, and agrees with the article's non-recommendation note. It matches 2021030 ("to take (e.g. vitamins)"). |
| 絞る | CLEAN | The new label before the 搾る example matches 1594520 sense 2 ("esp. 搾る", "squeeze (fruit to extract juice)"). The "spelling preferences" wording matches the "esp." tags on senses 1 and 2. |

- **Related entry IDs:** every one added to a "Dictionary:" line resolves to the intended entry: 1590770, 2827352, 1473140, 1355270 and 1443840.
- **Regressions:** none found. Frontmatter, sense citations and unchanged passages are intact.

## Findings
- **Consequential unresolved claims:** none.
- **Demonstrated defects:** none remaining.

### Reconciliation of my earlier items
- **摂る translation (my Finding 1):** RESOLVED. I was objecting to an imperative gloss on a plain-present sentence, which also read as advice, not to plain-form instructions in general.
- **控え reserve sentence (my Finding 2):** WITHDRAWN as a finding and kept as optional. I have no contrary evidence. 1279050 sense 4, "waiting one's turn", is a separate sense, so it does not make 試合を待つ wrong for a reserve.
- **携える direction explanation (my optional):** RESOLVED.
- **搾る example (my optional):** PARTIALLY RESOLVED.
  - The explicit label before the example is now present.
  - The 汁 wording is unchanged and optional.
- **Unchanged optionals:**
  - the 携える register note;
  - the 控除 example naturalness;
  - the kanji-card omissions (搭 のる/のせる, 搬 はこぶ, 摂 か.わる).

### Erratum to my original report
My 搬送 row said "the うんぱん handakuon is correct". That claim belongs to the 搬 card (運搬), not to the 搬送 article. 搬送 is はんそう with no handakuon, which is correct against 1481300. This was a wording slip in my report, not an article defect.

## Optional
- **絞る.md:** the unchanged sentence "絞る is also used for squeezing a lemon" is compatible with the "esp." tags. The author's evidence file records no lemon-specific 絞 attestation, so it is an inference. It could read "搾る is the especially common spelling for this sense, not the only one."
- **控え:** ベンチで出番を待っていた would show the reserve role more explicitly. This is polish only.

## Limits
- I made no fresh web fetches.
- The Kanjipedia and Daijisen observations in confirm-source-evidence.json are the author's page observations, not independently verified.
- I did not review the reading-cutoff proofs, the quiz-exclusion regression, or reachability.
- I raised no 利用 label item, so I have nothing to withdraw there.
- There is no native, device or native-speaker verification.
