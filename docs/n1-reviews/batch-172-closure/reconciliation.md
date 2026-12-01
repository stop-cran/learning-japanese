# B172 review reconciliation

Initial snapshot: `9512eb31aed1494a89c98b225f82e0ad069befb7`, based on
`8c66620eba69b477771927fc1e767409a4526a8e`. Ten new kanji, fifteen new word
articles and fourteen scoped reused articles; 26 required reciprocal pairs.
Publication and whole-set acceptance are separate from this review.

The original reports and execution traces are preserved unchanged under
`reports/`. The actual request, dispatch and response models agree:
Claude Sonnet 5.5 for correctness, GPT-6.2 Sol for consistency/quiz safety,
and Grok 4.7 for comprehensibility. Each also reviewed scoped coverage.
All three received the same identified snapshot, source access and complete
25-article shared sample. Review processes and their tool calls were serial.
Exact full returned-text hashes establish observable read coverage, not
comprehension or fresh dictionary verification.

## Initial findings and author reconciliation

| Report item | Disposition | Evidence and correction |
|---|---|---|
| Grok: 拘's two native readings and spelling restriction are hard to distinguish (moderate) | Resolved | Separate こだわる and かかわる in two bullets. Complete JMdict 1004480 marks senses 1–2 usually kana; 1589880 has no spelling restriction on senses 1–3 and restricts only sense 4 to 拘る. Do not adopt the suggested unsupported frequency claim that written 拘る is usually read こだわる. |
| Grok: 拳's look-alikes have no gloss or concrete shape cue (minor) | Resolved | Add the three meanings and visible top/bottom differences for 挙, 奉 and 奏. These are modern-shape comparisons, not etymology. |
| Grok: 拙 introduces humble use without an example (minor) | Resolved | Remove that unillustrated aside; retain the selected skill/quality teaching and all frozen readings. |
| Grok: 拷's "supposedly impossible コウ" clause is confusing (minor) | Resolved | Remove the clause. The preceding explicit recognition-only コウ and うつ statement remains. |
| Grok: 据's "excluded readings" sentence lacks an identified referent (minor) | Resolved | Remove it. The reading rows still distinguish selected す.える from source-only キョ and す.わる. |
| GPT: generated manifest integration unverified | Resolved within the local-archive scope | Exact committed Git-archive evidence checks every runtime hash and gives all added/modified manifest entries. Remote immutable ZIP and package verification still belong to publication. |
| GPT: possible duplicate displayed すすめる choices for 据える unverified | Resolved; no duplicate-option defect established | Actual Android `ReadingOptions.build` at `7b547e97af1ed611681a2ae58f92f34ddc352f8e`, lines 256–269, routes every option through `used.add(r)` and uses that string as both key and label. Two provider words cannot add the same reading twice. This is native-source inspection, not an Android execution. |

Claude established no correctness defect. Its optional observations are retained:

- The negative こだわる sense is now included while clarifying the two native readings.
- The awkward 拷 "therefore" clause was removed with Grok's overlapping finding.
- にもかかわらず, よりどころ, additional 拠る senses, 据える idioms and 拒's
  additional reading remain optional expansions, not prerequisites for the selected scope.
- 拳骨's "knuckles" translation is supported by the selected dictionary gloss alongside
  "fist"; no contradicted example was established. The formation explanation is
  explicitly interpretive, not a historical claim.
- The fence in 拒む illustrates the entry's blocking sense. Corpus attestation was
  not supplied; neither correctness nor comprehensibility review demonstrated an
  unnatural construction. This remains a limitation, not native-speaker certification.

Grok's optional additions to reused 誘, 問 and 骨 were not required: the new linked
glosses already distinguish kidnapping, torture and the 拳骨 reading.
GPT's optional improvement to the retained static reading audit is outside this
content batch. Its conservative 挑 トウ warning is not suppressed or called a
passing command; the actual modeled slots are full without that reading.

The overlapping 拷 wording observation appears as Claude optional polish and
Grok's finding; those are one underlying issue, not two unique discoveries.
The 拘 gloss observations partly overlap. GPT uniquely raised the two explicit
evidence gaps, and Grok identified the other localized clarity gaps within these
reports. Different facet assignments do not support ranking the models.

## Confirmation and limits

All three original reviewers confirmed
`bafbe30366e0e3dea36b2098f793faa47d9f8a31`, reading the five complete changed
cards, their actual diff and supplemental evidence. Their assigned facets and
scoped coverage are CLEAN; no actionable defect or consequential unresolved
claim remains in this bounded review. No word, metadata reading, selected quiz
key, title, exclusion or support mapping changed.

The retained trace checker initially rejected GPT's manifest coverage because
it required a single full-file return. The original trace is preserved. The
separate exact-range proof verifies successful returns of lines 1–150 and
151–309 against every byte of the immutable 309-line manifest evidence; no lines
were omitted and no reviewer was rerun to manufacture a receipt.

Integration at `81e441ec808a744fd0b273bae709fe031d8d486e` preserves all 49
reviewed runtime blobs and all unrelated upstream blobs except the regenerated
manifest. Forward meaning, word-option and reading-reachability outputs are
byte-identical to the reviewed candidate's outputs. The pre-commit legacy lint
also inspected staged upstream cards because `changed_paths` unions `git status`
into its target set, reporting two additional old omissions on 世 and 路.
After the integration commit its scoped rerun returns the original ten omissions;
both outputs are preserved. No unrelated upstream prose is certified by this review.

Fresh source fetches failed for some reviewers; their reports distinguish the
supplied pinned families and inspected-entry observations from personal fresh
access. Ten reading-row omissions on five reused cards are unchanged at the base.
All 25 new articles pass the retained linter. The full legacy lint and conservative
static reading-options check retain their documented nonzero exits.

Reading reachability covers the specified N1/All, Starter and one-holder pools,
not arbitrary future pools. No native-speaker, phone or Android acceptance is
claimed. The existing rare-glyph compatibility gap in
[stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147)
remains separate; the new articles contain no checked RareHan-range codepoints.
