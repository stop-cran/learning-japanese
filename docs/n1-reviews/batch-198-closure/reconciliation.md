# B198 review reconciliation

Snapshot: corrected signed candidate `1130763336f5cbbfbf25dd0e549e160672cb5e23`,
content version `3bcb3157f425efb6`; initial candidate
`181eda62b441b4be3b8df5c191a7a81acfed2cc5`, version `73bb8acb2faaeaa9`;
accepted base `3011533ca283f8ee0205272ed98da8b37610b61b`.
No uncommitted teaching content is included. This is the writer's reconciliation,
not another independent review or a publication receipt.

Scope: ten new kanji (鍛 鎌 鎮 閑 閣 閥 閲 闘 阻 陛), thirteen new word articles,
three reused word passages and eleven dependent kanji passages: 37 articles,
28 required reciprocal pairs, and all 20 frozen reading dispositions.
The fifteen selected raw readings produce fourteen distinct offered keys; the
two selected しず verb forms share a key. Five raw readings remain recognition-only.
New words receive no inferred JLPT level. Reused identities, metadata, easier
levels and original exclusions are preserved.

## Verdicts and independent coverage

| Facet | Initial review | Corrected confirmation |
|---|---|---|
| Linguistic correctness, Claude Opus 5.5 | CLEAN; scoped coverage CLEAN within the report's stated bounds | CLEAN; scoped correction coverage CLEAN |
| Consistency and quiz safety, GPT-6.2 Sol | NEEDS FIX; original overall scoped coverage UNVERIFIED, with named clean subareas | CLEAN for the inspected correction and supported-pool evidence; bounded correction coverage CLEAN, original overall coverage still UNVERIFIED |
| Comprehensibility, Gemini 4 Neon | NEEDS FIX on 鍛 and 鎌; scoped coverage CLEAN | CLEAN; scoped correction coverage CLEAN; both minor findings resolved without an observed regression |

The initial reviewers independently received the same identified snapshot,
the complete 23 new and fourteen reused bodies, rubric and source access. Their
assignments were different facets, not a model benchmark. Correctness read all
141 supplied dictionary families; consistency read the complete primary families
for thirteen new and three reused words, the actual reciprocal pairs and selected
comparison/label evidence. Its correction round additionally read the complete
current source record, four affected counterpart articles, all thirteen new
words' modeled label tiers and all ten new kanji choice records. The initial
comprehension reviewer read every shared article and inspected 73 full-resolution
images. Read extents and remaining omissions are in each unmodified report.

The runtime records verify 33 Opus responses (including its report-only erratum),
111 GPT responses and 95 Gemini responses in the initial rounds; confirmations
verify fourteen Opus responses, 55 GPT responses and twenty Gemini responses.
Each audited response made at most one tool request. The closure check also
requires no cross-reviewer tool overlap and all nine corrected image deliveries.
Response-model provenance and returned ranges establish execution
and delivered evidence, not comprehension. Original reports are retained even
where a later report narrows or corrects them.

## Findings and dispositions

| Finding | Disposition | Evidence and correction |
|---|---|---|
| Consistency F1, major: fixed 詰 label “pack tightly; press” is defensible for 鎮 | Resolved | Replace the fixed option with 銅, “copper”; retain a direct 鎮–詰 exclusion for fallback/reverse/third-target behavior. Keep the visual comparison in prose. Source: 鎮 Kanjipedia suppression/weight senses, complete 詰 and 銅 counterparts, actual headers and corrected selector proofs. GPT confirms the resolution; Opus confirms the changed copper statement. |
| Consistency F2, moderate: 紛糾 “complication; dispute” can answer 闘争 | Resolved | Add the direct 闘争–紛糾 edge on the new word, preserving the old card. Complete JMdict1451020 includes the labor-dispute sense;1505040 includes dispute/conflict. The narrower Japanese uses remain distinct. Both original reviewers support the label rationale; GPT confirms the behavior. |
| Comprehension F1, minor: “metal beside 金” obscures the 金/段 mnemonic | Resolved | The mnemonic now identifies 金 beside 段 and remains explicitly “Modern-shape mnemonic, not etymology.” Opus confirms the revised claim; Gemini confirms the standalone explanation and both rendered widths. |
| Comprehension F2, minor: かまをかける is not glossed on standalone 鎌 | Resolved | Add “ask a leading question” and cite the already retained complete entry1852260. The expression remains in kana, separate from the tool reading. Opus confirms wording, usage note and citation; Gemini confirms the standalone gloss and both rendered widths. |
| Writer's additional hypothesis: 閲覧 and unqualified 視聴 “viewing” label overlap | Resolved by a conservative direct guard | Add only 閲覧–視聴, not a transitive clique. Complete entries1175380 and1312070, both actual titles and full counterpart bodies distinguish written-material/web browsing from television/audiovisual viewing. 閲覧's existing example itself uses “viewing only.” Opus supports the language rationale; GPT supports the direct safeguard. No lexical interchangeability claim. |
| Correctness report precision: training sense of1380250 described as restricted to 精錬 alone | Resolved by report-only erratum | Training permits 精錬 and the rarely used 精煉, excludes 製錬. Refining/smelting is not restricted that way. Retain the initial report and its correction; the learner statement that 精錬 has a training sense was not defective. |

Findings are adjudicated against the specific source and displayed task, not by
majority vote. The independent language, consistency and comprehension
confirmations retain their separate assignments and limitations.

## Regression evidence and exact attribution

The three corrected direct pairs each went from 32/32 co-presences to zero in
each tested four-card forward, reverse and third-target fixture. Sparse fixtures
can return fewer than four options; no excluded option is restored just to fill
the presentation. Full-pool samples were:

