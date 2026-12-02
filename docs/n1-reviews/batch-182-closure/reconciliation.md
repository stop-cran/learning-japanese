# B182 review reconciliation

Snapshot: initial `507bb5a3fc20c5f2ae379fcf68f0558145a42b40`; corrected candidate
`0d501964d07c83131ef8faca40cfb09547f3d8b3`; accepted base
`0a00adb3fcde41ae5fef2f334d96417feb51cb9f`. Intermediate correction
`fbbf6bcabad7c05ac8839a430fa2cf00ac64a7a6` is preserved, not amended.

Scope: ten new kanji, fifteen new word articles and the recorded changes in
twenty-two existing articles. The common initial sample contained all twenty-five
new articles. Correctness/scoped coverage: Claude Sonnet 5.5;
consistency/quiz safety/scoped coverage: GPT-6.2 Sol; comprehension/scoped
coverage: Grok 4.7. Request, dispatch and response models are verified separately.
Reviewers were initially blind to one another and to author adjudication.

Verdicts: original correctness, consistency/quiz-safety and comprehension reviewers
confirm CLEAN in their bounded corrected scopes, each with CLEAN scoped coverage.
CLEAN does not
mean exhaustive linguistic, arbitrary-pool, device or whole-set acceptance.

## Findings and dispositions

| Item | Original severity/facet | Evidence and correction | Disposition |
|---|---|---|---|
| 装甲した車両 illustration | Minor, correctness; initially UNVERIFIED, low–medium confidence | Claude accepted the transitive construction but could not establish the collocation. Replace it with dictionary-supported 装甲する, JMdict 1402300 sense 1. Both complete noun examples remain. The author also inspected the actual Kanjipedia 装甲 heading/readings/senses. This does not establish that the original phrase is ungrammatical or impossible. | Resolved; Claude confirmed. |
| 免疫 comparison ID | Minor, source accuracy | Replace unrelated 疫病神 1175070 with the discussed 予防接種 1543690. The complete family was already in the initial packet and is explicitly supplied again. | Resolved; Claude and GPT confirmed. |
| 瑠璃 / 紺 labels | Moderate, meaning quiz | Actual initial metadata reproduces the pair in 100/100 draws in each direction. Add one direct symmetric guard and a sourced broad-English-shade comparison; no claim that Japanese shade names are identical. Corrected draws are 0/100 in both directions. | Resolved; GPT confirmed, Claude accepted the comparison. |
| 疫病 / 天然痘 category/example labels | Moderate, meaning quiz; medium ambiguity confidence | Exact initial pair draws are 100/100 and 9/100 by direction. A direct guard yields 0/100 in each direction. The comparison distinguishes a general epidemic-disease word from smallpox; a conservative category/example safeguard is not dictionary synonymy. | Resolved; GPT confirmed, Claude accepted the comparison. |
| 音痴 suffix restriction missing from title | Moderate, meaning quiz | Narrow the title and cross-glosses to tone-deafness. Keep the general-aptitude sense explicitly as a compound ending, with 方向音痴. JMdict 1607660 sense 2 is suffix-only. 音痴/稚拙 still occurs in 100/100 draws each way, but the musical and general-skill labels are now distinct. No exclusion or nondrawability claim is substituted for the label repair. | Resolved; GPT and Claude confirmed. |
| Existing navigation | Minor, consistency | Link こぼす in 愚痴をこぼす and 症状 at the disease/symptom contrast in 疾患. Complete families 2795180/1557640 and 1320580/1351030 support these occurrences. | Resolved; GPT confirmed. |
| Word-reading proof's snapshot field | Consequential provenance gap, not an observed collision | The initial run used the draft checkout but recorded base HEAD. Preserve it. Run the replacement on the clean committed candidate; bind exact candidate/base, manifest SHA and all 5,488 word files. Fifteen target cases and 1,500 draws have no attested wrong key in the modeled pool. | Resolved; GPT inspected the wrapper and exact binding. |
| 疎 / 痴 / 愚 audit jargon | Minor, comprehensibility; high confidence | Remove priority-tag/query/frozen-label/process clauses from learner rows. Retain words, kana, glosses, actual usage qualifications and explicit recognition-only meaning of source-only. Technical selection reasons remain in the ledger. 瑠 and 疾 rows are also shortened. | Resolved; Grok confirmed all affected rows and found no regression. |

## Optional observations and bounded limits

- **然/ネン: resolved.** Add the newly useful reading row with 天然痘 and 天然,
  retaining original metadata/curation. Inspect existing 天然 and complete pinned
  1439580, link/cite it in both affected articles. This removes exactly one
  inherited lint error, not every older reading omission.
- **Citation/process polish: resolved.** Add already inspected ラピスラズリ,
  水痘/水疱瘡 and relevant comparison IDs; remove the new 愚 process sentence;
  combine 病's repeated metadata label. IDs stay on one Metadata line.
- **Reading-key wording: resolved.** There are 21 frozen rows, twelve
  card-scoped offered readings and eleven globally distinct normalized strings:
  璃 and 痢 both offer り. These are different counting units.
- **瑠璃 museum example: optional, unchanged.** Its following sentence explicitly
  selects a stone object. A possible older glass interpretation is not evidence
  that the sentence is unnatural; neither author nor reviewer has established
  that defect. No invented 瑠璃玉 replacement was introduced.
