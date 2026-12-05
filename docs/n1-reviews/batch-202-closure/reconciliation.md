# B202 review reconciliation

Snapshot: `02e92033219e8703616b1aa7d8e0fde3e32565da`; contentVersion `d120cecf5f4d0fdc`.
Initial blind-review snapshot: `92667b1f6e4b3459db0bc38f0417984b0c548886`.
Integrated base: `8c9644c276fef74938f5bfc3c056181ee19c94db`; selection base: `301651e1f6b8dc9adce43fab0da206a3ec9a9089`.
No uncommitted teaching changes are included. Publication remains a separate gate.

## Scope and verdicts

Five new kanji: **之、也、亘、亦、亨**. Five new word articles:
**一之宮、也、にわたって、亨通、心頭を滅却すれば火も亦涼し**.
Thirteen retained articles have bounded changes. The common sample has 23 articles,
22 frozen reading rows, five selected reading keys and 17 reciprocal pairs.
The three original reviewers independently reviewed the same initial sample, then
confirmed the complete five-article correction diff. Exact per-article verdicts are
in [acceptance.json](acceptance.json); retained verdicts cover B202 changes, not all
inherited prose.

| Facet | Actual response/usage model | Initial responses / usage events | Confirmation responses / usage events | Assigned facet | Scoped coverage |
|---|---|---:|---:|---|---|
| Correctness | `claude-opus-5.5` | 30 / 30 | 26 / 26, then serial corrective addendum 10 / 10 | CLEAN | CLEAN |
| Consistency and quiz safety | `gpt-6.2-sol` | 79 / 78 | 21 / 21 | CLEAN | CLEAN |
| Comprehensibility | `gemini-4-neon` | 59 / 59 | 21 / 21 | CLEAN | CLEAN |

These are observed execution labels, not inferred from launch labels. No separate
undisclosed dispatch identity is claimed. The GPT initial event-count difference is
preserved; it is not a one-to-one response/billing accounting result. Distinct facet
assignments do not support ranking the models.

## Findings and dispositions

| Finding | Disposition | Evidence-based resolution |
|---|---|---|
| 一之宮's `kango` tag | **Withdrawn** | The existing schema expressly permits on-first mixed compounds. The article explains イチ plus の and みや. |
| Coarse type tag for the proverb | **Optional** | The schema has no whole-sentence type. The body explicitly describes the mixed sentence. Bounded reader source tracing shows a raw study-screen tag, English-prompt origin-tag suppression and a type-equality scoring point, not an automatically expanded “Sino-Japanese compound” claim. |
| Word 也's “fractional amount” wording | **Resolved** | The wording now marks the stated sum as complete, with no further amount following. The original reviewer checked the actual Daijisen/Nikkoku evidence. |
| Calling classical すれば simply the conditional form of する | **Resolved** | The row explains a general condition here. The original reviewer freshly checked Gakken ば's habitual/general condition and historical qualification. The usable if/when translation remains. |
| Overbroad interruption claim for にわたって | **Resolved** | “In that use” explicitly scopes the qualification to the preceding separate-occasions example. It does not deny the continuous-time use. |
| Ambiguous shrine-sign examples | **Resolved** | Both examples now explicitly use 一之宮 as a shrine title; surviving place names are acknowledged. No bare sign is asserted to rule out a place name. |
| 一之宮 / 神宮 co-choice | **Resolved** | A direct exclusion protects a possible dual-title shrine without teaching synonymy. The literal RED exposes the pair; GREEN checks both orders and directions without backfilling the forbidden fourth option. |
| Standalone 金参万円也 reading on kanji 也 | **Resolved** | The row now supplies きんさんまんえんなり and explains formal 参 as 三. The original comprehensibility reviewer checked the text and current desktop/mobile/right-edge captures. |
| Word 也's contrast with the ordinary noun “money” | **Optional** | This bounded contrast does not deny JMdict's noun/suffix POS classification. |
| Inherited 火/day note | **Optional, outside this correction** | Existing wording is not newly certified. The proverb's actual 火 / ひ assignment is correct. |
| Extra range contrast, monetary-prefix 金 note and よみます kana | **Optional** | These nonblocking expansions were not added merely to prolong review. |

No actionable finding or consequential unresolved claim remains in the assigned
B202 review scope. Detailed source qualifications and original severities are
retained in the complete reports, rather than replaced by this summary.

## Evidence and limits