| Pair | Initial candidate, forward / reverse | Corrected candidate, forward / reverse |
|---|---|---|
| 鎮–詰 | 100/100 / 0/100 | 0/100 / 0/100 |
| 闘争–紛糾 | 9/100 / 13/100 | 0/100 / 0/100 |
| 閲覧–視聴 | 10/100 / 3/100 | 0/100 / 0/100 |

These are option-pair co-presences, not counts of wrong answers. The initial
regression run and its failures remain retained; the final focused regression
was rerun at the exact corrected commit. The separate actual two-word-edge
delta restores precisely the initial 閲覧/闘争 headers, not a fictional published
base. Its 800 draws add no newly modeled or sampled labels at its four endpoints,
including outside-tier lists. The supplied comparison of all 92 shared all-pair
neighborhoods likewise adds no newly reported modeled or outside-tier labels;
紛糾 and 視聴 are the two additional reverse target IDs.

Fresh corrected-working-tree proofs cover 103 kanji pairs and125 word pairs,
with committed input equality retained. The all-guards-removed counterfactual
in those larger proofs is neither the actual correction nor a published-base
replay. The initial123-pair proof remains attributed to its earlier draft and
exact unchanged header binding; it was not rerun at the initial signed candidate.
The unpaired 鎌 word has its own corrected committed100-draw proof, covering729
modeled labels and244 sampled labels with no sampled outside-tier label.

The shared kanji distractor change was also checked for reading effects. The
supported complete N1/All pools fill 鎮 from curated cards; bounded Starter
configurations may use fallback. No non-name exposure hit was found in the
tested supported pools; seven latent collisions and one name-only control class
remain distinguished. The reverse comparison retains the two name-only 恵/へい
observations with borrowed 陛, no new non-name collision and no new meaning
fallback label in ten sampled older prompts. Word-reading checks cover thirteen
new targets,1,300 samples and the separate 缶/かま reverse case.

These are source-backed Python-port observations, not native execution or
exhaustive semantic clearance. Retained Android selector/caller source is at
`3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5`. Direct guards are symmetric and apply
between selected wrong options too; they are not transitive. Word callers use
the direction-filtered whole eligible stack, not an SRS queue. Kanji reading
option pools may grow through Starter borrowing. Meaning guards and reading
filters are separate mechanisms.

## Mechanical and rendering evidence

The first corrected-tree audit failed with “Quiz labels differ: 鎮” because the
duplicated ledger snapshot still named 詰. The ledger was synchronized to 銅
and the separate official rerun passed. The original failed run is retained.
Raw legacy lint remains **42 errors /40 warnings**, not green:17 new obsolete
schema/optional-field checks and two alternate-spelling warnings are reconciled
separately from25 inherited errors and38 inherited warnings.

The old metadata receipt incorrectly printed the base SHA as its snapshot.
It is not rewritten. The replacement explicitly identifies the initial HEAD plus
uncommitted corrected input, a null snapshot and21 matching manifest scan hashes.
It reports no new whole-word mismatch; 鍛え/鍛える and 鎮め/鎮める are substring
diagnostics, not newly misassigned whole words.

The committed manifest comparison verifies11,154 runtime hashes,33 added paths,
fourteen modifications and no removals. Four deterministic packages contain
11,155 entries including the manifest and38,901,996 compressed bytes; hard package
limits pass. Windows local legacy-byte counts are not substituted for eventual
CI and immutable-download receipts.

All five revised articles pass the current readability check. The author rubric
keeps rounds0 and1 unchanged and records a correction round: the original4.5
self-score missed defects; reassessing that known-defective state gives4.15,
and the retained corrections score4.6. This is an author assessment, not an
independent linguistic verdict or an automated acceptance gate.

The author inspected six corrected full pages (three each at1280×900 and390×844)
and three real horizontal-wheel right-edge reading-table captures. These bind
the changed 鍛/鎌/鎮 bodies to the corrected commit; the two word bodies are
unchanged and keep their original render evidence. All23 new articles received
both author viewports; the initial Gemini report additionally records its own
73-image inspection and the specific reused full-page images it did not inspect.
Gemini's confirmation inspected all nine corrected images individually and
reported no comprehension, scoped-coverage or visual regression.
This is GitHub GFM plus local responsive CSS in headless Edge, not Android,
physical-phone, font or touch-discoverability evidence.

The missing-legacy-context launch and default-Windows-archive CRLF mismatch
remain disclosed. The former was corrected by the existing wrapper; the latter
by per-command `git -c core.autocrlf=false archive`. The aborted archive-derived
packet is retained as failed evidence; the immutable corrected packet matches
the committed bytes. Neither repair changed learner content.

## Optional and limits

Correctness O1 (prefer 行く手/進路/通行 with 阻む) remains a medium-low-confidence
naturalness suggestion, not a demonstrated error in 道を阻む. O2 (clarify
“reigning queen” for 陛下) is informational; the current statement is correct.
Gemini's suggestions about whole-alternate-word link labels, pre-existing GFM
line breaks in 静まる and table punctuation remain nonblocking and unchanged.

No whole-corpus or arbitrary custom/partial/multi-holder-pool clearance is
claimed. The original consistency review's overall scoped-coverage verdict
remains UNVERIFIED; the confirmation closes only the named new-target/source/
counterpart gaps. Uninspected older comparison bodies and labels are not
silently certified. No native-speaker, native Android or physical-phone result
is supplied. Withheld content#73 and the Android#147 font work remain separate.

Publication status: review reconciled; signed public delivery remains pending.
At this point the delivered count is still998/1,228; these ten cards are not
counted as delivered. Signed fast-forward publication, every outgoing GitHub
identity/signature, exact CI, immutable ZIP and anonymous indexed-package
verification, followed by a durable receipt/checkpoint, are still required.
