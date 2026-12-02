**Snapshot:** `672c445d6ca5cef8ba9adb2582fa33a734436013`, compared with `820171441344d381647139af76c196de3a7a0639`. No uncommitted material included. Two minor navigation fixes; no demonstrated lexical quiz defect in the reviewed pools.

**Scope:** One blind, read-only pass by GPT-6.2 Sol (`gpt-6.2-sol`). Read all 26 new articles and all `changed-*` and `reused-*` files. Reviewed consistency and quiz safety, scoped coverage, navigation, source records, counts, and manifest integration. General linguistic correctness and comprehensibility were not reviewed.

**Verdicts:** Each article named in a row has the stated verdict. Reused verdicts apply to the changes, not the inherited article as a whole.

| Articles | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| `kanji/`: 舶、艇、艦、芳、菌、薪、薫、藍、藤 | CLEAN | CLEAN |
| `kanji/茎.md` | NEEDS FIX | NEEDS FIX |
| `words/`: 競艇、舶来、船舶、艦艇、艦隊、芳しい、芳香、茎、菌類、薪、薪炭、薫風、藍、藤、香る | CLEAN | CLEAN |
| `words/細菌.md` | NEEDS FIX | CLEAN |
| Reused `kanji/`: 態、来、炭、競、細、船、隊、類、風、香; reused `words/香り.md` | CLEAN | CLEAN |

**Findings:**

1. **Minor · Navigation and scoped coverage · `kanji/茎.md`, Notes, “the existing word 中心 (ちゅうしん).”** The card neither links the existing word nor explains why it enters the comparison. JMdict **1695530**, senses 1–2, lists both 中心 and 茎 under **なかご** (“core,” “tang”); **1424550**, sense 1, separately lists **中心／ちゅうしん**, with no 茎 spelling. State that distinction explicitly, link `../words/中心.md`, and cite both entries. Keep the current practice selection. **High confidence.**
2. **Minor · Navigation · `words/細菌.md`, Distinctive meaning, “The homophone 最近 (さいきん) …”** The homophone warning is useful but leaves the comparison card unlinked. `labels-21.txt` lists `words/最近.md` as “recently; these days”; JMdict **1295590**, sense 1, is the separate 細菌／さいきん “bacterium; bacteria” entry. Link `最近.md` at the warning. This is not a reading-choice collision: the selector deduplicates the exact answer さいきん. **High confidence.**

The **meaning selectors** enforce one-sided exclusions in both directions, including between wrong choices. The two selectors were checked against actual labels and fallback evidence: 26 kanji pairs and 78 partial fixtures; 33 word pairs and 66 directional fixtures. For example, 船舶 excludes ランチ because the displayed label includes “launch boat” (JMdict **2854169**), not because of the lunch sense. 香る and 匂う both offer “be fragrant” (**1589830** and **1599780**, sense 1), and are kept apart. 艦艇 and 艦隊 remain reachable for each other, but “naval vessels; warships” and “naval fleet; armada” distinguish the vessels from the organized group (**1214760** and **1214740**, sense 1). The ten checked existing kanji meaning fallbacks do not draw a new card.

The **reading evidence** keeps 芳しい／かぐわしい, 茎／なかご, and 薪／たきぎ out of the modeled wrong choices for their word prompts. The checked reverse word key 埃／あい remains unreachable. For retained 態, 月・北・小 fill the three wrong slots in every modeled N1, All, and Starter outcome; the attested **てい** (JMdict **1409160**, sense 1) stays out, including Starter plus 艇. Name-only exposures are separate: 芳／ほ in N1/All; 藤／と with 戸 in the one-holder model; and newly reachable reverse 蒔／まき with 薪 and 鮎／あい with 藍. None establishes a non-name lexical collision.

The **integration records** reconcile: 29 reciprocal mappings, 19 frozen reading rows, and 13 selected rows yielding 13 keys. 薫る is an unflagged alternate in JMdict **1589830**, sense 1; 薫り is a rare recognition spelling in **1589820**, sense 1. Neither belongs in the primary `kanji: [香]` array. The legacy alias warning and 18 structure diagnostics do not establish card defects under the supplied format and source records; the two inherited lint errors and 39 retained warnings are separate. Manifest `6e8f3fecd567f846` records 36 additions, 11 modifications, no removals, and 10,842 verified runtime hashes; the four packages total 10,843 files including the manifest. Main remains at **908/1,228** (902 N1 plus six retained N2), with 320 absent; the ten local candidates are not published.

**Optional:** Link 香水 from the bottled-perfume contrast in `words/芳香.md`; the distinction is already taught and the quiz pair is already excluded.

**Limits:** Native/Android acceptance and publication remain **UNVERIFIED**. The supplied ports are bounded: word-meaning evidence includes samples beyond an approximate cutoff, not exhaustive reachability; Starter borrowing checks are bounded to the stated pools. I spot-checked the larger label dossier rather than independently classifying all 3,668 labels. Manifest hashes and package results are supplied evidence, not independently recomputed; packet extracts are not raw Git blobs. Public source observations are from the packet, not fresh verification. No native-speaker or device verification was performed.
