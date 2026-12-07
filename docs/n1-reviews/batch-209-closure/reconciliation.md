# B209 review closure

**Snapshot:** initial `b844f9b66ce9a01855f5dd07a466ca3d22f22e1e`; learner confirmations `f58b959706e0b96ab087a58c9a4fdfcde6e56e03`; final code-reviewed `a1aa440db479c2d22fb742971b93ef4ebd2d895d`; accepted base `48921d4f1b586fd53e14c2e9c91a31f3487a2a3f`. No uncommitted learner edits.

**Scope:** 恕・惇・惟・惣・慧, five new word articles and seven retained article deltas:17 article scopes. Seventeen frozen reading dispositions comprise five selected keys and12 source-only rows;11 reciprocal support pairs remain. All three initial facets and learner confirmations had the same complete shared sample. The final C2 follow-up is code-only; learner verdicts carry by exact byte equality, not another article reread.

**Verdicts:** bounded assigned-facet results, not exhaustive certification. Eight article bodies changed; nine byte-identical bodies carry the stated prior evidence and confirmation interactions.

| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|
| `kanji/厚.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/忠.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/思.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/恕.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/惇.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/惟.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/惣.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/慧.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/眼.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/総.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/菜.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/おかず.md (retained delta)` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/忠恕.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/思惟.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/惇厚.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/惣菜.md` | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/慧眼.md` | CLEAN | CLEAN | CLEAN | CLEAN |

| Facet | Actual response/usage model | Stage | Responses | Usage records |
|---|---|---|---|---|
| correctness | claude-opus-5.5 | initial | 25 | 25 |
| correctness | claude-opus-5.5 | confirmation-final | 15 | 15 |
| consistency | gpt-6.2-sol | initial | 93 | 93 |
| consistency | gpt-6.2-sol | coverage-addendum | 30 | 30 |
| consistency | gpt-6.2-sol | confirmation-v1 | 33 | 33 |
| consistency | gpt-6.2-sol | confirmation-final | 16 | 16 |
| comprehensibility | gemini-4-neon | initial | 47 | 47 |
| comprehensibility | gemini-4-neon | confirmation-final | 34 | 34 |

8 serial review segments contain293 response and293 usage records. One direct call per response, no overlapping calls or review intervals; App idle handoffs are not physical process-exit claims.

**Code/integration:** CLEAN for the bounded raw-alternative audit change and shared existing list-declaration validation.

**Findings:**

- **C1-F1 — Minor; correctness; resolved; `kanji/惇.md:24`:** The coupled 惇/惇厚/厚 wording framed 敦厚 as an alternate without identifying the named dictionary headwords. Remedy: Name the Daijisen/Nikkoku 敦厚 headwords and the deliberate 惇厚 teaching spelling; do not infer relative frequency. Evidence: Complete1614860, carried sources and C1's fresh 敦厚 retrieval at confirmation. C1 resolves the defect and withdraws its stronger more-usual-spelling remedy. Confidence: High.

- **C2-F1 — Medium; kanji meaning; resolved; `kanji/惇.md:3`:** Retained 衷 and 允 offered actual sincerity senses without direct guards against 惇. Remedy: Append the two direct safeguards and explain the shared sense without substitution claims. Evidence: Complete retained articles, source adjudication and controlled real-core before/guard/reverted witnesses; final current rows cover both endpoints and neutral targets. Confidence: High on reachability and 惇/衷; medium-high on the register-asymmetric 惇/允 semantic overlap..

- **C2-F2 — Medium; Type policy; resolved; `words/忠恕.md:4`:** Broad overlapping clues cross-graded 忠恕 and 惇厚 despite an honest sourced distinction; 惇厚's hint also contradicted the accepted alternative. Remedy: Narrow 忠恕's practice clue to the Confucian principle, preserve its broader dictionary meaning, and remove both cross-Type declarations and acceptance prose. Evidence: Complete1717490/1614860, C1's fresh 忠恕 retrieval, retained direct Meaning safeguards and real-core own/cross spelling/kana probes. Confidence: High.

