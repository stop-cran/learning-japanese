# JLPT study levels and sources

The `jlpt` field is a community study label, not an official assignment of an individual kanji, word or grammar item to an examination.
The [official JLPT FAQ](https://www.jlpt.jp/e/faq/index.html#anchor28) explains why vocabulary, kanji, and grammar lists
have not been published for the test revised in 2010. Official competence descriptions and sample questions are not exhaustive lists.

## Baseline

For **kanji**, use the community sets exposed by [kanjiapi.dev](https://kanjiapi.dev/):

- [N5](https://kanjiapi.dev/v1/kanji/jlpt-5): 79 characters in the snapshot inspected on 2026-10-08.
- [N4](https://kanjiapi.dev/v1/kanji/jlpt-4): 166 characters in that snapshot, excluding the N5 set.
- [N3](https://kanjiapi.dev/v1/kanji/jlpt-3): 367 characters in the snapshot inspected on 2026-10-09.
- [N2](https://kanjiapi.dev/v1/kanji/jlpt-2): 367 characters in the
  [snapshot retrieved on 2026-10-21](n2-source-snapshot.json). All are present after
  [25 independently reviewed batches](n2-review.md#final-project-verification-and-completion):
  365 additions and the preserved existing 珍 and 短 cards.
- [N1](https://kanjiapi.dev/v1/kanji/jlpt-1): 1,232 distinct characters in the
  [2026-11-02 implementation freeze](n1-source-snapshot.json). Existing members
  士・奇・怪・訳 were already present, leaving **1,228 additions**. The separate
  妖 exception is not a member of that source set. Count a source member taught earlier
  at [N2](#n3n2-supplementary-study-placements) once; do not make a second N1-labelled card.
  The [publication checkpoints](https://github.com/stop-cran/learning-japanese/issues/60)
  record delivery; the [source index](n1-sources/source-index.json) records membership, not delivery.

  The following are historical checkpoints. The twelve-card pilot added 幹・氏・扱・乃・凹・凸・矛・鷹・彗・漱・栞・莉;
  its [acceptance record](n1-reviews/pilot-native-single-import-acceptance.md)
  distinguishes local bounded owner-testing acceptance from publication.
  The published pilot and four-card [batch 002](n1-sources/batch-002-publication.json)
  delivered sixteen additions at that checkpoint, not complete N1 coverage.
  Three-card [batch 003](n1-sources/batch-003-progress.json), 苗・畔・畝,
  is now [published and verified](n1-sources/batch-003-publication.json) after
  independent two-family review, original-session confirmations and fresh
  Android/integration/publication checks. At that checkpoint they delivered
  **19 additions**: 23 source members plus 妖, with **1,209 still to deliver**.
  Three-card [batch 004](n1-sources/batch-004-progress.json), 杉・桐・柳,
  is [published and verified](n1-sources/batch-004-publication.json) after
  independent two-family review on the same signed snapshot, fresh non-skipped
  Android checks and combined-main/CI/exact immutable ZIP acceptance.
  At that checkpoint the published count was **22 additions**: 26 source
  members plus 妖, with **1,206 additions still to deliver**.
  Three-card [batch 005](n1-sources/batch-005-progress.json), 松・桃・梅,
  is now [published and verified](n1-sources/batch-005-publication.json).
  The [reconciliation](n1-reviews/batch-005-reconciliation.json) retains both
  blind model-family reports, original-session supplement, optional dispositions
  and the disclosed initial internal read overlap. Teaching is unchanged.
  The historical Android permission denial is preserved; exact-command
  parent recovery passed all four named cases without skips, then current-main,
  CI and every immutable public ZIP runtime hash were verified.
  The combined published count is **25 additions**: 29 source members plus 妖,
  with **1,203 additions still to deliver**. Compatible Android `f9b59a2` or
  later is required; physical-phone/general-release acceptance remains
  explicitly outstanding, not inferred from bounded owner-testing delivery.
  Its supporting words have no level inferred from these N1 kanji; reused
  松・梅・梅雨 retain their independently sourced N3 vocabulary levels.
  Two-card [batch 006](n1-sources/batch-006-publication.json), 栗・梨,
  subsequently passed its exact parent Android recovery and signed
  combined-main/CI/immutable-ZIP publication gates, reaching **27 published
  additions; 1,201 still to deliver** at `7b9f503`.
  [Batch 007](n1-sources/batch-007-progress.json), 柚・椿, is now
  **published and verified for bounded owner testing** after two blind
  model-family reviews and both original-session correction confirmations.
  Its [reconciliation](n1-reviews/batch-007-reconciliation.json) preserves
  the qualified garden-tree quiz finding, two conservative direct guards,
  optional dispositions and actual read/process limits.
  Its [publication record](n1-sources/batch-007-publication.json) preserves
  exact parent Android recovery, current-main/CI and every immutable public
  ZIP runtime hash, including the historical execution denial.
  Terminal `ef4b03b` delivered **29 additions; 1,199 still to deliver**.
  Its supporting words likewise have no vocabulary level inferred from
  their kanji. The compatible-client and outstanding physical-phone/
  general-release qualifications above remain unchanged.
  [Batch 008](n1-sources/batch-008-progress.json), 楓・楠, has
  **published and verified for bounded owner testing** after two blind model-family
  initial reviews and both original-session clarity confirmations. Its
  [reconciliation](n1-reviews/batch-008-reconciliation.json) preserves the
  localized maple cross-reference fix, original reports and actual limits.
  Its two necessary supporting words have no vocabulary level inferred
  from their kanji. Its [publication record](n1-sources/batch-008-publication.json)
  preserves fresh Android and combined-main/CI/immutable-ZIP acceptance at
  terminal `7d0fd6f`: **31 additions; 1,197 still to deliver**.
  [Batch 009](n1-sources/batch-009-progress.json), 杏・李, contains
  **published and verified bounded owner-testing cards** and two necessary plant-noun support articles.
  All six metadata readings are preserved; only あんず・すもも are offered.
  Its [reconciliation](n1-reviews/batch-009-reconciliation.json) preserves both
  blind model-family initials, the source-backed 杏 lexical-origin correction,
  both original-session confirmations and the disclosed confirmation-tool overlap.
  Its [publication record](n1-sources/batch-009-publication.json) preserves
  fresh non-skipped Android, combined-main checks, green CI and every immutable
  public ZIP runtime hash at accepted `add0c53`: **33 additions; 1,195 still to deliver**.
  Supporting-word levels are not inferred from their kanji; compatible-client
  and outstanding physical-phone/general-release qualifications remain unchanged.
  [Batch 011](n1-sources/batch-011-publication.json), 梓・橘, is
  **published and verified for bounded owner testing**, following
  [batch 010](n1-sources/batch-010-publication.json).
  Both blind model-family initials reviewed the same unchanged teaching;
  their [reconciliation](n1-reviews/batch-011-reconciliation.json) retains
  all original findings, optional dispositions and actual read/process limits.
  Fresh non-skipped Android, combined-main, green CI and all immutable public
  ZIP runtime hashes passed at accepted `84bdf2a`.
  Published coverage is **37 additions; 1,191 still to deliver**:
  41 named source members plus the separate 妖 exception.
  Supporting words have no vocabulary level inferred from their kanji.
  Compatible-client and outstanding physical-phone/general-release
  qualifications remain unchanged; this is not complete N1 coverage.

  [Batch 017](n1-sources/batch-017-publication.json), 蛍, is
  **published and verified for bounded owner testing** after the intervening
  batches. Both sourced readings are preserved and selected; one necessary
  support article and the existing N2 蛍光灯 component link were reviewed.
  Two-family textual reconciliation and bounded native inspection of the older
  螢 form retain their original process and failed-attempt limits.
  Fresh non-skipped Android, combined-main checks, green CI and every immutable
  public ZIP runtime hash passed at accepted `becadff`.
  Published coverage is **44 additions; 1,184 still to deliver**:
  48 named source members plus the separate 妖 exception.
  Supporting-word levels are not inferred from kanji; compatible Android
  `f9b59a2` or later and the outstanding physical-phone/general-release
  qualifications remain explicit. This is not complete N1 coverage.

  [Batch 019](n1-sources/batch-019-publication.json), 蚊, is
  **published and verified for bounded owner testing**, following
  [batch 018](n1-sources/batch-018-publication.json).
  Both full readings are preserved; only か is offered. The existing N2
  mosquito word retains its identity, level, reading and exclusion; only
  its component link changes. Two-family review, recovered fresh non-skipped
  Android, combined-main checks, green CI and every immutable public ZIP
  runtime hash passed at accepted `78ef50d`.
  Published coverage is **46 additions; 1,182 still to deliver**:
  50 named source members plus the separate 妖 exception.
  The compatible-client and outstanding physical-phone/general-release
  qualifications remain unchanged; whole-set reconciliation is pending.

  [Batch 020](n1-sources/batch-020-publication.json), 蝶, is
  **published and verified for bounded owner testing** with one necessary
  butterfly word article; its vocabulary level is not inferred from the
  kanji. The full sole on-reading is preserved and selected with linked
  support. Two-family review, recovered fresh non-skipped Android,
  combined-main checks, green CI and every immutable public ZIP runtime
  hash passed at accepted `e3eeeb3`.
  Published coverage is **47 additions; 1,181 still to deliver**:
  51 named source members plus the separate 妖 exception.
  The compatible-client and outstanding physical-phone/general-release
  qualifications remain unchanged; this is not complete N1 coverage.

  [Batch 021](n1-sources/batch-021-publication.json), 蚕, is
  **published and verified for bounded owner testing** with one necessary
  silkworm word article, not an inferred N1 vocabulary assignment.
  All four full source readings and their order are preserved; only かいこ
  is offered with its own linked support. Recognition and source-only
  dispositions remain distinct. Two-family review, recovered fresh
  non-skipped Android, combined-main checks, green CI and all 8,189 immutable
  public ZIP runtime hashes passed at accepted `f479944`.
  Published coverage is **48 additions; 1,180 still to deliver**:
  52 named source members plus the separate 妖 exception.
  Compatible-client and outstanding physical-phone/general-release
  qualifications remain unchanged; whole-set reconciliation is pending.

  [Batch 023](n1-sources/batch-023-publication.json), 鮎, is
  **published and verified for bounded owner testing**, following batch 022.
  All four full readings remain in source order; only あゆ is offered.
  Its necessary support article has no vocabulary level inferred from kanji.
  Two-family textual review, bounded native 广/鯰 fallback inspection,
  fresh non-skipped Android and combined-main checks passed. Green CI
  and all 8,195 immutable public ZIP runtime hashes were verified at
  signed acceptance `5fa725f`. Published coverage is **50 additions;
  1,178 still to deliver**: 54 named source members plus separate 妖.
  The compatible-client and outstanding physical-phone/general-release
  qualifications remain unchanged; whole-set reconciliation is pending.

Record the retrieved set and date when expanding coverage. Compare characters, not just counts. Existing cards for a level count
toward its coverage; do not create duplicate cards. Complete coverage of a level means all characters in its named source set, not an official guarantee
about every character that could appear in the exam. Earlier-level knowledge is still needed for higher-level study.

An API `null`, a missing entry, or a network failure does not authorize an inferred level. Check another identified learning source
and document any exception below. If evidence still conflicts, leave the decision unresolved rather than silently choosing a number.
Historical KANJIDIC levels are not modern N-numbers: [old Level 4 corresponds to N5, and old Level 3 to N4](https://www.jlpt.jp/e/faq/index.html#anchor13).

  [Batch 037](n1-sources/batch-037-publication.json), 蛇, is
  **published and verified for bounded owner testing**, after the intervening
  batches. All four on-readings and へび remain in source order; practice
  selects ジャ・ダ・へび, with recognition-only イ and qualified source-only ヤ.
  Two necessary support words have no vocabulary level inferred from the
  kanji; reused N2 蛇口 retains its identity and level.
  Original two-family review, confirmations, bounded native fallback/visual
  evidence and fresh non-skipped Android checks are retained with their limits.
  Combined-main checks, green CI and all **8,238 immutable-public-ZIP runtime
  hashes** passed at accepted `a1871eac`. Published coverage is **64 additions;
  1,164 still to deliver**: 68 named source members plus the separate 妖
  exception. Compatible Android `f9b59a2` or later and outstanding
  physical-phone/general-release qualifications remain explicit.
  This is not complete N1 coverage.

  [Batch 063](n1-sources/batch-063-publication.json), 倣, is
  **published and verified for bounded owner testing**, after the intervening
  batches. Full ホウ・なら.う and both practice selections are preserved.
  Necessary support 模倣 has no vocabulary level inferred from kanji; reused
  倣う retains its identity and metadata. Two-family review and bounded native
  acceptance retain their historical process and evidence limits. Fresh
  combined-main checks, green CI and all **8,317 immutable public ZIP runtime
  hashes** passed at signed acceptance `d656fe9d`. Published coverage is
  **90 additions; 1,138 still to deliver**: 94 named source members plus
  separate 妖. Compatible Android `f9b59a2` or later is required;
  physical-phone/general-release and whole-set acceptance remain outstanding.

## Documented exceptions

| Kanji | Repository label | Evidence and reason |
| --- | --- | --- |
| 分 | N5 | kanjiapi.dev returned `jlpt: null` on 2026-10-08. [Kanshudo](https://www.kanshudo.com/kanji/%E5%88%86) explicitly labels 分 N5; [JLPT Sensei's N5 list](https://jlptsensei.com/jlpt-n5-kanji-list/) includes it. These are community sources, not an official ruling. |
| 妖 | N1 | kanjiapi.dev returned `jlpt: null` on 2026-10-10. [Kanshudo's 妖 details](https://www.kanshudo.com/kanji/%E5%A6%96) explicitly display **JLPT: N1**. This is the kanji's level label, not an inference from its usefulness rating or school grade. |

With the 分 exception, the repository's N5 study set has 80 characters. Keep the card's `jlpt`, its `jlpt-nX` tag, and its facts line
in agreement. Reassess an exception if its cited evidence changes; do not overwrite it merely because the baseline still has no value.

### N3/N2 supplementary study placements

The [2026-11-06 supplementary source record](n3-n2-supplement-sources.json)
compares all four pages of each JLPT Sensei list with published EN
`1f317f0762513720709ab0ca215f19ff021ca596`. Both 367-character primary
sets were complete; the additions below cover the secondary source as well.
They are explicit **earlier-study placements**, not official omissions or a
claim that the source disagreement has been resolved.

| Kanji | Repository label | Evidence and disposition |
| --- | --- | --- |
| 的・誰・身・阪 | N3 | [JLPT Sensei N3](https://jlptsensei.com/jlpt-n3-kanji-list/) includes all four; the individual kanjiapi entries returned no JLPT level. |
| 坊 | N2 | [JLPT Sensei N2](https://jlptsensei.com/jlpt-n2-kanji-list/) includes it; kanjiapi returned no JLPT level. |
| 保・案・派・第・策・結 | N2 | JLPT Sensei includes them at N2; kanjiapi classifies them as N1. They are deliberately introduced earlier to cover the supplementary N2 set, without relabelling an existing card or erasing the contrary source evidence. |

This gives **371 N3** and **374 N2** kanji: the original sets remain intact.
N3 retains **念**, which belongs to the primary set but not Sensei's 370-entry
N3 list. Higher-level study includes earlier knowledge; the six N1-source
members above do not need duplicate N1-labelled cards. The
[N1 coordination note](n1-authoring-notes.md#intervening-n3n2-study-placements)
distinguishes membership and study labels from that project's acceptance gates.
Vocabulary levels remain independent and unchanged.

## Vocabulary baseline

Vocabulary levels are separate from kanji levels. For N5, N4, N3 and N2, use Stephen Kraus's
[Yomitan JLPT vocabulary data](https://github.com/stephenmk/yomitan-jlpt-vocab/tree/b062d4e38c4bdd0950ae1d4ec55f04b176182e03/original_data),
pinned to commit `b062d4e38c4bdd0950ae1d4ec55f04b176182e03`. It derives from Jonathan Waller's community lists and adds JMdict entry IDs.
The selected CSVs contain **684 N5 rows and 640 additional N4 rows**: 1,324 source rows for cumulative N4 study.
The [source snapshot](n5-n4-vocabulary-snapshot.json) records the exact downloads and transformations;
the [coverage index](n5-n4-vocabulary-sources.tsv) maps individual source rows to articles and selected dictionary senses.
The same revision's N3 CSV adds **1,730 rows**, for 3,054 source rows across the three levels.
Its separate [snapshot](n3-vocabulary-snapshot.json) and [coverage index](n3-vocabulary-sources.tsv) cover 1,698 articles,
including 207 reused articles. The N5/N4 indexes remain unchanged. The source lists [いちばん](../words/いちばん.md)
at N5 and the kanji spelling [一番](../words/一番.md) at N3; both cards teach the same word, and the kana card accepts
the kanji spelling in Words → Type.

The same revision's N2 CSV contains **1,812 additional rows**. Its
[snapshot](n2-vocabulary-snapshot.json), [source-row index](n2-vocabulary-sources.tsv), and
[batch review ledger](n2-vocabulary-review.md) record the completed expansion.
Pending rows are not verified coverage; source spelling aliases must be explicitly taught before
their mappings count. The [authoring plan](n2-vocabulary-notes.md) uses sequential 20-row batches
and independent GPT/Claude reviews without concurrent reviewer processes.

A source row, a dictionary entry, and an article are not the same unit. For example, 明日/あした is listed at N5 and 明日/あす at N4;
one article can teach both readings. Conversely, shared dictionary IDs do not make every spelling or use interchangeable.
Normalize unusual source spellings only with lexical evidence, preserve stable existing article filenames, and retain the original
spelling, reading, level and entry ID in the index. A spelling alias counts as coverage only when the corresponding meaning and
reading are actually taught. Validate spelling-restricted senses against the spelling actually taught, not merely the stable filename:
the 登る article teaches source 昇る/のぼる rising and promotion separately from mountain climbing.
The index's mapping note identifies such teaching spellings; sharing a page does not remove their restrictions.
Do not infer vocabulary membership from a word's kanji, from dictionary inclusion, or from intuition.

Word articles may supply an explicit integer `jlpt: 1..5`. When an article covers several source rows, use the easiest sourced
level (the largest number), while retaining each row's level in the index. This is an **article-level study label**, not a claim
that every reading or sense on the page belongs to that level. Leave `jlpt` absent when no vocabulary source is established;
do not use a blank or `null`, and do not assign the remaining words a speculative level.

### Selected article-subject additions

The [2026-10-10 source record](article-subjects-source-snapshot.json) also inspects `n1.csv`, `n2.csv`, and `n3.csv`
at the same pinned revision for selected article subjects, without claiming complete coverage of those levels.
It records the exact source rows, dictionary identities, and spelling normalizations:

- **N2:** 怪しい, 作者, 武士.
- **N3:** 作家, ころ (source spelling 頃).
- **N1:** くらい (source reading ぐらい), だけ (source spelling 丈).
- **Reused N4 card:** 訳, also teaching the spelling わけ; no duplicate kana card.

The N3 位/くらい row names the noun entry for rank, even though its gloss also includes "about".
The particle card instead uses the unambiguous N1 ぐらい row for JMdict 1154340; it does not silently borrow
the rank noun's level. Similarly, N1 間々/まま means "occasionally", not the unchanged-state noun まま.
These list labels do not imply that useful basic grammar such as だけ should be postponed until N1.

No vocabulary level was established for 妖しい, 奇しい, 疑わしい, いかがわしい, unchanged-state まま,
かぎり, ばかり, 研究者, 研究員, or 政治家 in the inspected sources. Their cards omit `jlpt`.
Do not copy 怪しい's level to its separately recorded or rare alternative spellings merely because they share a reading.

### App interpretation

Vocabulary-aware app versions give this explicit field precedence, including for kana-only words and words containing kanji
from a harder study set. Older articles without it retain the app's kanji-based fallback; that fallback is not vocabulary provenance.
Word tags are free metadata and need not include a JLPT tag. N4 word study includes N5; N3 word study includes both.

### Corrections and limits

The source's English gloss and JMdict ID both need checking. A matching spelling and reading can still point to the wrong
homograph: the inspected source maps demonstrative これ, noun こと and conditional もし to unrelated interjection/particle entries.
The coverage index preserves those supplied IDs separately from the corrected lexical identities.
Source glosses are identification clues, not teaching prose to copy uncritically; articles qualify overbroad, dated or unnatural
descriptions against the actual usage and dictionary senses.

Some glosses cross homographs: コート lists both a coat and a sports court, while ビル's building and bill senses belong to separate
dictionary entries. The articles distinguish those identities rather than assigning all meanings to one ID.
For マッチ, the source's English "match" does not settle contest versus matchstick; retain the supplied contest/matching ID and
explain the matchstick homograph separately. The index records these additional dictionary senses without inventing extra source
rows or claiming that the ambiguous source proves a particular sense's level.

The N3 index records six supplied-ID corrections and 27 rows whose historical source intent remains uncertain.
Usually a verified Japanese spelling/reading is retained and an inconsistent English gloss is corrected.
For source どうか with the specific "copper coin" gloss, the teaching selection is 銅貨/どうか, JMdict 1454350,
while the original supplied entry 1632200 remains in provenance. This is an explicit editorial selection, not recovered compiler intent.
Blank glosses likewise require documented dictionary-backed teaching anchors, not an assumption that every dictionary sense is N3.
Mixed glosses such as glass/grass, code/cord/chord and rocket/locket require distinct lexical identities to be explained separately.

This is complete coverage of **named community lists**, not a complete curriculum or an official JLPT vocabulary syllabus.
The selected files include expressions, suffixes and counters but omit standalone entries for basic particles such as
は, が, を, に, へ, で, と, も and の. Their absence does not make those particles unimportant.
Other lists descended from Waller are not independent corroboration of an entry's level. Dictionary evidence establishes lexical
identity and applicable senses, not a modern examination assignment or the naturalness of every possible example sentence.

## Grammar baseline

Use [Bunpro's grammar library](https://bunpro.jp/grammar_points) as the primary level reference, with
[JLPT Sensei's grammar lists](https://jlptsensei.com/jlpt-n5-grammar-list/) for secondary comparisons. These are study curricula, not official
examination specifications. The [grammar classification record](grammar-jlpt-sources.json) preserves the inspected index
URLs, retrieval dates, source hashes, selected entries, secondary comparisons and the decision for the original 721 exercises.
The [N5 foundations ledger](grammar-n5-foundations-sources.json) records the subsequent 125 exercises and their complete-task mappings.
The [pointing/questions ledger](grammar-n5-pointing-sources.json) adds 54 N5 tasks. Its six person/reason/method
questions include the secondary-supported どうやって contrast; optional accepted wording is not a separate level prerequisite.
The [noun-description ledger](grammar-n5-descriptions-sources.json) adds 32 N5 tasks. It distinguishes new past/ている
modifiers from reused nonpast attachment, explicitly scoped の formation from harder の／こと selection, and
bounded subject が／の recognition from unrestricted substitution. The N4 word-card level of 運転 does not raise
an exercise practising these N5 grammatical roles.
The [wants/plans ledger](grammar-n5-wants-sources.json) adds 38 N5 tasks. All four choice/request items
need the secondary N5 noun + をください pattern in their visible contrast; はどうですか is supporting
article material only. Optional N4 てほしい／がほしい and advanced intention/completion-belief reading
are not required choices, and the six reused N5 intention objects retain their original levels.
The [reasons/contrasts ledger](grammar-n5-reasons-sources.json) adds 34 N5 tasks across five assigned primary
anchors, with subject が as an additional supporting entry. Attached nominal だ／です + が follows the
explicit N5 connective lesson, not the separate N4 standalone だが／ですが entry. The preface tasks do not
require N4 んだけど／んですが; sentence-level conjunctions remain article support. Existing N4 のに／ので
comparisons keep their complete-task classifications and unchanged objects.
The [comparisons/change ledger](grammar-n5-comparisons-sources.json) adds 42 N5 tasks. The exact combined
より／ほう and set-plus-一番 patterns follow their N5 entries, not separate standalone N4 entries.
Ordinary past controls and the substantive degree/excess choices are included in the mapping; the latter also
uses the exact secondary N5 とても entry. 結構 supplies shared optional degree wording, while たくさん remains
lexical/context support. Five already-N5 quantity/limit objects are grouped without relabeling the neighboring
N3 tasks or the existing N4 ほう／ほか and N3 なる／まま contrasts.
The [giving/receiving ledger](grammar-n5-giving-sources.json) adds 36 N5 tasks using the basic あげる／くれる／もらう
entries and N5 plain/polite past support. Participant-marker and viewpoint contrasts are mapped as complete tasks;
the contextual choices include all three verbs. Defined role labels, optional kanji spellings and linked
にとって／ため reading do not become harder assessed grammar. Benefactive auxiliaries and the honorific system
remain outside this installment.
The [explanations/endings ledger](grammar-n5-endings-sources.json) adds 52 N5 tasks across eight primary anchors.
Noun-list, companion and quotation と use their own supporting entries in the complete interpretation contrast.
Short copula and conjectural-form boundaries are visible before answering, while fitting explanatory forms and
common conjectural contractions are retained. Defined response labels do not import their vocabulary grades.
Secondary なあ／お・ご notes and optional nominalizer/わけ/conditional links are not assessed choices.
The [desire-comparison ledger](grammar-desire-sources.json) adds 30 N4 tasks and four N5 tasks.
Substantive たい／てほしい／がほしい contrasts are N4 even when たい is correct, but the four
たい-only role interpretations use ordinary supplied N5 quotations/questions and do not require the harder forms.
Bunpro's N4 がほしい placement governs despite JLPT Sensei's N5 placement; two Japanese teacher pages call their
てほしい treatment N3. These disagreements are recorded rather than presented as an official consensus.
Defined response labels and optional たがる／ほしがる／てもらいたい bridges do not raise unrelated tasks.

**Classify grammar, not vocabulary or kanji.** Use the construction and substantive contrast needed for the complete
visible task. Keep natural examples; unfamiliar words should be supported by readings, glosses and translations rather
than by inflating the grammar level or simplifying away useful language. Vocabulary-help coverage is a separate concern:
the classification pass does not fill the existing annotation gaps.

Assign one integer `jlpt` per exercise, not one blanket level per article or set. An explicit contrast can be harder than
its correct answer alone: a はず/べき task requires the N3 contrast even when はず is the answer. Conversely, supplied
background grammar, glossed interpretation labels, malformed distractors and advanced **optional** accepted answers do
not automatically raise the level. A construction required by the base fixed choices is not merely an optional typed
alternative. Simple noun-linking or object-marker drills can remain N5 inside an advanced lesson.

When applicable entries disagree, retain Bunpro's placement and document the secondary placement, rather than averaging
them or silently choosing the harder number. Examples include unchanged-state まま (Bunpro N3; JLPT Sensei N4),
ことになっている (N2; N3), 上に and 際に (N2; N3), purpose ように (N4; N3), and とき (N4; N5).
Match the actual sense: past-experience たことがある is not occasional nonpast ことがある, and concessive のに is not
the resource/purpose construction with the same spelling.

If the exact primary sense is not established, use a documented exact secondary entry where available; otherwise leave
the exercise unclassified. This pass uses JLPT Sensei's N3 **maximum-extent だけ** and N2 **approximate-quantity ばかり**
instead of borrowing Bunpro's levels for exclusive だけ, だけは or concentration ばかり. Optional versions elsewhere
do not raise those exercises. Bunpro itself has overlapping N4/N3 だけでなく entries: the inspected N4 lesson explicitly
supports the simple noun-plus-も tasks here, so they use N4.

Some decisions are explicitly **semantic-family mappings**, not separate source labels for every ending: extended つもり
self-view/completion-belief predicates use the N2 つもりで family, while ordinary past inflection of a future intention
remains N5; established ことにしている practice uses the N3 ことにする family. These editorial estimates can be revised
without changing exercise identities or resetting progress. Prior linguistic-review verdicts do not certify this new
metadata pass; the source record identifies it as author classification, not independent review.

### Classified practice snapshot (2026-10-23)

This section and its table record the classification pass as of 2026-10-23; they are not the current totals. Later
sets were added afterwards, and not every later exercise carries `jlpt`. Count the `jlpt` fields in
`grammar/*.json` for current figures.

The original 2026-10-22 pass classified 721 exercises in 40 sets. With 125 N5 foundations, 54 pointing/questions,
32 noun-description, 38 wants/plans, 34 reasons/contrasts, 42 comparisons/change, 36 giving/receiving,
52 explanations/endings and 34 desire-comparison additions, practice at that date had **1168 exercises in 54 sets**:
**587 N5, 240 N4, 235 N3, 102 N2 and four N1**.
The original 19 pilot labels are unchanged. No exercise remains unclassified in this snapshot, but omission remains the
correct representation for future unresolved cases. These counts are coverage of our existing exercises, not coverage
of every grammar item in any level's curriculum.

| Linked article | N5 | N4 | N3 | N2 | N1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Verb foundations](../articles/japanese-verb-foundations.md) | 41 | 0 | 0 | 0 | 0 |
| [Adjective foundations](../articles/japanese-adjective-foundations.md) | 22 | 0 | 0 | 0 | 0 |
| [Actions, states and time](../articles/japanese-actions-states-and-time.md) | 24 | 0 | 0 | 0 | 0 |
| [Requests, permission and rules](../articles/japanese-requests-permission-and-rules.md) | 22 | 0 | 0 | 0 | 0 |
| [Pointing and asking questions](../articles/pointing-and-asking-questions.md) | 54 | 0 | 0 | 0 | 0 |
| [Noun descriptions and activities](../articles/noun-descriptions-and-activities.md) | 32 | 0 | 0 | 0 | 0 |
| [Wants, plans, invitations and offers](../articles/wants-plans-and-invitations.md) | 38 | 0 | 0 | 0 | 0 |
| [Reasons, contrasts and prefaces](../articles/reasons-and-contrasts.md) | 34 | 0 | 0 | 0 | 0 |
| [Comparisons, changes and degree](../articles/comparisons-change-and-degree.md) | 42 | 0 | 0 | 0 | 0 |
| [Giving, receiving and viewpoint](../articles/giving-receiving-and-viewpoint.md) | 36 | 0 | 0 | 0 | 0 |
| [Explanations, quotations and sentence endings](../articles/explanations-quotations-and-endings.md) | 52 | 0 | 0 | 0 | 0 |
| [Desire, actors and outcomes](../articles/desire-actions-and-outcomes.md) | 4 | 30 | 0 | 0 | 0 |
| [Nouns and basic particles](../articles/japanese-nouns-and-basic-particles.md) | 73 | 3 | 0 | 0 | 0 |
| [Topic, contrast and inclusion](../articles/wa-ga-mo-topic-and-inclusion.md) | 36 | 0 | 0 | 0 | 0 |
| [Listing and examples](../articles/japanese-listing-and-examples.md) | 23 | 17 | 0 | 0 | 0 |
| [Restriction and unexpected inclusion](../articles/only-and-unexpected-inclusion.md) | 15 | 25 | 10 | 0 | 0 |
| [Compound relations](../articles/about-targets-and-perspectives.md) | 8 | 2 | 38 | 0 | 0 |
| [Conditionals](../articles/japanese-conditionals.md) | 2 | 58 | 0 | 0 | 0 |
| [のに contrasts](../articles/noni-and-concessive-contrasts.md) | 0 | 17 | 9 | 0 | 0 |
| [こと, わけ and noun-based grammar](../articles/koto-wake-and-formal-nouns.md) | 29 | 88 | 178 | 102 | 4 |

The four N1 tasks have formal 折(おり)に in their actual fixed-choice contrast; optional 折 answers elsewhere do not make
those tasks N1. Bunpro's 折には entry explicitly includes 折に without は.

Article browsing derives matching levels from linked exercises; no article front matter or blanket article label is
needed. The table does not grade every passage in a mixed-level article. Articles without linked exercises, such as
the verb-extensions overview, receive no exercise-derived level from this pass. The app's new-material scope remains
cumulative, while article/exercise browsing uses exact matching levels; classification does not change SRS identities.
