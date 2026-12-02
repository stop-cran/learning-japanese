## Snapshot

**Both original navigation findings are resolved.** B189 `ac362b4a642ba9f97fc14feae4636b61cddbd013` against `672c445d6ca5cef8ba9adb2582fa33a734436013`. No uncommitted changes included in the review.

## Scope

Original reviewer: GPT-6.2 Sol (`gpt-6.2-sol`). Read all 26 new and 11 reused articles, the 13-article diff, five complete comparison articles, all 211 pinned JMdict families, frozen metadata, and the listed confirmation evidence. Checked consistency, meaning and reading quiz safety, navigation, source records, accounting, manifest integration, and scoped coverage. The word-meaning pass covered all 3,668 printed label entries and their memberships across 39 targets, including fallback promotions. General correctness and comprehensibility were not reviewed.

## Verdicts

Each article listed in a row receives both verdicts.

| Articles | Assigned facet | Scoped coverage |
|---|---|---|
| New `kanji/`: 舶、艇、艦、芳、茎、菌、薪、薫、藍、藤 | CLEAN | CLEAN |
| New `words/`: 競艇、細菌、舶来、船舶、艦艇、艦隊、芳しい、芳香、茎、菌類、薪、薪炭、薫風、藍、藤、香る | CLEAN | CLEAN |
| Reused `kanji/`: 態、来、炭、競、細、船、隊、類、風、香 | CLEAN | CLEAN |
| Reused `words/`: 香り | CLEAN | CLEAN |

`中心`、`最近`、`香水`、`船`、`舟` were inspected as unchanged comparisons, not assigned standalone verdicts.

## Findings

- **Resolved — minor navigation and scoped coverage, `kanji/茎.md`, Notes.** The revised なかご bullet explicitly gives 茎／中子／中心 and links the separate 中心／ちゅうしん article. JMdict **1695530**, senses 1–2, supports “core; sword tang”; **1424550**, sense 1, supports “center; focus” and has no 茎 spelling. The link does not turn ちゅうしん into a support reading; practice still selects くき. High confidence.
- **Resolved — minor navigation, `words/細菌.md`, Distinctive meaning.** The homophone warning now links 最近／さいきん. JMdict **1295590**, sense 1, is bacteria; **1293780**, sense 1, is the temporal word. This was not a reading-choice defect: equal displayed reading strings are deduplicated. High confidence.

**No new actionable defect or consequential unresolved claim was established in scope.** The changed passages preserve the intended distinctions: `競艇` limits the comparison with ボートレース to the latter’s broad gloss (**1234200**, **2004710**, sense 1); `船舶` makes the small, hand-propelled 舟 association a tendency (**1602800**, sense 1); `薪` keeps the firewood senses overlapping (**1365010**, senses 1–2) and describes 薪能 as noh at night by a fire (**2146300**, sense 1). The 藍 and 藤 recognition examples remain outside practice. The attributed 芳しい example supports fragrant かんばしい without a frequency claim, and the 香る revision treats 風薫る五月 as a noun phrase without changing the primary spelling or array.

**Quiz evidence.** The confirmation has no exclusion-pair delta: **33 direct word pairs and 26 direct kanji pairs** remain. The modeled selectors honor the direct guards without restoring an excluded choice to fill a short pool. The actual ランチ label includes “launch boat” (**2854169**, sense 1), and 匂う includes “be fragrant” (**1599780**, sense 1); their relevant guards remain justified. Reachable 艦艇 “naval vessels; warships” and 艦隊 “naval fleet; armada” distinguish vessels from an organized fleet (**1214760**, **1214740**, sense 1). Reviewed promotions such as 材木 “lumber; timber” for 芳香 and 津波 “tsunami” for 薪 do not create a second correct answer. None of the ten checked reverse kanji meaning fallbacks drew a new card. In the bound reading model, かぐわしい、なかご、たきぎ did not surface as wrong keys for their respective word prompts; reverse 埃／あい stayed unreachable, and 態／てい (**1409160**, sense 1) stayed blocked by 月・北・小, including Starter plus 艇.

**Integration and accounting.** The exact correction proof records 13 changed bodies, zero changed headers, all 11 reused articles unchanged, 29 reciprocal mappings, and 19 frozen reading rows with 13 selected rows/keys. It preserves 209 original families and adds **1293780** and **2004710**. Manifest `e6a09a78d53641b0` records 36 additions, 11 modifications, zero removals relative to the accepted base, and 10,842 runtime hashes; four local packages contain 10,843 files including the manifest. The reading proof binds 5,615 word files. Published accounting remains **908/1,228** (902 N1, six N2); 320 are undelivered, including the ten local candidates. Current validation and audit pass in the packet, and raw reading options reports zero problems. Raw legacy lint is **not green**: 20 errors/40 warnings, versus 2/43 at the exact base and 2/39 retained after the 来・船・風・類 reference improvements. The delta is 18 obsolete-schema errors and one alternate-array warning: 薫る is an alternate in **1589830**, sense 1, not a reason to add 薫 to `kanji: [香]`.

## Optional

**Resolved — implemented optional polish.** `words/芳香.md`, Distinctive meaning, now links 香水／こうすい in the bottled-perfume contrast. JMdict **1517760** and **1283060**, sense 1, support the overlap; the existing exclusion remains. No further optional change is needed.

## Limits

**Resolved for this packet:** the initial meaning-label spot-check limit and focused pinned-entry discovery gaps. **Partially resolved:** the supplied exact-commit archive and package records strengthen the binding, but I did not recompute the hashes or rebuild the packages. Raw Git bytes, CRLF-normalized manifest hashes, and review-payload hashes are separate.

**Unresolved by design:** Python ports and bounded pools are not exhaustive semantic, native, device, or publication verification. 芳／ほ in N1/All, 藤／と with 戸, and the reverse 蒔／まき and 鮎／あい one-holder exposures are name-only, not non-name defects. External observations were supplied by the author, not freshly retrieved; the 芳 character-page extract omitted trailing same-radical navigation. The initial 13 out-of-packet file denials and one web denial were not retried. One further mistyped parent-path request in confirmation returned no content and was not retried; all successful reads stayed inside the packet.