- **C2-F3 — Low; Type clue consistency; resolved; `words/惣菜.md:8`:** The displayed 惣-only cue contradicted deliberate credit for おかず. Remedy: Cue both 惣 and お, matching the retained partner; keep 総菜 recognition separate from selected spelling acceptance. Evidence: Complete1399580/1588930 and the31-input native Type controls; only three final grading changes concern the meal alternatives. Confidence: High.

- **C2-F4 — Medium; code/integration; resolved; `tools/audit_n1_batch.py:113`:** Shape/YAML equality could approve raw alternative declarations rejected by the native strict string-list grammar. Remedy: Check both old/new raw declarations with a shared native-string syntax rule inside the repository subset, retain generic field-set/value equality and all recorded-change constraints, and use that rule in the existing validator declaration checks. Evidence: First eight red cases and the f58 intermediate fix are preserved. C2 then found unquoted1e3/apostrophe gaps; eight further red subtests cover new/old/equivalent rewrites and canonical parse. Final151 targeted/526 full passes, canonical and actual-batch audit0, and a36-case real-core comparison distinguish quoted strings and the deliberate quoted-comma subset. Final original-C2 confirmation is preserved. Confidence: High.

- **C2-F5 — Low; Notes gate; resolved; `kanji/恕.md:14`:** The accurate 如/奴 comparison was outside Notes, violating the retained Notes-placement gate. Remedy: Move the existing contrast into Notes without duplicating it or stripping valid structure metadata. Evidence: quiz_safety changed to exit0 with24 retained warnings. Separate legacy lint remains exit1 with10 errors/15 warnings; no semantic ambiguity is inferred merely from those warnings. Confidence: High.

- **C3-F1 — Minor; comprehensibility; resolved; `kanji/惣.md:30`:** Source-only labels appeared without the local definition given on the other new kanji. Remedy: Define reference readings versus selected practice before the table. Evidence: Original C3 confirms the revised full text and current desktop/mobile captures; no comprehension regression in the eight changed articles. Confidence: High.

**Review corrections; original reports preserved:**

- **C1-spelling-frequency-inference — withdrawn:** C1 explicitly withdrew more usual spelling as an unsupported frequency inference. The supported headword/teaching distinction is resolved; author partial wording is historical, not an open correctness defect.

- **C2-initial-coverage — resolved:** The original incomplete comparison/allocation verdicts remain preserved. A bounded addendum added58 complete bodies (71 cumulative), checked17 dispositions and selected complete families; f58 confirmation read complete 弁/鋭/鋭い and brought cumulative unique comparison coverage to73, not147.

- **C2-kei-residual — resolved:** The addendum left 慧 versus 弁/鋭 UNVERIFIED pending actual retained senses and pair witnesses. Complete retained bodies and1174890 establish discernment/perceptive sharpness; direct guards and current/controlled real-core rows close that specific residual, not every neighboring perception sense.

- **C2-intermediate-parser-claim — resolved:** The f58 generic projection was not a strict list grammar. Its green118/523 tests did not close the later1e3/apostrophe counterexamples. The intermediate partially-resolved report is retained, with a separate code-only correction/confirmation and raw red/green/native evidence.

**Writer diagnostics:**

- **withdrawn-tei-donor — resolved:** 悌 is absent from the final runtime. Its genuine bareてい donor exposed retained弟's accepted alternative in sparse pools; full-pool absence and Meaning safeguards did not repair it. The source-backed deferral remains; this is not a reading-engine fix.

- **initial-type-row-count — resolved:** Historical initial Type output changed24 rows but only seven grades; corrected output changes22 rows but only three grades. Whole-row differences are not reported as grading changes.

