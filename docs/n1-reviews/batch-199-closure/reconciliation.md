# B199 review reconciliation

Snapshot: corrected signed local `f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7`,
initial `a889f372d60b56792c7d8e768c6448e7d799aaf5`,
accepted base `8be6fc0e22dc1a0eea45ad2467f9b73316adb79b`.
Content version: `863bba5d5ea68add`. This closure does not itself publish the cards.

Scope: ten new kanji, fifteen new words and thirteen retained kanji.
Initial reviewers read the complete shared article sample. Their original reports,
limits and actual-model receipts remain separate from the corrected-snapshot confirmations.

| Facet | Actual response model | Initial / confirmation responses | Final bounded verdict |
|---|---|---|---|
| Correctness | `claude-opus-5.5` | 25 initial + 4 serial-recheck / 39 | Correctness CLEAN; scoped coverage CLEAN |
| Consistency and quiz safety | `gpt-6.2-sol` | 80 / 62 | Consistency/quiz safety CLEAN; scoped coverage CLEAN |
| Comprehensibility | `gemini-4-neon` | 89 / 32 | Comprehensibility CLEAN; scoped coverage CLEAN |

These are observed response models, not only launch labels. No model ranking is
inferred from disjoint facet assignments. CLEAN means no actionable defect established
in the inspected scope, not exhaustive correctness or native-speaker certification.

## Findings and disposition

| Underlying observation | Original reports | Disposition and evidence |
|---|---|---|
| Context-free exhibition overlap | Consistency F1, moderate | **Resolved.** 陳列 directly excludes 展覧会. Complete families 1432210 and 1440660 support the overlap. Four-card forward, reverse and third-target co-presence changes from 32/32 to zero in each case. The real one-edge delta adds no modeled or sampled labels in either endpoint's neighborhood. |
| Stale 審 companion note | Correctness F2; consistency F2; comprehensibility F2, minor | **Resolved.** Both 審判/判 and 陪審/陪 are named and linked. |
| Missing 陶 companion on 器 | Correctness F3; comprehensibility F3, minor | **Resolved.** The inventory includes 陶 from 陶器. |
| Missing 御 allocation in 御霊 | Correctness F4; comprehensibility F1; consistency optional, minor | **Resolved.** The new み- row allocates 御=み and 霊=たま, without changing legacy curation. |
| Ambiguous みやび grammar implication | Consistency F3, minor | **Resolved.** 雅 acknowledges independent noun/な-adjective uses in family 2056470, separately from recognition-only selection. |
| 陶器/すえき spelling order | Correctness F1 | **Withdrawn as a defect.** The original did not claim frequency. Actual Seisenban and Heibonsha evidence does not justify inferring usual spelling from JMdict ordering. The neutral two-spelling rewrite is an optional improvement. |
| 霊 secondary-reading qualifications | Correctness O1, optional | **Resolved optional clarification.** Source-backed archaic/sense labels distinguish standalone readings from current compound リョウ. |

Other optional suggestions remain optional and unchanged: the 奴 reading-row link,
花's rendaku note, 陳's terminology/header signposting, 陶's component gloss, and
the inherited 審 filler. No actionable defect remains in the assigned sample.

## Evidence gained in confirmation

Correctness examined six actual headed dictionary inspections, one complete Kanjipedia
page and targeted reading/meaning/formation excerpts for the other nine characters,
plus three formation images. These are bound caches, not fresh retrieval or nineteen
whole-page reads. The original consequential external-source uncertainties are closed
at that source level. Two unbound variant images were checked by accompanying text.
Full proprietary pages and entry text are not in this archive.

Consistency read all fifteen new-target modeled label sets: 1,893 distinct displayed
rows reconstruct 5,874 target-label relations. Grouping removes repeated text, not
target coverage. No sampled outside-tier labels occur for these fifteen targets in
the corrected packet. All ten new kanji choice sets, the complete missing counterpart
family, source-record shards, changed older endpoints and the exact-base census receipt
were inspected. This does not independently dictionary-audit every secondary sense of
every older candidate or certify arbitrary pools/SRS queues.

The exact accepted-base census confirms 1,008/1,228 additions delivered, comprising
1,002 N1 and six preserved N2; 220 remain, including 25 Joyo and 195 name-use.
The ten local B199 cards are not counted as delivered by this closure. Four pre-existing
source members and 妖 remain separate.

All 21 reading dispositions, 15 card-qualified offered keys and 28 reciprocal mappings
remain. The keys are not globally unique kana strings. The source packet contains 134
complete families; 238 is the writer's consolidated inspection count, not a reviewer's
personal source-read count.

## Execution and visual evidence

One original correctness response issued two overlapping views. The initial report,
raw receipt, erratum and subsequent serial reread of both affected files are preserved.
The overlapping common-04 view was a repeat, and shared article/diff delivery is still
complete after excluding those calls. This recovery is not a fresh blind review and
does not relabel the original run compliant. Other initial reviews and all confirmations
have one tool request per response; no cross-reviewer tool overlap is present.

All nineteen corrected images were actually delivered to and inspected by the original
comprehension reviewer: fourteen complete desktop/mobile pages and five real right-edge
table captures. The writer also inspected all nineteen. They use GitHub Markdown API
plus responsive CSS in headless Edge at 1280x900 and 390x844, not Android or a physical
phone. Unchanged bodies retain their original image coverage.

The comprehension report's shorthand about ten retained articles "without captures"
means not visually inspected by that reviewer: the captures exist in the original
76-image set, whose uninspected files its initial report explicitly identifies.
No additional reviewer coverage is inferred from their existence.

## Raw failures and bounded reconciliation

- The first corrected audit remains exit 1. Four missing retained-edit records on
  器/審/御 were synchronized; the unchanged official audit then passed separately.
- Legacy lint remains 27 errors/29 warnings: 17 obsolete new structure/phonetic
  diagnostics and 10 inherited errors/29 warnings. Only the exact old 御 missing-み-
  row error is resolved; baseline equality is not approval of every older explanation.
- `reading_options` remains exit 1 on 陣/ちん, 陶/よう and 霊/ろう. Its independent
  three-slot fallback superset differs from slot-aware production/Starter/one-holder
  modeling. Zero drawable witnesses in those bounded models is not zero latent collisions.
  The earlier 44 focused pools are unchanged-input evidence, not fresh native execution.
- The strict metadata assertion remains red on two bibliography-title matches.
  The contextual reconciliation preserves those raw results. The first runner import
  failure is distinct and was resolved using the required existing wrapper.
- All 25 new articles and 37/38 whole touched articles pass readability. Whole-file
  審 still fails on inherited filler, reproduced at the exact base; both changed
  passages pass separately.

The corrected local archive verifies 11,189 runtime hashes and deterministic indexed
packages containing 11,190 entries including the manifest. The 42 word-pair and 103
kanji-pair models, actual one-edge delta and unpaired-target checks retain distinct
provenance. Co-presence is not a wrong-answer count.

Public signatures, exact CI, immutable GitHub ZIP and anonymous indexed-package receipts
remain publication gates. Native Android/device/font/touch behavior, native-speaker
acceptance, every older corpus sense and arbitrary future/custom pools remain outside
this closure. The separate #73 repair follows the accepted publication boundary;
Android #147 remains deferred until final N1 coverage.
