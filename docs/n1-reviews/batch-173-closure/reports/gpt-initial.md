**Snapshot:** `247c12b5c0f271d2117086e4c27e03d3f3e6f62a`, against `7efdce1e1e2d2f5cbd674eead6591606557f8dd3`. No uncommitted material included. Five word cards need meaning-quiz fixes; no valid reading was shown to be graded wrong.

**Scope:** Independent read-only review by GPT-6.2 Sol. Read all 27 new articles and the actual changes to nine reused articles. Reviewed consistency, meaning and reading quiz safety, navigation, source records, counts, manifest integration, and scoped coverage. General linguistic correctness and comprehensibility were not reviewed.

**Verdicts:** Each verdict applies to every article named in its row. Reused articles were assessed only for their changes.

| Articles | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| Kanji: 排、控、措、搬、搭、携、搾、摂、摘、撤 | CLEAN | CLEAN |
| Words: 指摘、排除、控除、措置、携える、携わる、搾る、搾取、摂る、摂取、摘む、撤回 | CLEAN | CLEAN |
| Words: 控え、控える、搬送、搭乗、携帯 | NEEDS FIX | CLEAN |
| Reused: kanji 乗、取、回、帯、指、置、送、除; word 絞る | CLEAN | CLEAN |

**Findings:**

| Severity | Demonstrated meaning-quiz defect and remedy |
|---|---|
| Moderate · `words/搭乗.md`, `title` and `quiz_exclusions` | **搭乗 ↔ 乗車.** The list excludes 乗る but not 乗車. “Boarding a vehicle” is defensible for 搭乗, and the same broad English prompt does not rule out 搭乗 when 乗車 is the target. 乗車 scores 10 above the last slot for 搭乗; the reverse also scores 10 and is drawable (`gate-word_quiz-9`, `-21`). JMdict **1447400 sense 1** explicitly covers boarding a ship or aircraft. Exclude 乗車 or narrow its displayed gloss to the ground-transport usage it teaches. **High confidence.** |
| Minor · `words/搬送.md`, `quiz_exclusions` and **Synonyms and antonyms** | **配達 → 搬送.** The direct exclusions cover 輸送 and 運ぶ, but the reverse audit can offer 搬送 for the bare English prompt “delivery” (score 5 at the cutoff, `gate-word_quiz-21`). “Delivery” is explicitly in JMdict **1481300 sense 1**; the hospital sense does not disqualify that answer. Exclude 配達 or make its prompt specify delivery to the recipient. **High confidence.** |
| Minor · `words/携帯.md`, `title`, `quiz_exclusions`, and the forgotten-phone example | **携帯 → 電話.** The forward tier can display “telephone” (score 7, `gate-word_quiz-11`), a defensible translation of the phone sense alongside the intended “carrying with one; mobile phone.” JMdict **1250680 sense 2** records the abbreviation of 携帯電話. Exclude 電話; retain both taught senses. **High confidence.** |
| Minor · `words/控える.md`, `title` and the sweets example | **こらえる → 控える.** The reverse tier can offer 控える for “endure; hold back” (score 5, `gate-word_quiz-17`). Unqualified “hold back” fits 控える under JMdict **1279060 sense 1**, even though “endure” does not. Exclude こらえる or qualify the restraint glosses. The reachable “detain; hold someone back” for 引き止める is distinguishable by its object and is not the same defect. **High confidence in reachability; medium confidence in ambiguity.** |
| Minor · `words/控え.md`, `quiz_exclusions` and the reserve-player example | **控え → 代わり.** “Substitute; replacement” is drawable (score 5 at the cutoff, `gate-word_quiz-5`). “Substitute” is defensible for the reserve-player use taught by the card, supported by JMdict **1279050 sense 1** (“reserve,” “spare,” “backup”). Exclude 代わり rather than relying on the unrelated retained-copy gloss to break the tie. **Medium confidence.** |

The ten new kanji have three usable, distinguishable **meaning** labels in the supplied full pool. The eleven older kanji that need meaning fallback cannot draw a new card in the supplied reverse inventory. For **kanji readings**, the exact reachability model, unlike the rough tier listing, shows that 控・携・摂 always fill their selected kun prompts from curated options: 控’s のぞく／つげる, 携’s はなれる, and 摂’s かわる are latent, not drawable in the modeled full, Starter, or one-holder cases. The supplied old-target reverse reading cases likewise show no new exposure.

For **word readings**, `native-word-reading-builder.txt:256–267` seeds `used` with the correct reading and deduplicates exact strings across mutations and corpus choices. Thus 絞る cannot add another `しぼる` for 搾る (JMdict **1594520 sense 2**), nor 取る another `とる` for 摂る (**1326980 sense 7**, **2021030 sense 1**). The genuine `つまむ` for 摘む (**1598080 sense 1**) is in neither its generated nor its cutoff-reachable corpus choices (`gate-word_quiz-14`). **Audit defect, not a demonstrated learner defect:** `gate-word_quiz-9` prints only 装置 `そうち` at the top corpus tier for 措置. When `そうち` is already chosen as a mutation, the native scan skips it and continues to a lower tier. The printed cutoff is therefore incomplete; the pinned 措置 entry **1396530** lists only `そち`.

Navigation and accounting agree with the snapshot: 17 support pairs plus 10 reused-kanji backlinks make **27 reciprocal pairs**; 絞る also links back to 搾る. The **21 frozen reading dispositions** give 17 selected raw readings and 15 prompt keys after stem deduplication for 控 and 携. The pinned source families support the selected pairs; the legacy metadata scan flags inherited omissions or substring matches, not a missing new support record. Both manifest extracts identify the exact commit and show **37 additions** (27 articles, 10 strokes), **nine modifications**, no removals, and **10,278 runtime hashes** verified with no mismatches. Publication remains **748 of 1,228** delivered; the 480 undelivered include these ten local drafts.

**Optional:** Link and contrast 乗車 in the 搭乗 article after fixing the quiz pair. The existing 乗る comparison serves a different purpose.

**Limits:** Used the supplied pinned JMdict extracts, frozen metadata, and recorded external observations; no fresh web fetches. Reviewed relevant reverse pairs, not every one of the 2,459 modeled word-meaning pairs. The word-reading cutoff discrepancy limits claims of exhaustive fallback reachability, and the separate label extract disagrees with the article and audit on 利用’s title; that pair is excluded either way. No native execution, device or native-speaker verification, live-loader check, or publication acceptance.
