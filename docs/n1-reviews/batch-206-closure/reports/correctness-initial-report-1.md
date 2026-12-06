B206 blind initial CORRECTNESS review plus separate SCOPED COVERAGE verdict (kanji-accuracy-reviewer remit)

## Snapshot
Head 27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e; base 12d2748770667f2a39a975d090d441b1b11e4733; contentVersion f908699273b0b8a7. Packet b206-packet-27f0c05ca057 and supplement b206-mechanical-27f0c05ca057, both read in place. No working tree, index, HEAD, push or external post was touched. No access was denied.

## Scope
- **Reviewer:** self-reported model label Claude Opus 5.5 (claude-opus-5.5), Anthropic family. Runtime provenance is unverified by me. Single reviewer, strictly serial direct tool calls, no subagents.
- **Complete reads:** snapshot.txt, review-contract-01, rubric-01, format-01, common-01, common-02 (nine new articles), reused-01, changed-01 (three retained deltas), dictionary-index-01, frozen-01, pin-01, scope-01, and every scope-* subfile: readingDispositions, supportMappings, supplementaryMappings, curatedProjection, requiredReciprocalPairs, acceptedBaseline and draftOnly accounting, and catalog-scope. Also support-policy-01, n1-contract-01, all source-* files and source-publisherObservations-01 (S01–S14 plus addendum S15–S17).
- **Dictionary families:** all 89 complete JMdict families in primary-01 and families-01..04. I checked that the 89 ent_seq values match dictionary-index.
- **Not read:** level-policy (grep only), stroke-evidence, article-bindings, content-contract and the inventory/catalog projections other than catalog-scope.
- **Comparison articles read in full (19 of 121):**
  - kanji: 喜, 土, 圭, 夏, 大, 鴻
  - words: 慰める, 文学, 星, 春, 楽しい, 楽しむ, 盛ん, 穏やか, 立派, すばらしい, グランド, 一月, 落ち着く, 見事, 許す, 豪華, 邸宅, 鎮める
  - The rest were enumerated by FILE header only. Not read: kanji 容, 初, 始, 皿, 慰, 鎮, 許, 広, 洪 and words 壮大, 広い. For 容, 壮大 and 広い I relied on the JMdict families and S16 rather than the card text.
- **Mechanical supplement:** snapshot.txt, gate-exit-codes, gate-lint, gate-reading_options lines 18–77, and the carried-ureshii receipt and binding. I did not read the native stdout, word_quiz or render captures.
- **Images:** none viewed. The 字通 glyph evidence is carried only.
- **Fresh vs carried evidence:**
  - Fresh: comparison of article text against the supplied JMdict families and KANJIDIC2 data in the packet.
  - Carried: all Daijisen, 字通 and Nikkoku observations (S01–S17), the native JVM replays and the ureshii proof. No fresh web retrieval was done.

## Verdicts
Correctness and scoped coverage are judged separately. The other facets (format, comprehension, consistency, visual) are unassigned and not judged.

| Article | Correctness | Scoped coverage |
| --- | --- | --- |
| kanji/奎.md | CLEAN | CLEAN |
| kanji/嬉.md | CLEAN | CLEAN |
| kanji/孟.md | CLEAN | CLEAN |
| kanji/宏.md | CLEAN | CLEAN |
| kanji/宥.md | CLEAN | CLEAN |
| words/奎.md | CLEAN | CLEAN |
| words/孟春.md | CLEAN | CLEAN |
| words/宏壮.md | CLEAN | CLEAN |
| words/宥める.md | CLEAN | CLEAN |
| kanji/春.md (delta) | CLEAN | CLEAN |
| kanji/壮.md (delta) | CLEAN | CLEAN |
| words/うれしい.md (delta) | CLEAN | CLEAN |

## Basis

**Frozen-reading dispositions (all 14 checked against KANJIDIC2 and the cited entries).** These are the selected rows; each is allocated correctly as a whole-row reading and matches its JMdict entry and sense:

| Kanji | Reading | Word | JMdict | Notes |
| --- | --- | --- | --- | --- |
| 奎 | ケイ | 奎 けい | 2247960, astronomy | |
| 嬉 | うれ.しい | 嬉しい | 1219510 | ichi1 on spelling and reading |
| 孟 | モウ | 孟春 もうしゅん | 1912300, s1 | |
| 宏 | コウ | 宏壮 こうそう | 1277960 | formal/literary |
| 宥 | なだ.める | 宥める | 1540250 | ichi1, usually kana |

Nine readings are source-only, and each article qualifies them accurately:
- 奎 キ: no word.
- 嬉 キ: 嬉々 1219500 is a taru-adjective, supporting 嬉々として. 嬉 たの.しむ: 楽しむ 1207270 has no 嬉しむ form, so the verb is correctly redirected to 楽しむ.
- 孟 ボウ, ミョウ and かしら.
- 宏 ひろ.い: 宏い is search-only in 1278410, so the redirect to 広い is correct.
- 宥 ユウ: 宥和 1540260, appeasement. 宥 ゆる.す: Daijisen's lenient-treatment sense, with a redirect to 許す.

No source-only row is presented as a model spelling of a modern word.

