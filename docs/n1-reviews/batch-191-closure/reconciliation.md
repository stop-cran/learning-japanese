# B191 review reconciliation

Snapshot: final reviewed candidate `51515e9e48ed152f025eb3b07f7d7057a01b2db1`, content version `a02c8e8048d0ca6c`; initial shared snapshot `fca8ad2e48d4a892fa5272d3510eb670d62a1e45`; first correction `6addb7535f4eed4299e389316620d6cf31bc8fec`; accepted base `6fd342011be8a034e9b1c9a480bea3cce22d4534`. No uncommitted learner changes are included. Publication remains a separate gate.

Scope: ten new kanji, seventeen new words and eighteen reused articles. The initial three reviewers received the same 45-article sample and distinct facets. Reused whole articles supplied context; acceptance concerns the changed passages and their B191 integration, not a new certification of every baseline claim. Source coverage, semantic coverage, actual delivered ranges and later confirmations are distinguished below.

Verdicts: **CLEAN** for correctness, scoped coverage, comprehensibility and the bounded consistency/quiz-safety scope for every article listed below. CLEAN means no actionable defect or consequential unresolved claim remains in that scope; it does not mean exhaustive linguistic correctness or safe choices in every hypothetical pool.

| Scope | Articles receiving those verdicts |
|---|---|
| New kanji | 褒, 襟, 襲, 覇, 訂, 託, 訟, 詐, 詔, 詠 |
| New words | 褒美, 襟, 胸襟, 襲う, 世襲, 制覇, 改訂, 訂正, 託す, 委託, 訴訟, 詐欺, 詐称, 詔, 詔書, 詠む, 朗詠 |
| Reused kanji | 世, 付, 制, 委, 改, 書, 朗, 欺, 歌, 正, 称, 美, 胸, 言, 訴 |
| Reused words | ほめる, 歌う, 言付ける |

## Review identity and coverage

Actual response-model metadata, not launch labels, identifies the three families. Initial reviews were blind to other reviewers' findings. Later confirmations received the relevant reviewer's own findings and exact corrections. The App children and their tools ran serially. Every receipt records one tool call at most per response and no overlapping tool calls.

| Reviewer and actual model | Accepted evidence | Important boundary |
|---|---|---|
| Correctness: `claude-sonnet-5.5` | 56 response records; complete initial common sample; primary, frozen, external and eight dictionary shards | No fresh external dictionary fetch or quiz-safety approval. Correctness carries forward over unchanged teaching claims; the small 朗 practice clarification was checked against unchanged metadata and confirmed by the other assigned facets, not newly reviewed by Claude. |
| Initial consistency: `gpt-6.2-sol` | 97 initial response records; 134 cumulative through its addendum; common-sample delivery and later source-hold resolutions | Both reports explicitly leave semantic work incomplete. The addendum count includes the initial turns; neither report is rewritten as a clean sign-off. |
| Semantic continuation: `gpt-6.2-sol` | 84 initial response records, then 44 new addendum records and 23 new confirmation records | Its initial partial receipt retains 65 sources with incomplete literal delivery. The subsequent complete seven-word packet and final correction packet close their assigned gaps without retroactively changing that receipt. |
| Comprehensibility: `grok-4.7` | 65 initial response records and 14 new confirmation records; complete initial sample and exact 朗 correction | Correctness and quiz safety were unassigned. Image reads and mechanical scrolling evidence are individually recorded, not claimed for every screenshot. |

The semantic continuation first closed 38 article verdicts and the original two findings, leaving seven words. Its subsequent addendum read all 18 narrowed payloads: seven articles, all 1,797 forward labels in their fourteen admission mappings, all 673 reverse meaning associations over 293 targets and all 115 reverse-reading rows. That examination established two further findings covering three pairs. Its final confirmation read all seventeen correction payloads, with no incomplete required range; it did not repeat the whole batch. The last child was archived after its report and provenance were saved, and no remaining process command line matched that child's session ID.

## Findings and reconciliation

