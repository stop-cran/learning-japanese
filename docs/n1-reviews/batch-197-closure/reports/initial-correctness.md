B197 CORRECTNESS FACET REVIEW — COMPLETE REPORT

## Snapshot
Candidate 76d44067bd16201e0c3f82b95dd9c040790925aa; base 0b071ffdd2aba7170dcf147d99d1d7ecdf17d482; contentVersion ce849ba1b68e069f. Local and unpublished. Read-only review; no edits, commits, files or helpers.

## Scope
Reviewer: a GitHub Copilot agent in a separate review chat. Self-reported model: Claude Opus 5.5 (claude-opus-5.5). I have no independent view of the actual response-model record; please audit it.
Facets: linguistic correctness, plus scoped coverage of the 26 new and 15 edited articles.

Files read completely, from packet b197-packet-76d44067bd16:
- snapshot.txt, inventory.json, rubric-01
- common-01 to 04 (all 26 new articles)
- reused-01 to 03 (all 15 edited articles)
- changed-01 to 02 (baseline diffs)
- families-01 to 06
- primary-01
- quiz-readingDispositions-01

Targeted reads:
- comparison-23, words/剣.md block (via grep)
- worktree words/錯誤.md, all lines

NOT read:
- format-01
- content-contract-01 to 09
- frozen-01
- source-record-01 to 02
- external-01
- stroke-evidence-01
- quiz-requiredReciprocalPairs and the other quiz-* files
- comparison-01 to 32, except the 剣 block
- the mechanical supplement

## Verdicts
- **Linguistic correctness: NEEDS FIX** (one moderate finding, F1).
- **Scoped coverage of the 26 new and 15 edited articles: CLEAN** for the claims I could check against the evidence I read. Stroke counts, radicals and origin claims are **UNVERIFIED** because I did not read stroke-evidence or the source records.
- Not assigned and not certified: comprehensibility, quiz safety, format and contract compliance, and the 32 reciprocal pairs.

## Findings

### F1 — Moderate — correctness
**Where:** words/錯誤.md:17, together with :29.

**Claim and impact:** The only example is その説明には事実の錯誤がある, glossed "That explanation contains a factual error."
- 事実の錯誤 is a fixed criminal-law term of art, "mistake of fact", contrasted with 法律の錯誤. It does not mean a factual error in an explanation.
- In ordinary formal prose, a writer would say 事実誤認, 事実の誤り, or simply 誤りがある.
- So the card's only example teaches the legal collocation with a non-legal meaning. That contradicts the card's own caveat at :29 that an ordinary factual-error example does not establish a legal conclusion.
- Learners who reuse 事実の錯誤 will produce a marked or misleading phrase.

**Remedy:** Replace the example with an unambiguous non-legal use. Options:
- 計算に錯誤があった (there was an error in the calculation)
- 記載に錯誤がある
- a 試行錯誤 sentence

Optionally, mention 時代錯誤 (anachronism), a very common compound.

**Evidence:**
- JMdict 1298420 (families-05): sense 1 is mistake / error / discrepancy; sense 2, field law, is "discrepancy between one's actions and intentions".
- The criminal-law usage of 事実の錯誤 vs 法律の錯誤 is from my general knowledge. I did not retrieve it fresh from the web in this review.

**Confidence:** Medium-high that the collocation is marked or misleading in ordinary use. Medium that a native editor would flag it.

## Verified without defect
Checked against the read JMdict families:
- **酷:** 酷い ひどい (1602060, ichi1, usually kana). 酷い also appears as a むごい spelling (1303270). 酷しい is a rare form of 厳しい (1262530).
- **残酷:** 惨酷, 残刻 and 惨刻 are all rare forms.
- **醸し出す:** variants かもし出す and 醸しだす. 醸す covers both the brewing and the causing senses. 作る includes "brew (alcohol)" and the 造る spelling.
- **采:**
  - 喝さい is search-only.
  - The 彩り family does not list 采.
  - 采 is a rare form in 賽 さい (dice), which is consistent with the dice etymology note.
  - 采 さい is an abbreviation of 采配.
- **感銘:** 肝銘 is a rare form. 銘名 is an irregular spelling of 命名, and 銘々 is めいめい (relevant to the retained めいめい article).
- **鋳る:** v1 (Ichidan); 鑄る is an outdated form.
- **鋼:** はがね / こう, with こう restricted to 鋼. Sense 2 is sword steel / sword. 刃金 is a rare form.
- **錠:** 錠 じょう has a lock sense; the tablet sense is restricted to 錠. 鍵 has a lock sense (sense 2). 施錠 is せじょう (v-trans and v-intrans).
- **錦秋:** carries no priority tag.
- **錬る:** 2841479 means temper steel, and 錬る is a rare form inside 練る.
- **精錬:** 製錬 is grouped with it. The training sense is restricted to 精錬 and 精煉. 精練 sense 3 is marked as an incorrect kanji for 精錬 and 製錬.
- **錯る:** a rare form of 擦る こする.
- **錯誤 vs 錯覚:** さくご has no っ, while 錯覚 is さっかく. That is correct.
- **鋼 article link:** it labels 剣 as つるぎ, which matches the headword reading of words/剣.md (comparison-23).
- **Frozen reading rows:** quiz-readingDispositions has exactly 22 rows, 14 selected and 8 sourceOnly. The 8 are 采 と.る and いろどり; 鋳 イ, シュ and シュウ; 錦 キン; 錬 ね.る; 錯 シャク. This matches the claim.
- **Reused and edited articles:** no regressions found in the 15. The 施 edit (セ not limited to almsgiving; シ kept for practice) is accurate. The others are link and metadata additions. ひどい and めいめい keep their IDs, levels and headers.

## Optional (not defects)
- **words/錯誤.md:31** lists 2452390 (MIS), 2849826 (Miss) and 2849827 (myth) as related entries. These are homographs of ミス, not the "mistake" ミス, so they are citation noise.
- **words/錯誤.md:21** says 錯 and 誤 "both concern an error". 錯's core sense is "mix up / be confused". A more precise wording would be: 錯 = confused or crossed, 誤 = mistaken.
- **錠 note:** 字通 is romanized "Jitsu"; the conventional form is Jitsū.
- **采 article:** grouping 屯 under "gathering" is loose but not wrong.

## Limits
- I issued several view calls in parallel, against the strict-serial instruction. All of them were reads only.
- No fresh web retrieval. The F1 legal-term evidence comes from my own knowledge.
- Stroke counts, radicals and phonetic or origin claims (for example 錦's 金 meaning-and-sound account and the 喝采 attribution to 日本国語大辞典) are not checked against stroke-evidence or the source records.
- The content contract and format files were not read, so contract compliance is not assessed.
- Only the 剣 comparison was checked. The 32 reciprocal pairs and the 8 baseline-comparison claims beyond the JMdict families are unverified.
- This is not native-speaker certification. The finding count is not exhaustive.