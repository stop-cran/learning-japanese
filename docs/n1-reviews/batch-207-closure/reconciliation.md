# B207 review closure

**Snapshot:** initial `832e38bf973109d7bbac23b803214bafc272ffe8`; corrected learner/integrated `f25e5cbbf4d61761a391f33ba0ed352b0312e817`; accepted selection/base `b9228b49c381aa1ddbd9478e49e4d9996cbe5420`. No uncommitted learner edits are included.

**Scope:** 尭・峻・嵩・嶺・巌, six new word articles, and retained deltas of 分・別・壁・水・岩・峰. All17 frozen reading rows have dispositions: eight selected raw rows and nine source-only rows, yielding seven native queued keys. Fourteen reciprocal pairs include the unchanged primary 岩/岩 and 峰/峰 pairs. Three blind facet reviewers received the same initial17-article sample and source access; scoped coverage was assessed separately.

**Verdicts:** CLEAN within each assigned scope, not exhaustive certification. The two changed articles received confirmations from all three original reviewers;15 byte-identical articles carry their original scoped verdicts, not fresh rereads.

| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|
| `kanji/分.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/別.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/壁.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/尭.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/峻.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/嵩.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/嶺.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/巌.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/水.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/分水嶺.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/尭尭.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/岩.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/峰.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/峻別.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/嵩.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/嵩む.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/巌壁.md` | CLEAN | CLEAN | CLEAN | CLEAN |

| Facet | Actual response/usage model | Initial | Confirmation |
|---|---|---|---|
| correctness | claude-opus-5.5 | 21 | 5 |
| consistency | gpt-6.2-sol | 122 | 16 |
| comprehensibility | gemini-4-neon | 33 | 12 |

Response and usage counts match:209 records across six serial active review segments, with one direct tool call per response and no overlapping calls or parallel wrappers. Requested, selected and exposed response/usage labels agree; no hidden provider identity is inferred. App idle observations establish handoffs, not physical exit of idle CLI processes.

**Findings:**

- **C1-F1+C2-F1 — Minor, correctness and scoped coverage, resolved; `words/巌壁.md:33`:** The explicit 岸壁 comparison gave its true harbor sense without the relevant overlapping shoreline/cliff-wall sense. State both senses and partial overlap; retain spelling/context guidance without a frequency claim, new card or grading change. Full pinned JMdict1217050 senses1/2 and1839140; all three original reviewers confirm their assigned facets. Claude and GPT independently found the same omission. Different facet labels do not make two defects. Confidence: High in the source fact and localized omission.

- **C1-F2+C3-F1 — Minor, correctness and comprehensibility, resolved; `kanji/嵩.md:48`:** The note inferred a grow-worse meaning through accumulating debt and referred to an unshown source gloss with an unclear antecedent. Remove the note; do not add rare examples, expand frozen readings or claim the KANJIDIC gloss's provenance is known. 1372880's かさむ is neutral accumulation;2016200/2185610 support different こうじる/こうずる verbs. The card no longer teaches the removed gloss. All original reviewers confirm the correction. Claude supplied the lexical-evidence concern; Gemini supplied the complementary dangling-reference concern in the same note. One edited defect, not a model ranking or two independent corrections. Confidence: High in the dangling reference and neutral primary sense; the original attribution criticism was medium-confidence and the KANJIDIC gloss's origin remains unestablished.

**Review corrections (original reports preserved):**

- **C1-source-scope — resolved:** The reviewer clarified that plausible meant not independently fetched, not a consequential unresolved claim. Its source-attributed CLEAN judgments used adequate carried observations; its confirmation freshly fetched the Mozi fragment. The other Shinjigen/Daijisen claims remain carried for that reviewer, with a separate fresh writer recheck.

- **C1-comparison-paths — resolved:** Uninspected 岩/峰 comparisons meant the kanji articles. The retained words/岩.md and words/峰.md were read in full and assessed only in their changed-passage scope.

- **C2-lint-scope — resolved:** The reviewer corrected the initial binding's exit0 interpretation: it was the single-article Ada readability lint for 嶺, not legacy n1_batch_tool lint. Original invocation/output inspected; legacy exit1,10 errors/29 warnings and the unchanged 分わ.け omission remain explicit. No scoped verdict changed.

- **C3-image-arithmetic — resolved:** The initial14 inspected images were eight mobile full captures plus six edges. The omitted30 were17 desktop full, nine mobile full and four edges. The original nine-word/eleven-mobile phrases were corrected to six words and13 mobile captures including edges. Original report unchanged; no omitted image was retroactively claimed inspected.

**Writer diagnostics:**

- **unpublished-iwao-word — resolved:** Earlier native Word Reading offered validいわ against the proposed 巌/いわお word in64/64 trials. The standalone word was removed before initial review; いわお remains source-only on the kanji. Historical draft and failed witness are retained.

- **undersized-reading-harness — resolved:** The first harness incorrectly required at least two options in the deliberately undersized 岩 pool. The source-bound successor distinguishes legitimate one-option pools from protected-reading errors; original diagnostics are retained.

- **custom-agent-registry — resolved:** The App did not resolve the repository accuracy-agent name. No reviewer started on that failed construction. An ordinary App child used the identical public role rubric under normal permissions; this was not a denied-access workaround.

- **correctness-shell-aliases — resolved:** Two initial PowerShell alias-binding errors received tool-level success but no read credit. Later successful output delivered the five complete comparison bodies; exact-text supplements preserve both errors and actual delivery.

