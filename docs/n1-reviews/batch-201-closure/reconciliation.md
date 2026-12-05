# B201 review reconciliation

**Snapshot:** initial `39c357fdff8467546d66eb18c2460b8c25e2408a` and corrected
`8097368be793bcc5cae0c26b7385e04311cdb265`, based on accepted
`20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3`. The corrected candidate is signed locally,
with no uncommitted changes and content version `53b2f55f4b9cc825`. This closure is
not a publication receipt.

**Scope:** five new kanji (騰, 髄, 魂, 麗, 麻), eight new word articles and ten retained
articles. Initial reviewers received the same 23-article sample and source access,
with separate facets. Same-reviewer confirmations cover all eight changed articles:
five changed kanji bodies and three header-only word edits. The other 15 articles
and 18 bodies are unchanged. Exact reads and exceptions remain in the reports.

| Reviewer: observed response/usage model | Assigned facet | Initial response/usage events | Confirmation response/usage events |
|---|---|---|---|
| Claude Opus 5.5 (`claude-opus-5.5`) | Correctness and separate scoped coverage | 23 / 23 | 18 / 18 |
| GPT-6.1 Sol (`gpt-6.1-sol`) | Consistency/quiz safety and separate scoped coverage | 127 / 125 | 45 / 45 |
| Gemini 4 Neon (`gemini-4-neon`) | Comprehensibility and separate scoped coverage | 45 / 45 | 18 / 18 |

These are observed execution fields, not launch labels alone. No separate dispatch
model is exposed. The initial GPT response/usage counts differ; they establish the
same observed family, not a one-to-one event or complete billing accounting.

**Verdicts:** correctness **CLEAN**, consistency/quiz safety **CLEAN**,
comprehensibility **CLEAN**; scoped coverage **CLEAN** separately in every assigned
review. These verdicts mean no actionable defect or consequential unresolved claim
was established within the inspected scope, not exhaustive correctness. No facet
reviewer certifies another facet or every inherited counterpart relationship.

## Findings and dispositions

| Report | Disposition | Evidence and change |
|---|---|---|
| Correctness F1: 騰 spelling boundary; minor | Resolved | JMdict 1352290 sense 6 explicitly permits occasional financial 騰る. The card now recognizes 騰がる and financial 騰る, both read あがる, assigns the written sounds exactly, and also identifies 騰る read のぼる. No frozen or quiz reading changes. |
| Correctness F2: exact 株価が沸騰する example; originally unverified | Withdrawn | Headed Digital Daijisen ふっとう sense 3 attests the exact predicate. The original inspected line 7 and canonical re-fetch settle it without rewriting the word body. Frequency or defaultness versus 高騰 remains unmeasured and unclaimed. |
| Consistency F1: 霊魂 / 悪霊; moderate | Resolved | A direct edge protects the broader “soul; spiritual entity” answer for an “evil spirit” target. Full entries 1575820/1557790, the actual counterpart and both target roles support it; other exclusions are not transitive. |
| Consistency F2: 魂 / 鬼; minor | Resolved | 鬼 has a documented dead-person-spirit sense. Add its direct edge and replace the old 魂 options with separately checked 塊 / 醜 / 雲. Retain the useful shape comparison. The original exposure was a bounded partial-pool model, not an observed phone defect. |
| Consistency F3: 麗 / 佳; minor | Resolved | The actual 佳 card and headed beauty sense establish overlapping ordinary meanings. Add the direct edge without distorting titles or inferring transitivity from 美 / 華. |
| Consistency F4: 沸騰 / 発酵; originally unverified | Resolved as quiz-label safety | Full entries 1501720/1477450 and headed Kenkyusha distinguish figurative English “fermentation” from biological 発酵. The bare English answer remains ambiguous, so the direct guard is conservative label protection, **not Japanese biological synonymy**. No biological-fermentation sense was added to 沸騰's prose. |
| Comprehensibility F1: 麗 curation jargon; moderate | Resolved | Explain recognition versus practice in plain English, without inferring rarity. |
| Comprehensibility F2: 麻 curation jargon; moderate | Resolved | Explain long マー / source マア plainly, remove priority/batch/frozen-metadata jargon, and gloss しびれる. |
| Comprehensibility F3: 騰 dot/search terminology; minor | Resolved | Explicit spelling allocations and “dictionary searches only” replace jargon. The proposed ban on 騰る / あがる was rejected on source evidence and then withdrawn by its proposer. This clarification overlaps the correctness repair, not an independent extra discovery. |
| Comprehensibility F4: 髄 jargon and unglossed なずき; minor | Resolved | Plain practice guidance and the archaic “brain, skull or head” gloss match entry 2665990. Ordinary 脳 / のう remains separate. |
| Writer follow-through: 魂 / 悪霊 and 魂 / 魅 | Confirmed | Both need their own direct edges. The 魅 supernatural-spirit sense is sourced, not inferred from component 鬼. These are writer follow-through, not separate reviewer findings. |
| Correctness optional O1: rare item under Common words | Resolved | Remove rare 騰がる from that list while retaining recognition guidance. |

The final candidate has 43 direct word edges and 20 direct kanji edges. Six edges
were added during review: three word pairs and three kanji pairs. Neither number
is a count of all corpus-wide exclusions. No new word title, reading, ID, level or
body changed in the guard edits. All 13 frozen reading rows remain: eight selected
and five recognition-only, with eight offered keys. Unselected does not mean
invalid or rare.

