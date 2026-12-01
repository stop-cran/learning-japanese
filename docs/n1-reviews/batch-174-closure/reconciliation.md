# B174 reconciliation

Initial snapshot: `c3afa2adf7c44b6e73caa31276a04f6c40fd7db5`.
Confirmed correction: `e7dd3e3330a406747c91f50d6e887a37651d6318`.
Integrated candidate: `5a06e3b7c6e5c7493286faa53ba9cda35a0e1d78`.
Scope: ten new kanji, eleven new words and changes to eleven reused articles.
Published before this batch: 758/1,228 additions; 470 absent. Drafts are not delivery.

Three blind, serial initial reviews used verified request/dispatch/response models:
Claude Sonnet 5.5 for correctness, GPT-6.2 Sol for consistency and quiz safety,
and Grok 4.7 for comprehensibility; each also addressed scoped coverage.
Every reviewer received the same 21-article snapshot and source access. Execution
traces verify complete returned text of all shared articles and one tool call per
response. Public fetches were denied in these reviewer sessions; author source
observations are not relabeled as reviewers' fresh inspections.

## Initial findings and author reconciliation

| Observation | Evidence and action | Final reconciliation |
|---|---|---|
| 敢えて negative-use warning omits its modern interpretation (Claude and Grok) | Added “not necessarily / not particularly,” the Daijisen sense 2(a) surprise example with kana/translation, and the distinction from deliberately not acting and archaic emphatic negation. JMdict teaching senses are now 1–2. | Resolved in both original reviewers' confirmations. |
| 擁 can draw 雇, “employ; hire” (GPT) | JMdict 1545740, 擁する sense 3, supports employing. Replaced the curated choice with 唯, added direct 雇 exclusion, retained the visual comparison and source explanation. | Resolved; GPT checked the actual replacement labels and reading pools. |
| 旺盛/健康 and 擁護/警備 meaning choices overlap (GPT) | Complete comparison entries support healthy/health and defence/guarding. Added direct pairs on the new words; native exclusions are symmetric. | Resolved; both directions confirmed. |
| Missing 升 and 枚 comparison links (GPT) | Added the kanji link from 斗 and the word link from 斤 without confusing 升's unit and container readings. | Resolved; readings, source identities and navigation confirmed. |
| 排斥 proposal/committee example sounds doubtful (Claude) | The report itself labels this judgment-based, not source-demonstrated. The author found no exact authoritative attestation, and replaced it with a passive sentence using the actual Daijisen example's foreign-made-goods object. Updated the explanation accordingly. No universal ban on 提案 or passive から is claimed. | Resolved by the better-grounded example; the universal-invalidity suggestion is withdrawn. |
| Historical 勇敢/ようかん not independently verified (Claude; access limit also in Grok) | Actual Daijisen heading and classical morphology were rechecked. The article now names that source rather than plural “dictionaries.” The reading-proof inventory does not add accepted app answers. | Resolved on author-supplied entry evidence; Claude withdrew the claimed accepted-answer impact. |
| 昆's insect sense in 昆虫 (Claude) | Kanjipedia meaning 1 explicitly gives the insect sense and 昆虫 as its example. Its separate formation account does not invalidate this modern lexical use. No unsupported “crowd” etymology was added. | Withdrawn against the precise source evidence; teaching retained. |
| 旺's shining sense (Claude) | Kanjipedia meaning 2 explicitly supports shining beautifully. A short cited clause is retained in the supplemental evidence. | Resolved on author-supplied entry evidence; teaching retained. |
| 十升/じっしょう unresolved (Grok) | No direct reading citation was obtained; Weblio 十升 returned 404. Replaced the example with the sourced approximately-18-litre equivalence. The ten-sho relation remains, without teaching this unresolved pronunciation. | Resolved as a teaching risk; no claim that the old reading was disproved. |

The supplementary author check of 敢えて's newly explicit negative sense adds
direct exclusions with 必ずしも, 別に and 大して. Complete pinned families
support the overlapping displayed glosses. These are partial-pool safeguards,
**not** claimed initial All-stack hits. Ten directional controlled partial-pool
checks use three unrelated loanword fillers. The first attempted witness used
猫/犬/山, whose shared wago tags could outrank a candidate; that failed assertion
did not establish a learner defect and was not counted as a passing check.

