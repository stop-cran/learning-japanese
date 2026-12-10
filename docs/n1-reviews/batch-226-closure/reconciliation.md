# B226 review and reconciliation: 綺・綾

**Review closed; delivery is separate.** Signed R2 `a3d56db525c7bd2747eb52b9c1c073c7b858a2dd` has content version `16dc537d98cf7060`. It shares the public parent `468eb52041cfa4993cc5e3484f0af4cb5d51b4e2` with R1 `1b3cedc5c03d73153f8608a3e15dfb76f86a7c01`. No private recovery commit is a publication parent.

綺 supplies キ in the existing N5 word きれい, written 綺麗; 綾 supplies あや in the new word 綾織り. Neither source-only reading (綺 あや or 綾 リン) became a quiz prompt. The text distinguishes 綾子 (りんず, a satin fabric) from the twill named by 綾織り. Of four direct mappings, three add reciprocal pairs; 麗 ↔ きれい already existed.

## Review scope

The same three reviewers read the shared R1 packet independently and serially, then assessed R2 and the actual R1-to-R2 article diff in their original facets. R2 changed 綺, 綾 and きれい; the other three article blobs were byte-identical. The [execution record](review-execution.json) distinguishes response/usage models, direct reads and image requests. Article-level verdicts and the source report line for each final cell are in [acceptance.json](acceptance.json).

| Article | Extent | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |
|---|---|---|---|---|---|
| `kanji/綺.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/綾.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/綾織り.md` | full new article | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/織.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `kanji/麗.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |
| `words/きれい.md` | changed passages and direct interactions | CLEAN | CLEAN | CLEAN | CLEAN |

| Facet | Actual response model | Initial | Confirmation |
|---|---|---|---|
| correctness | `claude-opus-5.5` | [R1](reports/correctness-initial-1.md) | [R2](reports/correctness-delta-r2-1.md) |
| consistency | `gpt-6.1-sol` | [R1](reports/consistency-initial-1.md) | [R2](reports/consistency-delta-r2-1.md) |
| comprehensibility | `gemini-4-neon` | [R1](reports/comprehensibility-initial-1.md) | [R2](reports/comprehensibility-delta-r2-1.md) |

## Findings and decisions

**kirei-requested-spelling — resolved.** The new lesson taught 綺麗 but the retained きれい typing task accepted the kana headword and rejected both dictionary kanji spellings without a cue. R2 explicitly requests hiragana in the parsed hint and the teaching text, without calling 綺麗 or 奇麗 incorrect Japanese or introducing a duplicate word. In the 21 installed inputs the only R1-to-R2 changes are five hints on きれい; every grade is unchanged. Within R2 the declaration-removal control changes 14 hint rows and no grades. These comparisons answer different questions.

**restricted-n1-reading-pool — resolved.** The R1 signed-candidate harness labelled all five JLPT tags N1; those rows do not establish an N1-only trial. R2 preserves that pool as N1-and-easier and separately uses only the jlpt-n1 tag. Across all 2,136 actual input articles the tag agrees with the declared level. In the 1,145-card N1-only pool both 綺 キ and 綾 あや produced four distinct choices in each of 64 seeds without a protected alternative offered as wrong. The 2,136-card cumulative pool is a separate arm; sparse unavailable prompts are not passes.

**literal-parent-fixture — resolved.** The earlier report labelled its first binary with the B225 local review candidate d07effe9, not the public B226 parent 468eb520. The writer explicitly reconstructed both native inputs from the two literal Git revisions, checked every normalized kanji against that revision's manifest, and compared the full binary bytes. The parent and candidate respectively matched the 2,134-card and 2,136-card earlier fixtures. Rerunning the same Kotlin driver on these inputs reproduced all 426 output rows byte-for-byte, including 18 retained collision arms. This is supplementary writer evidence, not a third reviewer execution; the original report is preserved.

**notes-and-citation — resolved.** The explanations of the 紙/級 distractors on 綺 and the 陵 distractor on 綾 are now in Notes. 綾 explicitly cites JMdict 1929820 for 織り and names Digital Daijisen on the 綸子／綾子 reference. R2 reports no whole-run citation gaps or unnamed new source links. The three remaining substring leads are 言葉 within each spelling of 言葉のあや and 時代 in 織豊時代, not three missing standalone examples.

**duplicate-meaning-pair — resolved.** The second copy of the 綺–綾 exclusion was redundant. With just the declaration on 綺, 21 distinct protected kanji pairs remain. The real selector kept the two apart with either as target, a neutral target, both source orders and 64 seeds per arm. The six corresponding three-option sparse trial rows are byte-identical across R1 and R2.

**rinzu-and-figure-of-speech — resolved.** The リン row now says the satin can be plain or patterned, without restricting it to figured satin. 言葉のあや is explicitly shown alongside 言葉の綾. The order of dictionary spellings is not proof of frequency. No additional frequency claim or change to the word card is needed.

**twill-example-and-synonym — optional.** 職人 is the weaver in this example. The first example and opening explanation identify the diagonal structure; the second shows someone actually making the fabric. The specialist synonym 斜文織り and other dictionary senses are unnecessary to teach this selected meaning.

**ki-gloss-and-substitute — optional.** The article identifies 奇 as the sound element, separates it from the meaning, and records the dictionary spelling 奇麗. A gloss of 奇, a historical note on its use for 綺, or replacing the lexicographic term 'heads' with 'lists' would be editorial refinements, not missing evidence for the selected reading.

**structure-and-retained-weaving-summary — optional.** The 綾 shape mnemonic is expressly not an etymology; no new claim about the right component's historical role was justified. The retained 織 table still separates シキ practice from recognition readings and identifies linked and unlinked examples. Reinstating a broader ショク summary is not required for the new お.り interaction.

## Evidence boundaries

The [literal-parent native replay](evidence/reading/literal-parent-receipt.json), [new restricted-pool binding](evidence/adjudication/restricted-jlpt-pools.json) and [two-revision comparison](evidence/adjudication/revision-comparison.json) address different questions. Do not combine preselection append order, installed order, or the declaration-removal Type control as if they were one experiment.

R1's official-validator results are not a pass of the historical tools. R2 corrected three missing Notes comparisons and a whole-word citation, while four older linter errors and two warnings remain on current phonetic fields/tags and the kana-headword mapping. All 18 warnings from the older quiz-safety check concern excluded meanings not individually named in Notes. See [R2 diagnostic classification](evidence/adjudication/r2-historical-classification.json).

The local archive, packages, 528 tests, 2,347 cumulative reciprocal pairs, and six-page desktop/mobile captures do not certify every possible quiz, physical-device behavior, Android font coverage, or the remaining N1 project. The full limits, including held rows and the exact older 竜 collision, are recorded in [acceptance.json](acceptance.json). Separate signed publication receipts are required before delivery credit.
