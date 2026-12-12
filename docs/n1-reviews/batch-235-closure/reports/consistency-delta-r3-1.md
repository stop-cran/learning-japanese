Snapshot: 2082185e3ef578a18e740e98d86f69454aa8dec6
Model: GPT-6.1 Sol (`gpt-6.1-sol`)

B235 R3 delta recheck — consistency/quiz-safety and scoped coverage

No new actionable findings. All fifteen scoped paths remain CLEAN for both facets, subject to the evidence limits below. I accept the author's no-change disposition on my optional R2 broad-exclusion observation. Conservative exclusions need not assert synonymy: spindle trees are not textile spindles, triangles/squares are not spindle shapes, and metalworking operations are not pig iron. The existing text calls the titles overlapping rather than equivalent. Reconsidering that conservatism can remain a later editorial choice, not a B235 requirement.

## Per-path verdicts

CLEAN means no actionable issue found within the assigned article/delta scope and supplied bounded trials; it is not universal runtime or native-device certification.

| Path | Consistency/quiz-safety | Scoped coverage | Basis |
|---|---|---|---|
| kanji/遼.md | CLEAN | CLEAN | Unchanged from R2; identity, selected リョウ and reciprocal 遼遠 support remain consistent. |
| kanji/邑.md | CLEAN | CLEAN | Changed Notes clarify the attested オウ collision without enabling a prompt; source-only むら and recognition ユウ remain distinguished. |
| kanji/郁.md | CLEAN | CLEAN | Unchanged; selected イク, 郁郁 support and whole-word 郁子 treatment remain consistent. |
| kanji/銑.md | CLEAN | CLEAN | Changed historical descriptor preserves the attributed origin explanation, reading selection and 銑鉄 integration. |
| kanji/錘.md | CLEAN | CLEAN | Changed Notes clarify the attested ツイ collision; all three metadata readings remain recognition-only with no reading question. |
| words/遼遠.md | CLEAN | CLEAN | Revised register/example statement now accommodates the dictionary-authored short examples; both constituent links and selected reading remain intact. |
| words/都邑.md | CLEAN | CLEAN | Tengu clarification has matching JMdict evidence/citation; target identity, grammatical label and constituent links are unaffected. |
| words/郁郁.md | CLEAN | CLEAN | Unchanged; canonical repeated-character spelling, iteration-mark explanation and typing hint agree with the reported grading. |
| words/銑鉄.md | CLEAN | CLEAN | Unchanged; selected せんてつ and disclosed ずくてつ remain consistent with the exercise scope. |
| words/紡錘形.md | CLEAN | CLEAN | Unchanged; ぼうすいけい selected, つむがた disclosed, and three constituent links preserved. |
| kanji/形.md | CLEAN | CLEAN | Retained scope unchanged from R2: linked ケイ example, Common words bullet and entry 1710680 citation. |
| kanji/紡.md | CLEAN | CLEAN | Retained scope unchanged: linked ボウ example, Common words bullet and entry 1710680 citation. |
| kanji/遠.md | CLEAN | CLEAN | Retained scope unchanged: linked エン example, Common words bullet and entry 1616040 citation. |
| kanji/都.md | CLEAN | CLEAN | Singular citation-label correction matches the one added entry; existing linked ト example and Common words bullet preserved. |
| kanji/鉄.md | CLEAN | CLEAN | Retained scope unchanged: linked テツ example, Common words bullet and entry 1392450 citation. |

## Every changed passage