**Support mappings (five) and supplementary mappings (春 and 壮).**
- The entry and sense numbers match the families.
- Priority tags are reported accurately. 奎, 孟春 and 宏壮 carry no common-word tag; 嬉しい and 宥める carry ichi1.
- The articles qualify the untagged words appropriately: "specialist recognition", "seasonal or historical writing" and "formal or literary". The JMdict formal/literary flag on 宏壮 is surfaced.
- None of the spellings or readings carries an irregular, rare, outdated, ateji or gikun mark.
- Under the support policy, untagged words need a justification reviewed for that row. I could not see the writer's ledger justification (blind). On lexical grounds the choices are defensible: 孟子 is a proper name, 宏い is search-only, and 奎 has no tagged alternative.
- The reuse of kana-headed うれしい is correct. The added allocation "嬉 writes うれ, しい in kana" is accurate.

**Consequential claims verified.**
- **奎:** one of the 28 lunar mansions, with 奎宿 and 斗掻き星 (とかきぼし) as recorded synonyms (2247970). The meanings "locate Moon and Sun" (S17) and "literary fortune" (S01; KANJIDIC2 "god of literature") are supported. The 字通 analysis is 大 plus phonetic 圭.
- **孟:** the 字通 interpretation (子 over 皿, washing a newborn) is properly framed as a historical interpretation. 孟子 もうし is Mencius, person and book (1912280).
- **孟春:** sense 2, the first lunar month, is correctly marked obsolete. "Lunisolar" is if anything more precise than JMdict's gloss. The January caution is consistent with 一月 1162120 s2. 春先 1341110 is cited correctly.
- **宏 and 宏壮:** 広壮 and 宏壮 form one family with the same reading and meaning (1277960; Daijisen 広壮／宏壮, for buildings). The phonetic 厷 is per 字通. The 鴻 "greatness in compounds" note is supported by the 宏謨/鴻謨 and 宏図/鴻図 families and by the existing 鴻 card.
- **宥める:** an ichidan transitive verb taking を, sense 1 "soothe; pacify". Example 1, a crying child, matches Daijisen S11. The lenient-offence sense is attributed to Daijisen (S-observation) and kept out of the taught sense.
- **宥 and 容:** "accepting or forgiving" is supported by S16 (Daijisen 容 s4).
- **Comparisons:**
  - 慰める (1156890) and 鎮める (1594280): the "overlap, not a strict boundary" hedges are accurate.
  - 落ち着く (1589220) is intransitive, so the contrast with transitive 人をなだめる holds.
  - 壮大 (1399430), 立派 (1551790), 広い, 邸宅 (1436820) and 星 (1376310) are all consistent with their existing articles.
- **Retained deltas:** 壮 adds a 宏壮 row and common word plus metadata id 1277960. 春 adds 孟春 to its シュン row, its common words and a Metadata line. うれしい adds the allocation and senses 1–2 plus a Daijisen link. None of the changes conflicts with the retained teaching; the "in 壮大 the impression is grandeur" note stays compatible.

**Mechanical observation (raw failures preserved, not erased).**
- reading_options exits 1 with one problem. It is the 嬉 うれ.しい prompt, where うつくしい, offered by 美, is a tier-4 fallback that could be drawn. うつくしい is on the tool's --extra list for 嬉.
- The carried production-selector proof reports 0/64 draws of うつくしい in every installed pool (jlpt-n1, all, starter+嬉+美), because the curated 女, 子 and 母 donor triples fill all wrong slots. Removing one preferred slot exposes it at 21/128.
- On that carried evidence I do not count this as a correctness defect in the cards. It remains a structural dependence on the donor triples, noted under Limits.
- Legacy lint exit 1 (unknown `phonetic` key and tag prefixes) is a format/contract matter outside this facet. The tags phonetic-compound and compound (孟) agree with the cited 字通 analyses.

## Findings
None at NEEDS FIX severity. No actionable correctness defect was established within the reviewed scope.

## Optional
1. **kanji/孟.md:44.** You could add that 子 in 孟子 is an honorific ("Master"), not "child". This would reinforce the "do not translate literally" instruction (S14). Low impact.
2. **words/孟春.md:17–18.** Both examples are metalinguistic ("in the text", "looked up in a dictionary"). They are safe but teach little usage. A short attested seasonal or letter phrase from a dictionary, if one can be cited, would be more useful. Optional; not a correctness issue.
3. **words/宥める.md:29.** JMdict 1594280 s2 for 鎮める itself includes "appease (someone's anger), pacify". The current "not only soothe a particular person" wording is accurate. If more precision is wanted, say the two overlap for anger and that 鎮める extends to crowds, disturbances and pain.
4. **Source record S17 (carried observation, not an article).** The recorded URL appears to encode 二十宿 without 八. The articles' kotobank URL correctly encodes 二十八宿-591810. This is record hygiene only.

## Limits
- No fresh web or dictionary retrieval. Daijisen, 字通 and Nikkoku claims rest on the carried S01–S17 observations; 字通 glyph images were not viewed.
- I did not read 102 of the 121 comparison articles, nor level-policy, stroke-evidence, article-bindings or content-contract in full. Comparison coverage is the 19 articles listed above.
- I did not read the native replay stdout, the word_quiz gates or the render captures. Quiz distractor safety beyond the 嬉 reading_options item is unjudged.
- 嬉 うつくしい: I did not independently verify whether うつくしい is an attested reading or meaning of 嬉. The safety conclusion rests on the carried 0/64 installed-pool proof. Any future change to the 女, 子 and 母 donor triples, or a sparse or free-form pool, would need re-checking.
- The untagged-word justifications in the writer's ledger were not visible to me (blind), so I assessed lexical defensibility only.
- The three-family review requirement is a reviewer-process rule that the writer must satisfy. This report counts as one family (Anthropic, self-reported).
- I did not check frequency claims; dictionary priority is not treated as frequency.
- CLEAN means no actionable defect within the reviewed scope; it is not exhaustive certification.
