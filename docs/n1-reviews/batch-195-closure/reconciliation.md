# B195 independent review and reconciliation

Initial review: `ff8843d33e3df69a78b28bdb05475bc7ea859cfd`, base
`409bf86e6db7e641f5fdf9eb4b2676a6e6c57e1b`, version `641c31271095e13a`.
B195 reconciliation: `77ef93f46d47e922c18170c961f77454fe8422e3`,
version `972edd4942f272bb`. Integrated confirmation candidate:
`78a7e23033119d306e842fc7bfc65ad1d7c92723`, version `c203eb8bfec93f04`.
The first correctness confirmation identified unsupported joint source attribution
for 逐ジク and 遵シュン. Final candidate
`2b25bc17b11d565c6683d2bce9ae79d79c09f74b`, version `b4e676e19df1aa28`,
changes only those two Notes sentences to name Kanjipedia alone.
This is a review record, **not publication**. The batch ledger and exact
publication receipt remain authoritative for delivery.

The shared sample was all ten new kanji (迭 逐 逓 逝 遇 遍 遭 遮 遵 遷),
fourteen new words (境遇 変遷 左遷 待遇 普遍 更迭 逐一 逓減 逝去 遭遇 遭難
遮る 遮断 遵守), and fourteen reused articles (一 会 去 境 変 守 左 待 断
普 更 減 難 and words/会う). Initial reviewers worked independently on the
same snapshot: Claude Sonnet 5.5 for correctness/scoped coverage, GPT-6.2 Sol
for consistency/quiz safety/scoped coverage, and Gemini 4 Neon for
comprehensibility/scoped coverage and rendered readability. Complete reports
preserve their differing evidence coverage, initial findings and limitations.
The first correctness report's counts of 12 supplementary mappings and 28
pairs were inaccurate: the source record and consistency review establish
13 supplementary mappings and 29 reciprocal pairs. Its source-verification
supplement supersedes its initial uncertainty about several complete families.

## Reconciliation decisions

| Finding or suggestion | Disposition on the revised B195 content |
|---|---|
| Correctness F1: 逐 ジク and 遵 シュン were inventoried but not explained in the learner text. | **Resolved.** Both Notes sections name the attested extra reading and explain why the card practices チク/ジュン. The full frozen metadata remains unchanged. The source-only kun extras already had scoped learner dispositions; extra duplicate disposition rows are optional, not missing practice support. |
| Correctness F2: 遭難's "got into distress" is stilted. | **Resolved.** The translation is now "got into serious trouble". |
| Correctness F3 and supplement: 逝く and 遍く were called literary without appropriate sense-local evidence. | **Resolved.** Removed "literary" from 逝く guidance; its death sense is retained without borrowing register from 急逝 or 逝去. 遍く now says usually written in kana, matching 1497100. |
| Correctness F4: the 遭難 exclusion of minor mishaps sounded absolute. | **Resolved by qualification.** The note now says "used mainly for life-threatening situations like these", consistent with the Kanjipedia examples; JMdict's broader English glosses are not turned into an unrestricted substitution rule. |
| Correctness supplement and comprehension F2: the source of 遷 みやこがえ was unclear, and "the source"/"pinned snapshot" language was opaque. | **Resolved.** The row names KANJIDIC2, distinguishes the Kanjipedia inventory, and removes internal snapshot jargon. Frozen metadata supplies みやこがえ; no matching whole reading was found in the pinned JMdict. The 逓 rows explicitly name KANJIDIC2 and Kanjipedia. |
| Consistency F1: 迭 and 逓 have overlapping "in turn" meanings and can co-occur as wrong answers in a custom meaning pool. | **Resolved in the revised metadata and bounded proof.** A direct 迭–逓 exclusion preserves both accurate titles and curated triples. The fixture `[迭,逓,一,丁]` checks each endpoint and neutral 一, rather than only the default pools. |
| Consistency optional: 逐 offers 遂 although a frozen 逐 gloss says "accomplish". | **Optional, not excluded.** The inspected contemporary Kanjipedia 逐 entry teaches pursuit, following in order and competition, not an ordinary accomplishment sense. 遂 retains its distinct modern label; a look-alike note now names its meaning. This does not erase the frozen source gloss or certify exhaustive historical senses. |
| Consistency optional: 逓減's "step by step" could imply discrete steps and contrast poorly with 低下/下降. | **Resolved.** The word now specifies a gradual decrease and contrasts pace, rather than requiring discrete steps. |
| Comprehensibility F1: all ten new kanji silently switched between 辵 and 辶. | **Resolved.** Each facts line says 辵 (as 辶, no. 162), and each origin paragraph explains the wrapping form. Source radical metadata remains 辵. |
| Comprehensibility optional: ひどい目に遭わせる lacked an English gloss; 隅 lacked kana. | **Applied.** Added "put someone through a terrible experience" and 隅 (すみ). |
| Comprehensibility optional: "as the stroke-order diagram shows" assumes the app's display. | **Optional, retained.** The target app supplies the stroke diagram. GitHub/browser-only captures do not; those captures are not represented as the native app. The self-contained count and component explanation remain in the prose. |
| Comprehensibility optional: combine 待's repeated metadata additions. | **Optional, retained.** They are on the single Metadata line used by the retained scanner and preserve the original/additional source contexts. No learner rule depends on the repetition. |
| Comprehensibility optional: narrow-screen tables lack an obvious scroll cue. | **Optional renderer concern, not a content fix.** The bounded browser scroll proof checks that the full last column is reachable and the table returns to its start. It does not establish physical-phone discoverability. |