## Optional points

Implemented: accurate adverb wording on 敢; short glosses for 斗's outside-table
kun forms; “include” for 斗's non-exhaustive secondary-sense list; precise scope
of the spider example; explicit セイ-only curation on 盛; per-card 一斗 and 一斤
citations. Both initial reviewers' spider observations are the same optional
point, not distinct discoveries.

Not expanded: more 擁/embrace words, 擬える outside the frozen inventory,
昆布, a separate 斤 mass-unit sentence, wholesale table restructuring, or
additional 排斥 boycott/ostracism examples. No necessary scoped omission was
established. A missing frozen reading does not negate a sourced character sense.
The loaf wording does not assert a fixed package mass.
Confirmation suggestions for an additional deliberate-negative example,
more explicit Buddhist-word wording and narrower loaf wording remain optional;
none was an established consequential defect in the revised scope.

## Confirmation and integration

The same three reviewers returned serial bounded confirmations on the same
13-article revision, with no other reviewers' reports supplied. Verified response
counts were Claude 14, GPT 43 and Grok 8; request, dispatch and response families
matched in each run. All required confirmation files were returned completely;
GPT additionally read all 17 confirmation evidence files. Original initial
response counts were 55, 107 and 47. The six full reports and exact traces are
retained, not replaced by this reconciliation.

Correctness, scoped coverage and comprehensibility are CLEAN within their
assigned scopes, as is consistency/quiz safety. CLEAN is bounded, not exhaustive
certification. No actionable defect or consequential unresolved teaching claim
remains. Live public fetches still failed in the Claude and Grok confirmations;
the author rechecks remain explicitly author evidence.

Integration adopted `27b4ac3f8f49ee6ac401ce4c7699e61f566404bf` without
changing any of the 42 reviewed runtime blobs, the manifest or any of the 51
incoming paths. Both `baseCommit` fields were re-rooted; `selectionBase` stayed
at the B173 receipt. Unrelated upstream tracked bytecode was preserved, not
silently cleaned up. Combined-tree quiz outputs and scoped lint are byte-equal
to the reviewed outputs. The exact-string proof differs only in its snapshot.

The adopted upstream policy makes indexed packages the hard delivery gate
and legacy aggregate ZIP thresholds warnings. No B174 guard increase was made.
The integrated commit's deterministic package check verified 10,310 packaged
files (10,309 runtime entries plus the manifest) in four packages. Local Windows
working-tree byte counts are not used as final CI/commit-ZIP headroom.

## Evidence and limits

The combined dictionary packet has 97 completely inspected families (87 original
plus ten comparison families). Alternate 枚/ひら, rare ateji 枚/びら and
一枚/ひとひら are retained but are not the bread-slice comparison identities.
The 斤 untagged route remains row-specific; no other priority rule was weakened.

All 21 new articles have zero lint errors/warnings. The exact-base comparison
retains three old reading-row omissions on 打 and 19 surviving old warnings.
Content validation, manifest generation, batch audit, static reading options,
metadata scan, grammar check and local budget pass. Meaning checks remove the
five word pairs symmetrically and introduce no new printed-cutoff labels.
健康's newly sampled 倹約 was already in the modeled tier and means thrift,
not health. 必ずしも samples can include 必ず and 決して outside the retained
printed-tier approximation because wrong-option exclusions affect filling;
they were already sampled before these corrections. This is not exhaustive
native execution.

Reading checks retain zero production/Starter/non-name one-holder hits. The
explicit name-only 敏/び and reverse 雄/よう cases are not promoted to ordinary
on/kun claims. Exact-string word reading checks cover eleven targets, 1,100
sampled draws and eight reverse checks without an attested wrong key. No new
article uses a checked RareHan-range character.

No native-speaker, phone, Android or whole-set acceptance is claimed.
Android #147 remains separate. Exact-commit publication and its durable receipt
are the next gates; the publication directory records their subsequent results.
