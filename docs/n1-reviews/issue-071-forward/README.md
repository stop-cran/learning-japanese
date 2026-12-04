# Issue 71: reviewed forward support correction

This records the independent implementation and review of
[issue 71](https://github.com/stop-cran/learning-japanese/issues/71).
The already-delivered 虞 gains one eligible botanical support word, 虞美人草
(ぐびじんそう, corn poppy), without replacing 恐れ or crediting another kanji.

## Snapshot and boundary

- Reviewed candidate: `dfa2fff356c5ee98123d3eb3b9d0d855e0aa2416`.
- Base: `77ef93f46d47e922c18170c961f77454fe8422e3`.
- Manifest version: `c203eb8bfec93f04`, with 11,051 runtime file entries.
- Shared sample: the complete new word, the four changed kanji cards
  (虞, 美, 人, 草), and unchanged 恐れ. Each report states additional reads
  and its actual facet coverage.
- No learner-facing edits were made after the three reviews. This closure
  adds contributor evidence only.

The [forward source record](../../n1-sources/issue-071-forward-correction.json)
supplements present-day support. It does not rewrite B190's mappings, receipt,
failed historical lookup or reviews. B195's source files, membership and original
blind packet remain unchanged. At the original local closure, B195's ancestors
were still unconfirmed and the chain was not publishable. The later B195
integrated confirmations and exact release receipt are separate evidence.

The only existing-card quiz-selection change is `quizOnyomi: []` to `[グ]` on
虞. Its full readings, existing selected おそれ question, title, level,
distractors and exclusions are preserved. The new word has no JLPT level.

## Independent reviews and attribution

| Facet | Verified response model | Verdict | Scoped coverage | Complete report |
|---|---|---|---|---|
| Correctness | Claude Sonnet 5.5 | CLEAN | CLEAN | [Correctness](correctness-review.txt) |
| Consistency and quiz safety | GPT-6.2 Sol | CLEAN, bounded compatible-selector evidence | CLEAN | [Consistency](consistency-review.txt) |
| Comprehensibility | Gemini 4 Neon | CLEAN | CLEAN | [Comprehensibility](comprehensibility-review.txt) |

These are three different model families, not three launch labels. Runtime
dispatch, usage and response fields are retained in
[correctness-model.json](correctness-model.json),
[consistency-model.json](consistency-model.json) and
[comprehensibility-model.json](comprehensibility-model.json).
All seven correctness and thirteen consistency usage/response events name their
respective models. All eight Gemini usage events and eight model-labelled
response events name Gemini. One additional unlabelled assistant event has zero
text and only a `read_powershell` request; it is not counted as a model-attributed
review response. The report-writing event names Gemini.

Execution was serial: correctness ended at `2026-12-04T06:42:07.975Z`, before
consistency started at `06:42:40.300Z`; consistency ended at `06:46:03.723Z`,
before comprehensibility started at `06:46:59.969Z`. Comprehensibility ended at
`06:51:17.486Z`. All three reviewers had the same identified candidate and
source access, without other reviewers' findings or the author's review rationale.
The scope is not a general model comparison or whole-corpus certification.

## Reconciliation

No reviewer established a must-fix defect or consequential unresolved claim.
Optional suggestions were evaluated against the actual lesson and kept
proportional:

| Observation | Disposition | Reason |
|---|---|---|
| Add the word to the 美/人/草 reading tables too | Optional, not applied | Each already teaches its selected reading with an existing linked example. The new reciprocal Common words entries explicitly give ビ/ジン/ソウ; table/list parity is not required. |
| Expand Lady Yu's identity or legend | Optional, not applied | Correctness and comprehension independently suggested this expansion. The existing named-person plus 草 explanation already prevents a false risk/beauty/person/grass derivation. The lesson does not need a historical narrative. |
| Explain the French origin of コクリコ | Optional, not applied | The verified synonym identifies the plant. Loanword history is outside this word's scoped job. |
| Add botanical katakana グビジンソウ | Optional, not applied | The hiragana reading already supports the written word. The source record preserves the katakana row's `re_nokanji` restriction; no second written-form reading is implied. |
| All and cumulative N1 are the same set; 愚 has no selected on key | Resolved in reporting | The proof's two 1,968-card labels are not independent pools, and the empty 愚 reverse row is not an exercised question. This qualification is retained below; no raw output is altered. |

The original reports remain intact, including their optional suggestions and
evidence limitations. No additional confirmation round was needed because no
reviewed learner bytes changed.

## Source and preservation checks

[Source evidence](issue71-sources.json) and the
[complete nine-family packet](../../n1-sources/issue-071-jmdict.xml) bind the
unmarked written 虞美人草, hiragana ぐびじんそう and sense 1 of JMdict 1245270.
The whole pinned source has no qualifying tagged 虞-containing written form.
The row-specific untagged exception is therefore explicit, not borrowed priority
from 恐れ. Kanjipedia and the actual Digital Daijisen plant entry independently
support the reading and plant identity; the separate novel entry is not used as
botanical evidence. None establishes frequency.

[Fresh acceptance](closure-acceptance.json), reproduced with [verify.py](verify.py),
confirms four reciprocal pairs, unchanged 恐れ and existing 虞 metadata except
the on selection, 1,078 preserved B190/B195 source/review files, zero additional
kanji and one eligible forward support mapping. All 94 files in the original
`b195-packet-ff8843d33e3d` session packet separately matched its saved SHA-256
inventory.

The [raw historical priority screen](historical-priority-screen.json) still
reports B190 虞 because that checker reads original batch mappings only. Across
its 250 B171-B195 rows and 424 selected mappings this was the sole missing
unmarked, non-recognition principal support. The
[explicit forward overlay](effective-support.json) adds the validated pair and
leaves no such gap in that bounded set. It neither falsifies the historical
output nor treats all untagged exceptions as errors.

## Quiz and delivery evidence

[selector-replay.kt](selector-replay.kt) contains the operative declarations
from Android `3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5`;
[issue71-quiz.json](issue71-quiz.json) records source hashes and bounded results.
The consistency reviewer independently compared the declarations to those
originals. The [clean replay output](selector-replay-output.txt) is retained.

- New グ and preserved おそれ: 512 seeds per listed pool, four distinct options,
  unchanged existing kun questions. All/N1 are the same 1,968-card set;
  Starter plus target contains 119 cards.
- New word reading: 512 seeds with 5,704 actual candidate word articles.
- Meaning: the new word and five direct exclusion partners, 128 seeds in each
  of both directions. Five four-card fixtures test both endpoints and neutral
  co-placement, 384 draws per pair.
- Reverse reading screen: six enabled target cards among seven inventoried
  cards; 愚 has no enabled on question. No newly drawable attested グ was found
  in the exercised prompts and pools.

The replay was captured before the candidate commit; its raw
`uncommittedCandidateIncluded` flag is retained. The candidate's corresponding
content, manifest and selector binding were subsequently checked independently.
The first driver's assertions succeeded, but temporary JRE cleanup encountered
a locked DLL. A separate replay exited successfully and the exact temporary
directory was later removed; no live helper remains. The clean output does not
relabel the initial cleanup failure as success.

[Content validation](closure-validate.txt) reports zero errors; rebuilding the
manifest left its version and file hashes unchanged.
[Exact-candidate package checking](candidate-packages.txt) covers
`dfa2fff356c5ee98123d3eb3b9d0d855e0aa2416`: four packages, 11,052 packaged files
(including the manifest), 38,760,862 compressed bytes, each within its budget.
The [local legacy budget](candidate-budget.txt) also has no warnings.
These are local checks, not remote CI or a downloaded immutable release ZIP.

## Documentation scorecard and render

Audience: an English-speaking Japanese learner recognizing, pronouncing and
using this particular plant name. The comprehensibility report adapts
"time to first success" to that learner task rather than software commands.
Its round-zero scorecard assigns 5/5 to all ten dimensions, average 5.0/5,
with per-dimension evidence and explicit source/render limits.
[Plain-language lint](readability.txt) independently passes both checks
(13.0 words per sentence; no filler).

Rounds: **0 only**. No post-review text changes or rejected editing attempts.
Stopped because the bounded target (average at least 4.5, none below 4) was met,
not because of a missing-evidence stop. These judgments are not calibrated
probabilities, a frequency assessment or native-speaker certification.

Renderer: GitHub Markdown API GFM with repository context, local responsive CSS
and headless Microsoft Edge. [Render records](render-results.json) cover five
changed articles at 1280 and 390 pixels (ten captures), with no page overflow.
The author and comprehension reviewer inspected these actual PNGs:

- New word: [desktop](render/desktop-04.png), [mobile](render/mobile-04.png).
- 虞: [desktop](render/desktop-03.png), [mobile](render/mobile-03.png),
  [mobile table right edge](render/mobile-gu-right.png).

The [scroll record](render-scroll.json) reaches `left=251`, `max=251` across all
ten table rows. The other three cards' six captures were structurally measured,
not independently visually inspected. There is no unresolved browser-render
failure in the inspected scope; physical touch discoverability was not tested.

## Remaining release boundary

This correction is locally reviewed, not shipped. Before publishing the local
chain, resume and confirm B195 explicitly, adapt hard-coded snapshot/version
assumptions, and regenerate corpus-sensitive option proofs on the integrated
candidate including this extra word and enabled prompt. Keep the original blind
packet and historical receipts immutable. Then run the normal signed
fast-forward, exact-commit CI, package/ZIP and receipt process.

No claim here covers arbitrary future pools, exclusion-unaware clients, native
Android importer/scheduler execution, a physical phone, whole-corpus cleanup or
completion of the remaining N1 mission.

## Verified publication

The [first-release receipt](publication.json) records `848ac8ae4ae822270f031a81eb1693eec9b4bfc7` as the
first published commit, with [successful exact-commit CI](https://github.com/stop-cran/learning-japanese/actions/runs/47356891951)
and all 11,051 runtime hashes verified against its immutable ZIP. The public
index and four packages were separately downloaded and verified. The five
reviewed runtime files are byte-identical to the independently reviewed
candidate. This is one separately owned support word and zero new kanji,
not retroactive B190 or additional B195 authorship. Native/device acceptance
remains outside the evidence.