- `kanji/邑.md:47`: adding “even though it is a reading of 邑” accurately explains why offering おう as a wrong option is unsafe. Kanjipedia evidence lists オウ. Empty quiz arrays, retained source readings, recognition example and meaning-quiz eligibility are unchanged. No label/link/citation/count regression.
- `kanji/錘.md:45`: the parallel clarification is supported by 字通's スイ・ツイ and Kanjipedia's スイ→ツイ formation account. It does not silently promote ツイ into selected metadata or enable withheld prompts. No label/link/citation/count regression.
- `kanji/銑.md:26`: replacing “oldest Chinese character dictionary” with “ancient Chinese dictionary” removes the unnecessary ranking claim while preserving the named work, reading, attribution to 字通 and lustrous-metal explanation. The supplied precedent excerpts use the same description. No quiz-facing field changes.
- `words/遼遠.md:35`: the exception for dictionaries' own 前途遼遠 examples is consistent with the examples and attribution already on the card. Supplied source clauses distinguish those short examples from quotations from 真善美日本人 and 兵範記. The literary/register guidance remains proportionate; the noun/な-adjective labels, target reading and links do not change.
- `words/都邑.md:20,36`: the added tengu parenthesis matches the full supplied JMdict 1438850 first-sense explanation, and the Dictionary line explicitly assigns that entry to 天狗 rather than to 都邑. It explains an existing quotation rather than introducing a new target card or kanji–word pair. No 天狗 card is asserted by the packet, so no missing internal link is established. Existing 都/邑 links, noun label, target meaning, reading and examples remain unchanged.
- `kanji/都.md:48` and the corresponding progress-ledger `after` string: “entry 1653850” correctly introduces one ID and keeps the ledger synchronized with the article. The older three-ID “entries” list is preserved. No pair, reading or quiz declaration changes.

The article delta contains six changed scopes and seven changed prose/citation lines; the other nine article scopes are recorded byte-identical to R2. The supplied full non-generated delta adds only the corresponding ledger-string correction beyond the article changes. Generated manifest identity is provided separately by the snapshot/bindings/comparison evidence, rather than a manifest patch in that diff.

## Quiz, typing and integration comparison

The evidence supports unchanged R2→R3 behavior for the supplied bounded cases, not an unrestricted guarantee:

- The full article delta has no front-matter changes. Titles, selected/source readings, distractors, exclusions, constituent arrays and `typing_hint` therefore remain unchanged in the scoped articles. The declarations still select only 遼 リョウ, 郁 イク and 銑 セン; 邑 and 錘 have explicit empty quiz arrays.
- `b235-r3-revision-comparison.json` reports matching SHA256 values and byte-identical stdout for all four selector modes, the typing output and the complete literal installed reading trial. It reports 55 shared typing cases, no changed grades and no changed hints. I inspected that comparison; I did not independently compute those hashes or rerun the selectors.
- The raw checks log exposes the 55 typing rows and is consistent with the type-boundary witness: exact target spellings are Exact; hiragana/katakana readings are KanaOnly; 郁々 remains Wrong with `Repeat 郁 without 々`. The article explicitly recognizes 郁々 as valid Japanese but requests 郁郁 for this spelling-constrained exercise. The log/type witness's eight changed hint/results records concern the target-declaration ablation, not eight R2→R3 regressions; grades do not change in that ablation either.
- Related-word/constituent answers are still graded Wrong in both directions. That is identity/spelling grading, not evidence that such words have no semantic overlap: 銑 and 銑鉄, for example, can both mean pig iron.
- The pool-boundary witness binds R3 to the stated manifest and Android revision and reports six N1-only/N1-and-easier arms for the three selected prompts, each 64/64 available with zero attested wrong choices. `quiz_safety.txt` preserves the expected fallback behavior: 遼's three visual distractors share リョウ and supply no wrong-reading slots; 銑 gets only two such slots. These are not new failures.
- The rejected 紡錘 support candidate remains appropriately rejected: JMdict 1519920 permits つむ for 紡錘, so 積む/摘む could donate a correct alternative as a wrong option. 紡錘形 avoids that specific collision. Its separate attested reading つむがた remains disclosed; ぼうすいがた is not being treated as that reading.
- Comparison witness differences are not uniformly “identity only”: pool-boundary additionally changes `/kanjiInputSha256`; metadata-context changes the quoted 銑/錘 text and `/rawReceiptSha256`; pairs changes `/deltas[34]/ledgerSha256`, manifest version and revision. Those are consistent with the inspected prose/ledger delta. Type-boundary, historical-classification and source-check change only the listed candidate/manifest identities; metadata-delta lists only candidate. The pairs summary preserves three nonadjacent reading leads, not zero leads.
- Snapshot identity is internally consistent: tree `cf7fa193e11872c556d4b2b5719aae3985087ac8`, manifest SHA256 `234641f7539c876606da857b847e9ad3949872c7efd07a2fbabef35b943bb60e`, contentVersion `a38218bd26af2e92`. The supplied local/archive audit reports current runtime hashes and no legacy warnings. The pair witness reports 2417 required/active-union pairs, all 810 frozen pairs active, no required absences or failed directions, 3221 article blobs checked, and 2414 literal-adjacent readings plus three nonadjacent leads. In the actual articles/declarations, all ten required reciprocal pairs remain present: 遼–遼遠, 遠–遼遠, 都–都邑, 邑–都邑, 郁–郁郁, 銑–銑鉄, 鉄–銑鉄, 紡–紡錘形, 錘–紡錘形 and 形–紡錘形. No scope expansion is apparent.