| Finding | Evidence and impact | Remedy and disposition |
|---|---|---|
| Moderate; quiz safety; `words/託す.md:4,8,14–17,35`, `words/送る.md:4,13–17`; high confidence in overlap and bounded mechanism | JMdict 1610210 sense 2 and the actual “send; escort” label admit a defensible intermediary-send answer in a restricted pool. | **Resolved.** Direct `託す`/`送る` exclusion. Both target-role fixtures change from 100/100 forbidden draws to zero; neutral-target co-placement changes from 100 to zero; the partial pool retains two wrong choices rather than restoring the forbidden card. Full-pool samples were zero before and after, so no production exposure is inferred. Confirmed in the continuation's initial report and inherited in its later reports. |
| Minor; consistency, coverage and comprehensibility; `kanji/朗.md:11–12,37,43`; high confidence | Once ロウ links 朗詠, having a linked example no longer uniquely explains selecting ほが.らか. GPT and Grok identified the same underlying contradiction. | **Resolved.** The paragraph explicitly selects ほが.らか and says ロウ has an example but remains unselected. Both frozen and practice metadata are unchanged. Grok and the consistency continuation confirmed the correction. |
| Moderate; quiz safety; `words/襲う.md:4,8,15`, `words/叩く.md:4,9,16,39`, `words/突く.md:4,9,18`; high confidence in admission and 叩く overlap, medium-high for 突く | Complete JMdict 1416170 and 1456890 entries support attack senses against the unqualified “attack; assail” prompt. The already-existing 叩く/突く exclusion is not transitive protection. | **Resolved.** Two direct exclusions, tested in separate four-word pools and both target roles. Each goes from 100/100 forbidden draws to zero, with two wrong choices; neutral co-placement also changes from 100 to zero. Full-pool forward/reverse samples change from 5/4 and 11/4 hits to zero. The same reviewer confirmed both remedies on the final signed snapshot. |
| Moderate; quiz safety; `words/胸襟.md:4,8,15`, `words/気.md:3–5,13–17,37`; high confidence in admission, medium-high in lexical ambiguity | The unqualified “feelings” component overlaps 気 sense 4 in complete JMdict 1221520. This does not claim that 気 replaces 胸襟 in 胸襟を開く. | **Resolved.** Direct 胸襟/気 exclusion. Both restricted-pool roles change from 100/100 to zero, neutral co-placement from 100 to zero, and full-pool forward/reverse samples from 9/10 to zero. Body, title and readings remain unchanged. The same reviewer confirmed the remedy. |
| Minor; evidence consistency; direct kanji proof metadata | A copied adapter retained the integer batch label 190. | **Resolved.** A separate replay identifies batch 191, with all other fields equal. The original proof remains preserved. This was an evidence-label defect, not a newly discovered learning defect. |

The last correction changes only two runtime article hashes. All 45 teaching bodies and non-exclusion metadata fields match the already rendered first-correction snapshot. All 172 earlier complete dictionary entries survive unchanged; exactly 1221520, 1416170 and 1456890 were added, yielding 175 recorded families and 55 inspected baseline word articles.

The refreshed proof contains 74 direct pairs, 148 directional fixtures and 71 target vectors. Among the previously recorded vectors, only the two corrected targets lose the named labels from `currentModeledTier`; the other three evidence fields acquire no additions. Three newly tracked baseline target vectors are regression-inventory expansion, not new runtime cards or new reachability. Printed reverse meaning membership falls from 2,254 to 2,251; two surviving 詠む rows change tie counts but not membership. The 100-seed named-target comparisons show no new observed labels. Those statements describe the actual records, not exhaustive native reachability.

## Optional and unsupported suggestions

- Claude's 襟を正す idiom expansion remains optional. The literal example is supported; its proposed frequency comparison was not freshly verified.
- Claude's “repeatedly” wording suggestion in 詐欺 remains optional, not an established consequential defect.
- GPT's clarification of 訴's eleven outgoing declarations versus an incoming 訟 exclusion remains optional; the text does not claim to enumerate all effective symmetric exclusions.
- Grok's simplification of editorial source terms and its suggestion of a pretext example for 託す remain optional. The stated teaching focus is covered.
- Tightening the 胸襟 title is an alternative editorial choice, not necessary after the direct exclusion.
- 継承/世襲, 訴え/訴訟 and a proposed 報酬 comparison were leads, not findings. The exact candidate lacks those proposed comparator articles; real 相続 and 訴える comparisons have direct protection. No finding is invented from the absent paths.

The shared 朗 observation is deduplicated. The GPT family supplied the verified additional pair findings; its earlier mention of 気 in an unresolved tier is not relabeled as an independent later-model discovery. These were distinct facet assignments, not a model benchmark.

## Mechanical evidence and limits

The final candidate has ten new kanji, seventeen new words, eighteen reused changes, ten strokes, 35 required reciprocal mappings, 24 reading dispositions and fifteen selected reading keys. The content validator reports zero errors; all 488 content-tool tests pass. The exact committed archive matches all 10,917 runtime hashes; the manifest delta is 37 additions, eighteen modifications and no removals. Reproducible indexed packages contain 10,918 files including the manifest and 38,577,668 compressed bytes.

The raw legacy linter remains **31 errors and 53 warnings**, byte-identical to the earlier corrected run, not green. The reconciliation separates accepted-base reused output (14 errors / 57 warnings), reused candidate output (14 / 52), seventeen new obsolete structure/phonetic-schema errors and the one verified 褒める mapping warning. Content validation and the scoped reading/meaning gates are separate evidence.

Reading evidence remains bounded: no production-pool or ordinary one-holder padded hit was found, with nine latent inventory collisions and one additional name-only Starter-plus-one case disclosed. 世襲's attested せいしゅう and classical 詠む/ながむ were separately examined without relabeling the runtime JMdict cache. Exclusions do not change reading-selector inputs.

Desktop and 390px mobile evidence uses GitHub Markdown with the local responsive wrapper in headless Edge. The actual prior-version captures are retained, not relabeled as new captures. All 25 kanji tables were wheel-scrolled to their complete right edge and back. The initial mobile viewport clips the third column; this is reachable overflow, not proof of touch discoverability. Named screenshots and contact sheets received visual inspection; not every image was independently opened.

No native-speaker certification, Android execution, phone acceptance, arbitrary-pool guarantee or new full-batch rereview is claimed. Historical partial reports and their exact delivery limits remain intact. Deferred Android font work remains separate until the N1 authoring stream finishes. GitHub signature verification, exact-commit CI, immutable ZIP and public package verification remain publication gates.
