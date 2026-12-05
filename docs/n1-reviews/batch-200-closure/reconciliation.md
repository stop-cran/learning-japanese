# B200 review reconciliation

Snapshot: `d303aac85af3c4d2481f60c7b2f8ac346e4b14e9`, initial
`98790369cb1f6a32d6b6d3f6b303dcd237744721`, base
`07b940e6fa74080a213b242ed3933f0698a1aae4`; version `a3286ca81ba7537f`.
The reviewed commits are signed and local at this closure. Publication is a separate gate.

Scope: ten new kanji/strokes (韻 須 頑 頒 頻 顧 餓 駆 駒 騎), sixteen new
word articles, and changed passages in twelve retained articles. All three initial
reviewers received the same 26-new/12-retained sample. Actual read extents, supplied
sources and omissions remain in their original reports.

| Facet | Observed response and usage model | Initial / confirmation responses | Final assigned facet / scoped coverage |
|---|---|---|---|
| Correctness | `claude-opus-5.5` | 29 / 14 | CLEAN / CLEAN |
| Consistency and quiz safety | `gpt-6.2-sol` | 50 / 23 | CLEAN / CLEAN |
| Comprehensibility | `gemini-4-neon` | 66 / 16 | CLEAN / CLEAN |

These are observed execution fields, not launch labels or a model-quality ranking.
No separately named dispatch-model field was exposed. Every response made at most
one tool request; no reviewer tool intervals or active turns overlap across reviewers.
Initial reviews were blind. Confirmations reused each reviewer's own context.
The view-only receipts and older incomplete supplements are preserved. Exact shell
deliveries and the two actually returned ranges of a spooled shell output close the
identified receipt gaps; the truncated shell preview alone earns no read credit.

## Findings and dispositions

| Finding | Evidence and correction | Disposition |
|---|---|---|
| Moderate quiz ambiguity: 駆使 / 激励 | The actual 激励 answer says “encouragement; spurring on.” Complete JMdict 1244850/1253760 support a direct short-label guard, without equating exploitation and encouragement. Add 激励 directly to 駆使; do not rely on a path through 駆る. | Resolved |
| Minor coverage: 飢餓 / 飢饉 | Complete 1224090/1591080 support contextual English “famine” for 飢餓. The new sentence preserves hunger/starvation versus shortage focus, the original title and the existing exclusion. | Resolved |
| Minor comprehension: 餓's floating caveat | Name う.える in 餓える as the reading outside the standard-use table. The captured Kanjipedia record supports that referent; table status does not establish invalidity or rarity. | Resolved |
| Minor comprehension: 頻繁's semantic “reading” | Use “sense” for the incessant/continual interpretation, preserving pronunciation ひんぱん and the context qualification. | Resolved |
| Confirmation hypothesis: 頒布 / 供給 | The exact 44-line 供給 card and complete pinned family 1233630 distinguish making a resource available from dissemination. “Provided booklets” is a broader scene paraphrase, not an established interchangeable quiz answer. No extra exclusion; no claim that 供給 cannot take printed material. | Withdrawn |
| 駒 comparison wording | 拘 shares exact 句 and 釣 has 勺. The unchanged statement that only 駒 combines 馬 with 句 is true. Greater precision is nonblocking polish, not a remaining defect. | Optional |

The other optional notes concern already-explained old-form 區, an additional
nonmandatory 須 reading, authoring terminology and inherited hard wrapping.
They were not converted into required fixes. No actionable defect or consequential
unresolved claim remains within the assigned scope.

The initially UNVERIFIED English-label coverage for 頒布 and 頻繁 was completed,
not retroactively assumed: the consistency reviewer read all 419 and 173 labels,
then resolved the one narrow supply hypothesis using the requested source packet.
The other fourteen new-word vector inspections retain their original scope.
This is not a full dictionary audit of every unrelated word or an arbitrary-pool guarantee.

## Execution and content evidence

The actual extracted Android parser/entity/WordCard/WordQuizBuilder path is pinned
to `c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07`, with disclosed stand-ins.
The new direct edge is exercised in both target orders and JpToEn/EnToJp:

```text
RED:   result	5778	33	38	2112	1216	6
GREEN: result	5778	33	38	2112	1216	0
```

The six RED failure records are four partial summary rows (64 co-presence draws)
plus two full-pool hits, not six draws or six wrong answers. The original 32
tested edges remain blocked. The intermediate green run and earlier author
RED/GREEN attempts are retained separately.

The focused Python delta compares the signed initial candidate with the actual
one-header correction: seventeen targets, 3,400 before/after full-pool draws and
192 partial draws, including a third target with both words as distractors.
No new cutoff, sampled or outside-tier labels appear. 駆使 and 激励 each lose only
the other, going from 48 to 47 members. Three-choice partial results are allowed;
unsafe backfill is not. This is separate from the preserved initial 101-pair proof,
not a newly run 102-pair proof.

All 26 frozen reading strings remain: fifteen selected rows, eleven recognition-only
rows and fourteen effective practice keys because 駆's two kun forms share か.
All 29 required mappings are reciprocal. No identity, easier level or new-word
JLPT assignment was changed.

The final correction run records 492 Python tests passing, validation with zero
errors, and successful audit, quiz-safety, reading-exposure, reading-option,
metadata, word-quiz, budget and grammar commands. Raw legacy lint still exits 1
with **22 errors and 30 warnings**, byte-identical to the initial output. It is
not called green. Initial schema/alias findings, fourteen retained metadata
substrings and other explicitly bounded reconciliations remain in the evidence.
Fixture HTTP429 output and the duplicate-ZIP warning remain in the unit-test log.

The exact signed archive record verifies 11,225 runtime hashes: 36 additions,
twelve modifications, no removals or mismatches. Four deterministic package ZIPs
contain 11,226 entries including the manifest. These local checks are not yet
public delivery receipts.

## Render and evidence limits

The initial comprehension reviewer inspected all 38 paired desktop/mobile images
and all five right-edge sheets covering twenty reading tables. The author and
same reviewer inspected all eight fresh correction images at 1280 and 390 CSS
pixels. Readability passes for all 38 current articles. The unchanged 餓 table's
right edge retains its original visual proof; fresh capture metrics also record
horizontal travel and reset.

These are GitHub GFM/headless Edge captures, not native Android/phone WebView,
font-scale, touch, accessibility or native-speaker acceptance. The JVM harness
is not Room, Compose or production-import testing. Five latent reading-exposure
cases and the 顧/み name-only one-holder case remain explicit; supported production,
Starter-padded and non-name one-holder counts are zero in the bounded models.
Old APKs ignore guards and curation. Hashes prove byte consistency, not comprehension.

The incorrect B191 preview attempt captured no images and is excluded from
render evidence. Packet framing, UTF-8 diagnostic and earlier native-runner
infrastructure failures are preserved as failures, not counted as quiz RED.
Full proprietary dictionary pages and source images are not republished.

At closure the accepted delivery count remains **1,018/1,228**; these ten reviewed
cards await publication. Acceptance would leave five Joyo and 195 name-use rows.
Final mapping reconciliation, bounded partner-note maintenance, NOTICE/README
refresh and the later Android font work remain separate mission obligations.
