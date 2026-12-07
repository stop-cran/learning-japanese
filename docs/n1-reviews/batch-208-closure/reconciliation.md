# B208 review closure

**Snapshot:** initial `fa197b9370bb546a22e550997e9005304c63e038`; final reviewed `905d3f665706fcb7c2172ce1d04af9e6022f32f0`; accepted base `b92566a40be1f223926e4826bd22bdc2ac0b3c2a`. No uncommitted learner edits.

**Scope:** 巴・巽・庄・弘・彦・彬, six new word articles, eight retained kanji deltas and the retained 俊足 explanation:21 article scopes. Eighteen frozen reading dispositions comprise six selected keys and12 source-only rows;13 reciprocal support pairs remain. Three blind initial facets shared the19-article sample/source access; the two added retained scopes were confirmed explicitly.

**Verdicts:** CLEAN within each assigned facet and retained-passage scope, not exhaustive certification. Eight bodies carry initial verdicts; thirteen changed bodies receive the stated correction-stage confirmations.

| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|
| `kanji/位.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/俊.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/包.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/報.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/屋.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/巴.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/巽.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/広.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/庄.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/弘.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/彦.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/彬.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/文.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/質.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/俊彦.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/俊足.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/巴.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/巽位.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/広報.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/庄屋.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/文質彬彬.md` | CLEAN | CLEAN | CLEAN | CLEAN |

| Facet | Actual response/usage model | Stage | Responses | Usage records |
|---|---|---|---|---|
| correctness | claude-opus-5.5 | initial | 31 | 31 |
| correctness | claude-opus-5.5 | confirmation-v1 | 18 | 18 |
| correctness | claude-opus-5.5 | confirmation-final | 22 | 22 |
| consistency | gpt-6.2-sol | initial | 56 | 54 |
| consistency | gpt-6.2-sol | adjudication | 6 | 6 |
| consistency | gpt-6.2-sol | confirmation-final | 36 | 36 |
| comprehensibility | gemini-4-neon | initial | 46 | 46 |
| comprehensibility | gemini-4-neon | confirmation-final | 42 | 42 |

Eight serial review segments contain257 response and255 usage records. The initial GPT segment has56/54; the counts are not forced equal. One call per response, no overlapping calls or review intervals; App idle handoffs are not physical process-exit claims.

**Findings:**

- **C1-F1 — Minor; correctness and scoped coverage; resolved; `words/文質彬彬.md:16`:** The substance interpretation was called essential despite the cited simplicity sense; the coupled 彬 explanation also omitted it. Remedy: Teach refinement/substance and refinement/plain simplicity in both articles without presenting either as exclusive. Evidence: Complete1622220 sense2 and freshly inspected Nikkoku/four-character dictionary sections; C1 first confirmation resolves it and the other facets confirm the consistent teaching. Confidence: High.

- **C2-F1 — Medium; quiz safety; resolved; `words/巽位.md:4`:** The Type prompt also fit 辰巳 or 巽 readたつみ. Remedy: Specify the traditional on-reading compound and explain ソン + イ; no invented alternate card. Evidence: 2842460/1581580 and the final31-input Type witness distinguish the genuine reading-class prompt from merely observing Wrong. Confidence: High.

- **C2-F2 — Minor; quiz consistency; resolved; `words/庄屋.md:4`:** The headman title omitted the taught regional distinction and left it to a spelling cue. Remedy: Add especially Kansai and retain Start with庄 only for the alternate spelling issue. Evidence: 1349360/1752170; final Type controls retain the primary answer and do not deny legitimate 名主/荘屋 usage. Confidence: High.

- **C2-F3 — Medium; kanji meaning; resolved; `kanji/彬.md:3`:** The literal refined overlap with retained粋 was unguarded. Remedy: Add only the direct 彬/粋 guard. Evidence: 1372410/2848938, complete retained teaching and actual native symmetric endpoint/neutral-target witnesses; transitive neighbors do not establish this pair. Confidence: High.

- **C2-F4 — Minor; kanji meaning; resolved; `kanji/庄.md:3`:** Retained館 teaches theやかた manor branch, making the unguarded manor label defensible. Remedy: Add only the direct 庄/館 guard. Evidence: Full retained館 body and actual endpoint/neutral-target native witnesses; initial reduced-pool failure is retained. Confidence: Moderate in the narrower literary/rural overlap; high in the witnessed guard effect.