## What was actually confirmed

Correctness read all 23 initial articles and 71 complete families. Its first
confirmation explicitly did **not** reread the additional families/counterparts;
the preserved addendum then read all 14 supplied complete families, seven
counterparts and character sources, without changing its dispositions. External
evidence was supplied, not freshly fetched by the reviewer, and its inventory
inspection did not independently verify hashes.

Consistency initially read all 23 articles, 71 families, 113 baseline cards,
2,911 labels, 33 target vectors and 900 reverse rows. The confirmation read the
eight changed articles, 14 complete families, seven counterparts, all 1,854 labels
in the lossless two-role projection, and the complete projected vectors and
relevant current native/Python records. It did not reread omitted giant raw
arrays. All 25 original actual-base rows and 71 original families remain bound
unchanged; the final canonical packet contains 76 families. Author totals of 197
inspected families and 125 baseline articles are separate quantities.

For 悪霊, the actual accepted-base tier changes from 1,849 to 1,854 labels, adding
only the five inspected boiling/core/marrow/price-rise/anesthesia labels. The
1,852 counterfactual cutoff additions are **not** 1,852 newly introduced actual-base
choices. 発酵's four-label tier is unchanged. Among the original 33 vectors, only
沸騰 changes: 発酵 is removed and the sampled 実践 label replaces it. Existing broad
spirit labels, the 発酵 / 醸造 relationship and inherited 沸く / 沸かす observations
are not newly certified.

Comprehensibility inspected all 23 initial desktop/mobile pairs and all 12 table
right edges. The confirmation read all eight revised articles and inspected all
five fresh pairs and five right edges, using seven unscaled dossier sheets.
Individual captures were not reopened because those sheets were fully legible.
This is headless Edge rendering of GitHub Markdown with local responsive CSS,
not native Android, handset fonts, touch discovery or accessibility acceptance.

## Mechanical evidence and its boundaries

The current validator reports zero errors; the focused suite has four passing
cases and the repository suite 492. Raw legacy lint still has **13 errors and
33 warnings**: eight new obsolete-schema errors and two verified aliases are
reconciled, while five baseline errors and 31 baseline warnings remain. The
initial/final logs have the same complete line multiset but different diagnostic
ordering; they are not byte-identical and neither is a raw pass.

The final extracted JVM result is 5,786 words, 43 pair cases, 34 targets, 2,752
partial draws and 1,088 full-pool draws with zero failures. Keep the inputs apart:
the original 27-case all-guards-removed fixture has 306 summarized failures;
the actual preceding draft against 40 cases has 56; the review-delta 43-case RED
has 44 (12 failing partial rows / 192 unsafe draws plus 32 full failures).
Its envelope is `be0fd66628d1ec5f`, but its word-input bytes equal the initial
reviewed word input. The intermediate 43-case GREEN and final
`53b2f55f4b9cc825` GREEN are distinct records. The harness uses disclosed
stand-ins; third-target evidence is Python, not native execution.

The current word model covers 43 pairs / 86 directional checks, 17,200 full and
17,200 partial before/after draws; the third-target model has 43 cases / 8,600
draws; the actual-base comparison has 27 targets / 5,400 draws and preserves
5,778 old word headers. Kanji checks cover 20 pairs, 60 partial cases, 12,000
before/after draws and 2,200 full-pool draws over 22 targets. Seven latent reading
cases remain despite zero supported-stack, Starter-padded and one-holder hits.
Finite draws and modeled cutoff tiers are not arbitrary-pool guarantees.

Exact local committed archive checks verify all 11,243 runtime hashes: 18
additions, ten modifications and no removals. Four indexed packages contain
11,244 files including the manifest. Public signatures, CI, immutable ZIP and
anonymous indexed-package receipts remain subsequent publication gates.

## Preserved process exceptions

Reviewer sessions and their tools never overlapped across reviewers. However,
the **initial correctness run violated the serial-tool request**: up to three
calls per response and four overlapping calls. All other initial calls and all
confirmations were one-call-per-response and nonoverlapping. Later confirmation
does not erase or retroactively comply with the earlier deviation.

A nested retained wrapper overwrote the initial convenience meaning JSON before
its footer failed. That initial file was reconstructed byte-for-byte to its
already frozen SHA; original packets and reports were untouched. This is a
verified recovery, not continuous preservation or a successful wrapper run.
The completed corrected calculation is separately bound. The inherited
“ten new kanji” caption was also corrected to five and rerun; comparison of every
decoded field found no other difference. Both original records remain.

## Optional and limits

Extra figurative examples, the unverified 魂消る suggestion, source-image wording
and inherited 沸 / 酔 presentation suggestions remain nonblocking. No example,
guard or expansion was manufactured to meet a finding quota. Facet assignments
and different actual read scopes are not a model-quality benchmark.

No native-speaker, installed Android, native-font, Room/Compose or production-import
acceptance is claimed. [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147)
follows final N1 completion.
At this closure the accepted public boundary is still **1,028 / 1,228** frozen
additions, with these five Jōyō candidates and 195 name-use rows unpublished.
Only a verified publication can advance that count.