Correctness confirmation completed the initially missing frozen metadata,
reading-source, stroke, support-policy and applicable comparison-heading/reading
coverage. It carried forward the initial complete 41 JMdict families and article
reads; it did not reread every comparison. The consistency review read 61 of 158
complete comparisons and semantically triaged large vectors by target, not
exhaustively. The comprehensibility review read all 23 initial articles and opened
34 initial images, then all five revised articles and 12 exact current images.
Its remaining 18 articles are explicitly carried forward. The other facets did
not acquire linguistic, quiz or visual coverage by proximity.

The current 30-case extracted-JVM witness reports 1,920 partial-pool and 1,088
full-pool draws with zero failures. The port covers 30 direct pairs, 60 partial
fixtures, 12,000 full-pool and 12,000 before/after partial draws. Only the 一之宮
and 神宮 guarded-target vectors change; 32 are unchanged. 神宮 has no old
guarded-target vector, so its 11 current labels are not a measured list of newly
reachable labels. The closest topical label, 寺院, was inspected without
establishing a replacement ambiguity.

Word-reading sampling covers five targets and 500 draws. The kana-headed
にわたって proof's attested inventory remains empty despite pinned support for
the canonical reading; no exhaustive alternative-reading claim follows.
Kanji proof covers 28 pairs, 84 partial fixtures and 32 full-pool targets.
Name-only 尚 / なり and 街 / また exposures remain disclosed. Finite draws,
approximate port tiers and extracted JVM callers with stand-ins are not guarantees
for arbitrary pools, future readers or the complete Android application.

Raw `reading_options` and `lint` exits remain **1**, not green. The base reproduces
the 10 current lint errors and 55 retained warnings; three older warnings disappear
and the intentional kana-headed 亘 alias adds one. Its `kanji: []` accurately
describes the canonical spelling and is not changed to satisfy that heuristic.
All other recorded batch-gate exits are zero. Current validator, manifest,
archive-hash proof and subsequent full-suite output are retained separately.

Both Meaning examples in each new support are present and translated. Quoted and
metalinguistic examples are described honestly, not counted as demonstrated
independent transfer or mastery. All five practice spellings are assessed in their
own complete pinned families; a priority or rare-spelling flag is not borrowed
from another spelling or entry.

## Execution and custody qualifications

Reviewer processes and active turns were serial across reviewers. Initial calls
were serial. The first correctness confirmation nevertheless used two overlapping
tool-call groups, contradicting its serial claim: three overlapping calls and a
maximum of three calls per response. The original report and receipt remain
unchanged. Its acknowledged corrective addendum re-read the affected evidence,
overview, full diff and revised sample strictly serially and reconfirmed the
dispositions. This does not retroactively erase the first attempt.

A nested output-prefix substitution wrote the current word-meaning result over
the initial raw convenience JSON, and the footer then failed at the expected
current filename. The frozen initial packet was untouched. The failed output was
preserved; the two wrapper substitutions were fixed and real guarded replay
confirmed that 240 protected files remained unchanged. The original raw result was
reconstructed only after its whole-file SHA matched the pre-existing frozen SHA
`eddc64ca6edf9cb1c51297e3b5e4a5e1bdfe8995b5df49a742d7dba33b3aec88`.
All 75 original raw input bindings and 36 current bindings match. This is
byte-identical recovery, **not continuous preservation of that raw file**.

Exact successful shell-text deliveries supplement, rather than rewrite, the
view-only receipts. Hashes and returned ranges establish byte delivery, not
comprehension. The original GPT cross-session summary and complete completion
report are both retained.

## Integration and delivery boundary

The signed authoring merge `05cdf19879e2052db88e39f8b7adf9883aad35f4` integrated
main **before** the two reviewed snapshots. Its original `integration` record is
preserved. A separate `postReviewIntegration` record states that no later merge
occurred. A real-history regression first reproduced the publisher's wrong
immediate-merge assumption, then passed all four cases after it read the explicit
post-review phase; wrong upstream, wrong reviewed runtime and a false merge claim
remain rejected.

The frozen source index, actual base Git blobs and latest N1 receipt establish
**1,033 / 1,228 delivered before B202**: 1,027 N1 and six preserved N2 placements;
195 remain, all name-use. The four pre-existing source members are separate.
Five reviewed rows await publication; the remaining unstarted count is 190.
Only a signed fast-forward push, verified GitHub identities for every new commit,
successful exact-SHA CI, immutable ZIP/runtime equality and anonymously verified
indexed packages can advance delivered accounting to 1,038. The contributor-only
receipt commit requires its own CI and runtime-equality verification.

Browser captures are not installed Android, physical-phone, native-font,
touch-scroll or accessibility acceptance. Author scorecards are author judgments,
not independent reviews. The remaining N1 batches, historical support repairs and
Android font work remain separate unfinished work.