- **C2-F5 — Minor; kanji meaning; resolved; `kanji/弘.md:3`:** The spreading/distribution branch of布 overlaps the literal spread-widely label. Remedy: Add only the direct 弘/布 guard. Evidence: Retained布/頒布 and1482000, with native tests of both endpoints and distractor co-occurrence. Confidence: Moderate-high in the semantic overlap; high in the witnessed guard effect.

- **C2-F6 — Medium; Type quiz safety; resolved; `words/俊彦.md:4`:** An ending-character cue did not justify rejecting俊足's documented gifted-person sense for the gifted-man prompt. Remedy: Use gifted or accomplished man, retain rarity in teaching, remove the cue and accept exact俊足 only one-way; explain both articles and the駿足 restriction. Evidence: Complete1340940/1882280, bounded publisher adjudication and original C2 adjudication/final confirmation. Actual grade changes are only俊足→Alternative andしゅんそく→KanaOnly matched俊足. Reverse runner and駿足 controls stayWrong. Confidence: High after source adjudication; initially unresolved applicability, not initially a proved defect.

- **C2-F7 — Minor; word meaning and prompt scope; resolved; `words/広報.md:4`:** The municipal bulletin branch overlaps the retained posted-notice label; the initial evidence left this undecided. Remedy: Use public-relations work, keep bulletin teaching and the弘報 spelling cue, link the掲示 distinction and add only the direct choice guard. Evidence: Complete1250620/1593040 and original C2 adjudication; guarded pairs witnessed in both directions. No広報/掲示 Type alternative. Confidence: High after bounded source/label adjudication; initial context overlap alone was insufficient.

- **C3-F2 — Minor; comprehensibility; resolved; `kanji/巽.md:46`:** Not safe meaning contrasts was quiz-author jargon and the linked comparison characters had no English glosses. Remedy: Explain the wind/yield/reverence overlaps in learner-facing language without implying word-level interchangeability. Evidence: Current complete passage and mobile/table-edge rendering; original reviewer confirmation. Confidence: High.

- **C3-F3 — Minor; comprehensibility; resolved; `kanji/彦.md:37`:** Nikkoku was undefined in彦 and文質彬彬, disconnected from the cited dictionary name. Remedy: Expand Nihon Kokugo Daijiten in both articles. Evidence: Complete revised bodies and original reviewer confirmation; one shared terminology defect across two passages. Confidence: High.

- **C1-F2 — Minor; correctness; correction regression; resolved; `kanji/巴.md:44`:** The first correction at1c4b43ec introduced a closed巳 interior claim for modern Japanese包; retained包 had the same coupled mnemonic issue. Remedy: Restore the qualified usual-modern-Japanese己-like comparison, say起 also contains己, and correct the retained mnemonic with a precise official-table citation. Evidence: Official2010 Joyo PDF p140 glyph inspected by writer and reviewers, corroborating native stroke geometry, and the same-font preview. C1 final confirmation raises confidence and resolves the introduced regression. Confidence: High.

**Review corrections; original reports preserved:**

- **C3-F1 — withdrawn:** The original claim that the supplied Japanese包 image showed a closed巳 loop was mistaken. The initial己 comparison was supported. Original report, the mistaken first edit and old score penalty remain preserved with an additive erratum, not rewritten as a successful correction.

- **C1-font-fallback-hypothesis — withdrawn:** CDP identifies Yu Gothic in this local preview and the enlarged same-font image is open. C1 explicitly supersedes its fallback hypothesis; no Android or other-device font behavior follows.

- **C1-five-carried-source-limits — resolved:** C1's first confirmation freshly checked the山彦やまひこ attestation,弘/巴 formations,字通's differing彦 classification and弘報 rewriting link. The広報 side remains carried. Final confirmation read the12-family packet and omitted binding records; initial consequential limits are not hidden by the old CLEAN table.

- **C3-final-text-arithmetic — resolved:** Both final report artifacts say14 packet files while listing17. The exact direct-view receipt verifies all17 complete texts and23 image requests. This additive writer correction preserves both originals and changes no scoped verdict or image claim.

**Writer diagnostics:**

- **unsafe-initial-meaning-pairs — resolved:** The original reduced kanji witness recorded1152 failures for three omitted pairs; the word witness recorded768 for広報/掲示. Final direct-guard witnesses are clean within their exact scope. This is content repair, not an engine fix.