## Checks, residuals and limits

The supplied R3 execution log reports every top-level mode exit 0 except gates, whose only nonzero subcheck is lint. It reports 541 passing suite tests and zero render overflow/table/anchor failures; these are supplied results, not tests or visual acceptance performed by me.

The raw lint output still contains 14 errors and 17 warnings. It must not be summarized as a clean lint pass. The five retained reading-row gaps (形 かた/-がた/なり, 遠 オン, 都 ツ) are pre-existing, outside the new retained passages. The nine new-card errors are the previously reviewed lean-schema disagreement with phonetic fields/structural classifications; R2 canonical-schema evidence supported retaining the classifications. R3 makes no change to these declarations. Likewise, meta_scan exits 0 while reporting 13 whole-run leads and eight substring matches. The known reference-work titles and separate/wrapped dictionary-citation scanner limitations remain; substring hits do not create new teaching obligations. No new actionable article defect is established by these unchanged residuals.

R2 limitations carry forward: the word-reading undersized 遼遠 pool produced two options, not a four-option success; unavailable draws are not passes; the literal installed trial retains the pre-existing 竜→りん hazard (base/candidate seed perturbation is not evidence that B235 introduced that reading). Equal R2/R3 stdout preserves those limitations rather than curing them. Finite trials do not cover arbitrary pools/seeds. I did not execute commands, tests, Git, hash calculations or app code; did not inspect a native phone/IME/handwriting/scheduler screen; and did not visually inspect the supplied render captures. I did not independently verify byte equality of the raw gate files against R2. Verdicts for retained cards cover only changed passages/direct interactions, not a fresh audit of their entire pre-existing content.

## Exact read coverage for this R3 recheck

Let F = `<writer-files>`.

Every file below was directly read in full, line range **1–EOF**, without sampled omissions, in the required order through the mandatory reads:

1. `F\b235-2082185e3ef5-blind\shared-read-list.json`.
2. In that blind folder: `01-snapshot.json`; `02-articles-01.txt`; `02-articles-02.txt`; `02-articles-03.txt`; `02-articles-04.txt`; `02-articles-05.txt`; `03-retained.diff`; `04-declarations.json`; `05-relevant-families-01.xml`; `05-relevant-families-02.xml`; `06-publisher-evidence.json`; `08-article-delta.diff`; `09-revision-bindings.json`.
3. `F\b235-2082185e3ef5-delta-evidence\revision-sources.json` and `r2-r3.diff`.
4. `F\b235-r3-revision-comparison.json`.
5. `F\b235-r3-checks.log`.
6. `F\b235-2082185e3ef5-gates-r3\results.json`, `lint.txt`, `meta_scan.txt`, `quiz_safety.txt`.
7. `F\b235-r3-pairs-summary.txt`.
8. Supplementary full reads afterward: `F\b235-2082185e3ef5-delta-evidence\jmdict-entries.xml`, `F\b235-r3-type-boundary.json`, `F\b235-r3-pool-boundary.json`. I also directly listed the delta-evidence directory to locate the JMdict entry file.

The article bundles supplied all ten new articles in full and all five retained articles as context; I applied the retained-scope restriction when judging them. No optional R3 raw TSV was separately sampled/read in this recheck, and no claim of fresh exhaustive R3 raw selector-row review is made. R2 raw-row coverage remains exactly as stated in the original R2 report; it has not been silently expanded here. External source pages were not freshly fetched: source support here is the supplied publisher clauses, full bundled JMdict entries and prior R2 evidence.

New actionable findings: none. Optional suggestions: only the already-disclosed future editorial reconsideration of overly conservative exclusions; accepted as no change for this batch.