Two writer/coordinator findings were resolved in the same reconciliation:

- The source exception for 逓減 incorrectly said that no tagged 逓 spelling
  was found. All repeated rationales now distinguish the rejected **historical**
  逓信 (JMdict 1436780, news2/nf22 on both applicable form and reading) from
  the untagged contemporary technical 逓減. Both 逓信 senses are historical;
  sense 2 also abbreviates the former ministry. No new lesson is introduced
  merely to use the tagged candidate.
- 遮断 now directly excludes 防止, with the comparison and JMdict 1520380
  evidence retained. Additional kanji guards cover 迭–番, 逓–継/番/順,
  遭–被/禍/厄 and 遮–隔/絶/封/覆, together with the reviewed 迭–逓 pair.
  Their Notes explain the distinctions; the regenerated fixtures cover
  both targets and neutral placement, not a transitive exclusion clique.

## Integration after the restart pause

The separately authorized [issue 71](https://github.com/stop-cran/learning-japanese/issues/71)
repair adds 虞美人草, four reciprocal links and 虞/on/ぐ while preserving
恐れ and the existing おそれ prompt. Its independent three-family closure
is in [issue-071-forward](../issue-071-forward/README.md). It adds **zero**
kanji and is not retroactive B190 or additional B195 membership.

All B195 learner blobs at 77ef93f4 are unchanged at the integrated candidate.
The original 94-file ff8843d3 blind packet remains byte-identical.
The confirmation packet separates `learner.diff` (B195 reconciliation) from
`integration.diff` (issue 71); corpus-sensitive proofs and browser metadata
are regenerated on 78a7e230 rather than relabelling earlier runs.

Ruling: retain the existing batch checkpoint/ledger and facet-specific
confirmation workflow instead of creating a second generic plan workspace.
It preserves the active batch's evidence and user-required serial review;
the cost if misapplied would be missing a dependency, addressed by the explicit
integrated-evidence → confirmations → publication ordering.

At this checkpoint, 978 of 1,228 original additions are physically present
but only 968 are published. Acceptance/publication of B195 delivers ten,
leaving 250 (55 Joyo and 195 name-use). No receipt is inferred from card presence.
The five historical absence-link edits already shipped in B194 and are not
reapplied here.

The first correctness confirmation on 78a7e230 found one low/info residual:
the new 逐ジク and 遵シュン notes named both KANJIDIC2 and Kanjipedia, but the
frozen metadata does not establish those supplemental readings. The inspected
Kanjipedia entries do. The writer narrowed both attributions to Kanjipedia in
2b25bc17 rather than claiming unseen KANJIDIC2 evidence. No metadata or quiz
selection changed. The raw report and its execution receipt remain intact;
the original correctness reviewer receives this exact two-line follow-up.

The final equivalence proof checks that the only changes from 78a7e230 are
those exact two replacements and the generated manifest. Every word article,
all kanji quiz front matter, selector code and source records are identical.
The expensive selector executions retain their actual 78a7e230 snapshot;
they are reused by verified input equality, not relabelled as fresh runs.
Final browser, raw gates, manifest and package checks run separately.

## Raw gates and evidence limits

The retained raw gates are not all green. `reading_options` flags 遇 グ in a
fallback tier; the tested N1/All/Starter forward pools fill their slots from
道/達/男 without using that tier. Arbitrary sparse pools do not inherit this
guarantee. The reverse one-holder 功/ぐう result is **name-only**, not an
ordinary-reading collision. The supplemental inventories for 逐 ジク and
遵 シュン are omitted from one raw display, but the pinned Kotlin
`excludedKeys`/mutation logic excludes ちく→じく and じゅん→しゅん before
placement. Latent 逐 おう and 遇 ぐ remain disclosed.

Raw lint's 17 new metadata diagnostics are ten forced
`structure-unclassified` prefixes plus seven unsupported-`phonetic` errors
against the current format contract. Its 遭 warning checks only the primary
kanji array, not the verified 遭う alternate mapped through 会う.
Metadata-delta matches inside 事故に遭う are substrings, not newly omitted
whole-word source IDs. Baseline diagnostics are preserved rather than labelled
fixed by the new content.

The stock single-batch auditor rejects the integrated tree because its exact
B195 delta does not include the separate issue-71 word and four existing-card
changes. No auditor code, frozen membership or draft ledger was changed to
silence that result. The explicit compositional audit instead runs the
**unchanged** stock auditor on the exact reconciled B195 commit 77ef93f4,
then verifies the disjoint issue-71 runtime delta into 78a7e230 and the union
against the public base. All B195 runtime blobs are byte-identical across
that boundary, with unchanged source/membership/ledger files. The reviewed
issue-71 acceptance check passes on the integrated tree. The union is exactly
35 added runtime paths, 18 changed, zero removed; an injected undeclared
addition remains rejected. Both the raw failure and this composed result
are retained for the consistency review. This is not a claim that the raw
single-batch command accepts the integrated tree.

The resumed local proof initially failed its raw checkout stroke-hash assertion:
Windows had added one CRLF terminator to each of the ten generated JSON files.
Every exact committed blob still matched its pinned conversion hash, and each
checkout equalled that blob after LF normalization. The proof now checks both
properties explicitly. No stroke bytes in Git or learner content were changed,
and the original failing log is retained.

Integrated mechanical results: 11,051 runtime hashes match the committed
manifest, with zero missing or mismatched files; four reproducible packages
contain 11,052 files including the manifest. The browser run has 76 captures
for 38 B195 articles, with all 23 tested narrow tables reaching their final
column and returning to the start. The local proof retains 17 triaged new
lint errors, one verified alternate-array warning, 14 baseline errors and
68 baseline warnings. The 43-article integrated glyph delta contains no new
rare glyph: the existing glyph in 左 is not attributed to this batch.

The wider final raw lint totals **35 errors and 90 warnings**, not the smaller
B195-local proof totals. The four additional errors are on the separately
reviewed #71 existing cards: missing 人 -と, 美 ミ and 草 -ぐさ rows, and the
old classifier's `structure-unclassified` expectation for 虞. Those fields and
reading tables were not changed by #71. All six final lint/reading-option/
reading-exposure/quiz-safety/word-quiz/metadata-scan outputs are byte-identical
to the 78a7e230 outputs after the two-line source correction.

Proofs are finite retained-selector ports and pinned JVM checks, not arbitrary
future-pool guarantees. The integrated issue-71 JVM proof identifies All and
cumulative N1 as the same 1,968-card set and 愚 as having no enabled on key.
Browser evidence is GitHub GFM plus responsive CSS, not native Android. No
frequency ranking, native-speaker certification, phone/font acceptance or
linguistic conclusion follows merely from manifest/package/CI checks.

## Confirmations

All original reviewers completed bounded confirmations, serially, with their
original findings and exact revised diff. Execution receipts verify the actual
response families, complete required packet delivery, one tool call per response
and no overlapping reviewer calls; they do not prove comprehension.

| Facet | Verified response model | Final verdict and actual confirmation scope |
|---|---|---|
| Correctness / scoped coverage | Claude Sonnet 5.5 | **CLEAN / CLEAN.** The 78a7e230 confirmation read the complete revised diff and six correction families, resolved the original findings, and raised source-attribution R1. The 2b25bc17 follow-up read the exact two-line diff and resolved R1 with no regression. No fresh live-source fetch, fixture audit or #71 re-review was claimed. |
| Consistency / quiz safety / scoped coverage | GPT-6.2 Sol | **Pass within the reviewed scope; no open must-fix.** Independently checked the exact runtime/metadata deltas, all 29 B195 plus four #71 reciprocal pairs, final input equality, proof hashes and all 11,051 runtime hashes. A fresh 24-permutation replay removed both 迭–逓 directions and neutral co-placement without unsafe padding. The stock execution and wider samples remain supplied evidence; the raw integrated command is still red. |
| Comprehensibility / scoped coverage | Gemini 4 Neon | **CLEAN / CLEAN.** Read all 506 revised diff lines, resolved the radical/source-language findings and found no regression. Parsed all 76 capture/23 scroll records and visually inspected six final PNGs: mobile 迭/逐/遵/遷, desktop 逓/遷. Unchanged articles were not freshly reread; the original shared-sample review remains the bounded basis for them. |

Eight complete reports are retained: four initial reports (including the
correctness supplement), the first integrated correctness confirmation, and
three final confirmations. The optional raw-Markdown spaces remain untouched:
the inspected GFM collapses them, with no learner-visible defect. No consequential
unresolved claim or must-fix remains within the assigned scope.

Fresh final checks retain the same 35-added/18-changed/zero-removed runtime
delta and 11,051 matching runtime hashes. The four exact-commit packages contain
11,052 files and total 38,760,852 compressed bytes. Repository CI's unit-test
command ran 488 tests successfully on 2b25bc17. These are local results;
remote CI, immutable ZIP and anonymous release downloads still gate publication.