- **withdrawn-yamabiko-word — resolved:** The abandoned山彦 draft produced172 protectedやまひこ exposures in256 draws. The card is absent from the final runtime and retained山 is unchanged; the source-only attestation remains. This is not a reading-engine fix.

- **review-induced-glyph-regression — resolved:** Primary glyph and actual-font inspection overturned the proposed巳 edit. New包 scope is confined to the coupled mnemonic/citation; original reports and wrong intermediate candidate remain archived.

**Optional:**

- **C1; 広報する example and older/less-common弘報 wording — optional:** Unapplied; no unsupported frequency claim or new model collocation is added.

- **C1; 俊彦 rarity and untagged support — resolved:** Sense-level rarity remains explicit; spelling/reading tags are not transferred. The recorded bounded support justification is not a frequency ranking.

- **C2; Authentic usage expansion and tomoe terminology polish — optional:** Unapplied unless needed for an evidenced defect; no example or finding quota.

- **C3; Jitsū romanization, shorter source terminology and repeated bullet register labels — optional:** Unapplied; required dictionary-name clarity was fixed without broad polish.

- **C3 final; Inlineしゅんげん after the俊彦 link on俊足 — optional:** Unapplied; the linked article supplies its reading. No scoped defect or additional edit is required.

**Limits:**

- CLEAN is scoped to the assigned facet and introduced retained passages, not exhaustive language, corpus or learner certification. Shared initial samples do not make disjoint facets a model benchmark.

- All eight review segments and their original reports are retained. Response/usage counts are separate; a launch label alone is not family verification. Exact returned text and image requests are not comprehension or pixel-exposure proof.

- C1's first confirmation omitted assigned records; later direct reads close the gap without rewriting that stage. C2's successful shell returns have an exact-text delivery supplement. Initial C3 read250 of1047 inventory lines plus a directory listing, not the whole inventory.

- Final native witnesses were run on dirty1c4b43ec, bound to CV0e65ad074e7a7033 and the exact full corpus, then matched to signed905d3f665706. They are not post-commit or whole-app runs.

- Real core drives kanji selectors and Type. Word selectors replay exact source fragments and11 fields with a six-value direction stand-in, not importer/Room/scheduler/UI. Finite cases do not establish arbitrary pools or exhaustive Type uniqueness.

- Final recorded reading draws:6464 kanji and1536 word, zero tracked failures. Meaning:65 kanji and25 word pairs, direct symmetric guards, partial/full and guard-removed controls. Guarded small pools may have three options; union-of-seeds output is not a single draw.

- All5824 words parse for31 Type cases. Only俊彦→俊足 Alternative and俊彦→しゅんそく KanaOnly matched俊足 change grading;29 grades remain. Four display hints do not alter grading. Actual native feedback wording for alternative credit and physical-device fit remain unverified.

- Supplemental non-frozen readings and reverse behavior retain their bounded port/source-join evidence, not new exhaustive native reverse execution. Full-pin source joins do not cover outside-pin attestations or recertify retained峰/ね.

- Legacy lint remains exit1 with13 errors/33 warnings: four pre-existing missing rows, six old structure-prefix assumptions and three old phonetic-key errors. Other diagnostic passes do not erase these limitations.

- Writer render custody covers56 images: six freshly inspected at the glyph round and50 carried for19 identical bodies. GFM/local CSS, official-source crops and font probes are not Android, phone or accessibility acceptance.

- The official PDF download/pin and page location are writer custody; reviewers' actual glyph observations are separate. No Chinese-font fallback was observed locally, and no device font repair was made.

- Signed local archive verifies11357 runtime hashes,18 additions/nine modifications/no removals; package and budget gates pass. Public exact-SHA CI, GitHub signatures/ZIP and uploaded packages remain separate gates.

- Accepted accounting is still1065/1228 additions,163 absent until verified publication. The six reviewed candidates are not yet delivered. Android issue147 and the overall N1 mission remain open.

- Private events/hidden reasoning, credentials, generated binaries, full proprietary publisher pages and the proprietary glyph image are not published. Evidence hashes establish custody, not independent review.

**Accounting:**1,065/1,228 additions delivered at the accepted base =1,059 N1 +six preserved N2;163 name-use rows absent. Six reviewed candidates are not yet delivered. Only verified publication advances these counts.

The1258-file initial custody remains intact alongside both corrections and the original conflicting glyph reports. Independent observations, byte custody, local native witnesses, public delivery and device acceptance are distinct.