- **班/板 ぱん, archaic 疫病 えやみ, 甲高い, 浄瑠璃 and a full 装甲する
  sentence: optional scope expansion, not requirements.** Current linked lessons
  already address the taught readings. 甲's outside-table つめ observation must
  not be confused with ordinary 爪 or silently added to frozen kun metadata.
- **Rare 疾る note: optional breadth.** Its recognition note does not state that
  all other dictionary senses are forbidden. 疾い is limited to fast/swift,
  not 早い's restricted early senses; 疾っくに keeps its literal spelling and
  the と + っくに allocation.
- **玻璃's quartz/glass nuance and 免疫's contrasts under the established
  Synonyms heading: optional, unchanged.** No new substantive defect was
  established by the confirmation.
- **璃 source difference: unresolved cause, explicitly disclosed.** Frozen
  KANJIDIC2 and pinned KanjiVG animation have fifteen strokes; the inspected
  Kanjipedia entry displays fourteen. Preserve both observations without
  inventing why they differ. This is not a claim that the source conflict was
  resolved by a review vote.
- **External access limits remain.** Confirmations inspect supplied author
  Kanjipedia observations and complete pinned JMdict extracts; those are not
  relabeled as fresh reviewer fetches. The author did not claim a complete
  Daijisen 装甲 page inspection. The full 160-family author inventory is not a
  claim that each reviewer read all 160 families.

## Execution and evidence

All three initial reviews returned every new article completely. Their processes
and tool requests were serial; maximum concurrent calls and requests per response
were one. Initial responses/unsuccessful calls: Claude 98/3, GPT 179/20, Grok
98/6. Failures remain in the original reports and sanitized traces.
Claude and GPT confirmations used 13 and 36 responses, with no failed calls.
Grok's confirmation used eleven responses, with no failed calls. All sixteen
revised articles, actual diff, complete supplied family/comparison payloads and
source observations returned fully to each confirmer. GPT returned all
twenty-seven confirmation payloads. Every required return was verified directly
or through gap-free exact line ranges. The diff ending after the 音痴 heading's
three context lines is the complete generated hunk, not a missing file tail;
the complete revised article was independently supplied and read.

The confirmation packet uses the original approved root without mutating its
138-file initial inventory. A separate inventory binds 27 corrected payloads:
sixteen full revised articles, actual diff, twenty-six complete relevant
dictionary families, six comparison articles, exact manifest/package/diagnostic
evidence, the corrected word-reading proof and all 1,624 distinct modeled-tier
labels for the six reported-pair directions, without semantic filtering.
The complete 予防接種 family explicitly addresses Grok's initial excerpt limit.
Grok confirmed the vaccination/inoculation distinction and closed that limit.

The two direct guards also pass four depleted four-word fixtures: the selector
returns two wrong choices rather than restoring an excluded card. That
actual-initial comparison has 1,200 full-pool and 800 partial-pool draws.
The separate all-24-pair counterfactual has 9,600 full-pool and 4,800 partial-pool
draws; it removes all pair exclusions and must not be described as the initial
candidate. Removing the blue-shade pair exposes 1,620 additional conservative
cutoff members per target, versus 98/96 newly sampled labels. GPT inspected
the complete export and found no replacement collision, bounded to those inputs.
Broad category labels are not automatically synonyms of every member.

The final two constituent link/citation-only edits preserve every selector
metadata field relative to `fbbf6bca`. Earlier all-pair, kanji-meaning and reverse
samples carry forward through that equality, not as fresh executions.
The final word-reading and actual-initial six-direction proof were rerun.
Final reading/quiz/lint/grammar outputs were also rerun and are byte-equal to
the preceding corrected stage. The audit reflects the final 160-family packet
and current manifest.

New-article lint is clean. Nineteen inherited errors and ninety-five warnings
remain in the changed-existing scope, with exactly the 然/ネン error removed.
There are 36 required reciprocal support pairs and no source-only offered quiz
keys. The new-target probes report no production/Starter/one-holder collisions
and four latent nondrawable inventory cases. Reverse probes retain an explicitly
informational nanori-only 塁/る case, not an ordinary reading defect.

Preserved author preflights include the retired unrendered standalone 班 draft
whose sense-note suffix ぱん was missed by an automated reading inventory; the
literal 疾っくに alias correction; and 日's three-state reading proof, which
records the newly exposed colloquial ち option in Starter+痴 and the repair by
adding existing visual comparison 目 without changing readings.
The complete corrected 日 proof covers 130 cases/13,000 draws.

The raw gh representation of KanjiReadings.kt showed `^_`; canonical Contents
API base64 bytes verified against the Git blob and matched the retained source
after newline normalization. Preserve that representation discrepancy rather
than claiming an Android algorithm change. All quiz checks remain Python ports,
not native execution.

The exact final manifest verifies 10,575 runtime hashes; four indexed packages
contain 10,576 entries and 38,128,548 compressed bytes. Publication requires
separate exact-SHA CI, public-package verification and immutable ZIP integrity.
Legacy aggregate warnings are informational under the December-1 owner policy.
Android issue 147 remains separate; no native-speaker, physical-phone,
native-selector or whole-set acceptance is claimed.

## Attribution

Assignments were facet-split, not a model benchmark. Claude's source-ID and
example-attestation observations, GPT's reachable-label/navigation/provenance
findings and Grok's learner-jargon finding address different scoped obligations.
The source-process prose observation appears in both Claude's optional notes
and Grok's finding and is one underlying issue, not two unique discoveries.
Optionality, confidence and severity are retained rather than resolved by votes.