- **render-header-binding — resolved:** Initial screenshots retained an older displayed version header despite candidate-body binding. All45 current captures show dd8ea675258e6a6f. Writer and C3 each inspected21 changed-scope captures; neither claim a fresh pixel read of the other24.

**Optional:**

- **C1; 惣 miswritten-form history and お惣菜 recognition — optional:** Unapplied; no added rare glyph, new model example or frequency ranking.

- **C1 final; Alternate 忠恕 headline and 惇 dictionary-label consistency — optional:** Unapplied; the current clue is deliberately narrower for Type and the body retains broader usage. No defect established.

- **C2; A more specific 思惟 clue — optional:** Unapplied; the bounded complete comparison review found no established current Type defect; no exclusion or alternative is invented from generic overlap.

- **C3; Frozen/pinned terminology, おかず wrapping and an inline 惟う reading — optional:** Unapplied and nonblocking after the full current sample and21 changed-scope images were confirmed.

**Limits:**

- CLEAN is a bounded assigned-facet verdict, not exhaustive linguistic, corpus, learner or full-import certification. Retained articles cover changed passages/direct interactions, not inherited teaching. Disjoint facets are not a model benchmark.

- All eight original review segments and reports remain immutable. Model response/usage provenance, exact read delivery, semantic review, pixel inspection and physical-process exit are distinct claims.

- Learner confirmations identify f58; a1aa changes only four code/test files and authoring notes. Exact17-article/manifest equality carries learner verdicts; the final C2 code stage is not a new learner review.

- Kanji and Type witnesses use real core; Word selectors use exact extracted source with the disclosed six-value stand-in. Finite probes do not cover every pool, importer/database/scheduler/UI or device behavior.

- Current native wrappers retain an earlier head label; manifest/contentVersion/full-corpus hashes bind their evidence to corrected learner bytes. The36-case strict-list probe likewise binds execution code by hashes and is not a complete header/ID/import test.

- The repository rejects commas inside list items even though the current native parser accepts quoted commas. Generic header projection is unchanged; shared strict checks apply to existing declaration-check call sites, not every possible metadata schema.

- Type has5829 words and31 inputs/stage, with three final grade changes for the meal alternatives. Genuine 敦厚/総菜/炯眼 spellings and しゆい/えげん readings remain distinct from selected-model acceptance; Wrong in those finite probes is not bad Japanese.

- Reverse Word Reading is a pinned-source screen:5824 retained words, five donors,26 matched families, zero potential targets, not native reverse execution. Reverse Kanji results are a bounded port; three イ cases are name-only, not selected ordinary readings.

- quiz_safety exits0 with24 warnings. Legacy lint remains exit1 with10 phonetic/classification errors and15 inherited warnings; no valid metadata was stripped to silence it. Full-suite ZIP/retry output is negative-fixture output.

- Writer and C3 current pixel scope is21/45 captures; remaining24 carry only the explicitly stated earlier evidence. GFM/local CSS and Windows Edge are not native Android/font/phone acceptance. Inherited 総 U+2EAF and the separate Android font issue remain open.

- Local signed-f58 archive verified11372 runtime hashes (+15/~7/-0) and four reproducible packages with11373 total files. Exact public signatures, current-SHA CI, GitHub ZIP and published-package receipts remain separate publication gates.

- Accepted delivery remains1071/1228 additions (1065 N1 plus six retained N2),157 absent until verified publication. The five reviewed candidates are not yet delivered; the overall mission remains incomplete.

- Private events/hidden reasoning, credentials, generated binaries and full proprietary publisher payloads are not published. Custody hashes do not establish another independent review.

**Accounting:**1,071/1,228 additions delivered at the accepted base =1,065 N1 +six preserved N2;157 name-use rows absent. Five reviewed candidates are not yet delivered. Only verified publication advances those counts.

All891 initial custody artifacts remain intact alongside corrected evidence and original reports. Independent review, byte custody, local native witnesses, public delivery and device acceptance are distinct.