- **confirmation-family-extractor — resolved:** The first confirmation builder selected only139 non-primary entries and raised KeyError1839140 before creating an output directory. V2 includes the separate eight-primary chunk and asserts147 unique entries. The failed generator and diagnostic remain.

- **author-readability-limit — optional:** Earlier author scoring stopped at4.4 with dimension7=3 after two unsuccessful, uninstalled formatting trials. That is not a passing score or an independent/post-correction score; source-safe prose and the original review reports remain authoritative within their bounded scopes.

The correctness view-only receipts have separate exact-text shell-delivery supplements for both stages. Failed alias commands receive no read credit. All17 shared article texts were delivered completely. Exact complete returned text and audited direct-view ranges establish delivery lower bounds of five/forty/zero comparison articles for correctness/consistency/comprehensibility. Other read methods and blank boundary lines are not inferred. GPT's reported scope also includes three Git-read articles absent from the97-file comparison packet. These counts do not alter the separately verified complete17-article shared sample, prove comprehension or certify the unassigned comparisons.

The initial777-file custody plan is preserved additively. Corrected drafts, fresh targeted runs, source rechecks and five fresh browser captures remain distinct from initial evidence. Ten saved report artifacts represent six review segments, not ten independent reviews.

**Optional:**

- **C1+C3, Explicit 尭 phonetic labeling or a phonetic field — optional:** Unapplied; the sourced older-form account remains, and optional metadata absence is not a denial of a phonetic.

- **C1, 峰's unrestricted 嶺 spelling note — optional:** The reviewer says the existing hedge is accurate; unchanged.

- **C2, Non-queued ね/がけ recognition notes — optional:** Unapplied; source-only extras remain in the safety evidence, without expanding the frozen inventory.

- **C2, 嵩む amount emphasis or broader meaning guards — optional:** Unapplied; no ambiguous supported draw was established. Do not add guards from shared English substrings alone.

- **C2, 尭尭 recognition versus Type wording — optional:** Unapplied; literary recognition is a usage qualification, not a claimed exemption from SRS Type.

- **C3, Modern 領 reading beside the phonetic account — optional:** Unapplied; avoid implying that a present-day component reading predicts all compound readings.

- **C3, Plain-English expansion of search-only — optional:** Unapplied; the following sentence already supplies the practical spelling caution.

**Limits:**

- CLEAN means no actionable defect established in the assigned bounded scope, not exhaustive linguistic certification. Facets differ although the initial sample and source access are identical; no general model benchmark follows.

- Fresh writer publisher checks are not retroactive independent-reviewer fetches. Original carried-source and comparison-coverage limits remain; the unestablished KANJIDIC grow-worse provenance is outside the teaching after removal.

- Recorded14 initial and five confirmation Gemini image requests support the stated scope but are not pixel-exposure or comprehension proof. Its corrected omissions and actual legibility observations are preserved. Browser/GFM evidence is not Android, phone-font or accessibility acceptance.

- Five targeted JVM suites were rerun on exactly the corrected worktree bytes before the signed correction commit. The manifest and all consumed source hashes bind them to the commit; this is not a later whole-app build.

- Actual core drives kanji selectors and Type parsing/grading. Word selectors use exact source fragments, a WordDirection compile stand-in and Python serialization. Finite cases do not prove arbitrary-pool, scheduler, importer/Room/UI/device or semantic completeness.

- Native reading records3008 kanji draws with0 candidate exposures and226 expected unsafe-control exposures; word Reading records2176 draws with0 new-word violations and136 pre-existing 峰/ね exposures. Do not call the latter wholly clean. Meaning covers direct symmetric non-transitive guards and separate counterfactual/guarded counts.

- All5818 words were parsed in each Type stage and18 supplied inputs kept their grades with and without six hints. Hints are display cues, not accepted-alternative or reading-option changes; prompt uniqueness is not exhaustively checked.

- Legacy reading_options and n1_batch_tool lint remain exit1 diagnostics. The former overapproximates fallback after preferred slots; the latter has10 errors/29 warnings including a genuine unchanged 分わ.け omission. Neither is silently relabeled green.

- Original515-unit run and reverse evidence are carried, not rerun for two prose changes. Reverse kanji is a retained port; reverse word is a full pinned-dictionary screen of six unchanged donor keys, not native exhaustive reverse execution.

- Exact corrected local Git archive verifies11339 runtime hashes,16 additions/six modifications/no removals; indexed packages and budgets pass locally. Public exact-SHA CI, GitHub ZIP/signatures and uploaded-package delivery are still separate pending gates.

- Accepted accounting remains1060/1228 additions,168 absent until verified publication. Existing Android issue147/font limits and the retained 峰 issue70 are not claimed fixed; the overall N1 mission remains open.

- Original reports, failures, narrowed scopes and corrections remain archived. Private events, hidden reasoning, credentials, generated binaries and full publisher pages are excluded.

**Accounting:**1,060/1,228 frozen additions delivered at the accepted base =1,054 N1 additions plus six preserved N2 placements;168 name-use rows absent. These five reviewed candidates are not yet delivered at closure. Publication receipts, not this document, advance those counts.

Original reports, failed attempts, scoped corrections and source bindings remain inspectable. Hash equality establishes byte custody, not comprehension. Public delivery, browser rendering, native JVM witnesses and physical-device/font acceptance are distinct.
