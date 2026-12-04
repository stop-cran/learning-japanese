B197 CORRECTNESS REVIEW — CONTINUATION REPORT (supersedes my first report; that report and its receipt remain historical)

## Snapshot
Candidate 76d44067bd16201e0c3f82b95dd9c040790925aa; base 0b071ffdd2aba7170dcf147d99d1d7ecdf17d482; contentVersion ce849ba1b68e069f. This review was read-only: no edits, commits, report files or subagents. I did not use the primary checkout.

## Scope
**Reviewer.** Single agent. Responses were from claude-opus-5.5, per the coordinator's audit; I cannot independently attest to the model records.

**Facets.**
- Linguistic correctness.
- Scoped coverage of the 26 new articles and 15 edited baseline articles: 出, 剤, 喝, 感, 施, 残, 精, 術, 覚, 誤, 造, 金, 鉄, ひどい and めいめい.
- Not certified: comprehensibility, quiz safety, format or validator conformance, and anything else unassigned.

**A. Fresh serial checks in this continuation.** One tool call per response; after each read I confirmed the complete range arrived before choosing the next. Packet directory: ...\b197-packet-76d44067bd16\
1. snapshot.txt, all 9 lines.
2. common-01.txt, full: kanji 酷, 醸, 采, 銘, 鋳 and 鋼.
3. common-02.txt, full: kanji 錠, 錦, 錬 and 錯; words 喝采, 感銘 and 施錠.
4. common-03.txt, full: 残酷, 精錬, 醸し出す, 醸造, 鉄鋼, 鋳る, 鋳造, 鋼, 錠剤 and 錦.
5. common-04.txt, full: 錬金術, 錯覚 and 錯誤.
6. reused-01.txt, full: 出, 剤, 喝, 感, 施 and 残.
7. reused-02.txt, full: 精, 術, 覚, 誤, 造, 金 and 鉄.
8. reused-03.txt, full: ひどい and めいめい.
9. changed-01.txt, full: diffs from 出 through the start of 覚.
10. changed-02.txt, full: diffs from the end of 覚 through めいめい.
11. stroke-evidence-01.txt, full: all 10 kanji.
12. external-01.txt, full: Kanjipedia readings, strokes and formation paraphrases for all 10 kanji; 9 word receipts.
13. source-record-01.txt, full. A first view stopped mid-JSON; a ranged reread (325 to the end) confirmed the file itself ends there and continues in part 02.
14. source-record-02.txt, full.
15. Fresh web retrieval: Kotobank 錯誤 (kotobank.jp/word/錯誤-68690), the 世界大百科事典 and 日本大百科全書 sections, read in full. A request at offset 8000 returned no further content.
16. Fresh web retrieval: Weblio 錯誤, the first 5000 characters, covering the デジタル大辞泉 entry with senses 1 to 3 and the start of the 法律関連用語集 entry.
17. format-01.txt, full.
18. A single grep for headings across content-contract-*.txt, then content-contract-01.txt lines 91 to the end (the kanji card, quiz authoring, curated reading and word article sections). I did not read content-contract-02 to 09: they cover curriculum, scenes, grammar, listening, links and tools, which are not my facet.
19. frozen-01.txt lines 1 to 140, then 141 to 412: all 412 lines.

**B. Earlier evidence from the first pass.** These reads overlapped in parallel, so they were not serial; I keep them as historical evidence only.
- inventory.json and rubric-01.
- families-01 to 06 and primary-01, covering the JMdict families for every new word and the related spellings cited below.
- quiz-readingDispositions-01.
- A grep of the 剣 block in comparison-23.
- Worktree words/錯誤.md.

I did NOT read:
- comparison files beyond the 剣 grep. I have not checked all 214 comparison and context articles.
- quiz-requiredReciprocalPairs-01. The count of 32 pairs is unverified by me.
- The mechanical supplement.
- The individual kanji-*/words-* duplicates.
- The writer's scorecards or other reviews.

## Verdicts
- **Linguistic correctness: NEEDS FIX** because of one minor finding, F1. Nothing else actionable was established within the bounded scope. The claims listed as UNVERIFIED below are not certified.
- **Scoped coverage: CLEAN.** All 26 new articles and all 15 reused articles were read in full. Every one of the 15 baseline diffs is additive: a link, a common-word line, a metadata entry, or 施's セ wording. I found no regressions. 施.md correctly keeps シ as the only practice selection while noting that セ is not limited to almsgiving, which 施錠 せじょう supports (JMdict 1310390).

## Findings

### F1. MINOR (example quality and term-of-art misuse), facet: correctness
**Location.** words/錯誤.md line 17, also reproduced in common-04.

**Claim.** The example is その説明には事実の錯誤がある。, glossed "That explanation contains a factual error."

**Evidence I retrieved in this continuation.**
- Kotobank, 世界大百科事典, 刑法上の錯誤: 「錯誤は事実の錯誤と法律の錯誤に大別される」. Sense (1) gives 事実の錯誤 as 構成要件的錯誤, a mismatch between the actor's perception and what actually happened with respect to the constituent facts of a crime. 日本大百科全書 uses 具体的事実の錯誤 and 抽象的事実の錯誤 the same way.
- So 事実の錯誤 is an established criminal-law term of art ("mistake of fact", as opposed to "mistake of law").
- デジタル大辞泉 gives three senses for 錯誤:
  1. 「まちがうこと。まちがい。誤り」, with the examples 「―を犯す」 and 「試行―」.
  2. 「その人の認識と客観的事実とが一致しないこと」, with the example 「時代―」.
  3. The civil-law (民法) mismatch between inner intention and expression.
- None of the sources I retrieved attests 事実の錯誤 as a general expression for a factual error in an explanation.
- The packet's external-01 and source-record files have no receipt for this example or collocation.

**Assessment.** I cannot establish that the sentence is ungrammatical, or that 事実の錯誤 can never be read non-legally; that absolute claim is not established. What is established:
1. The example uses an unattested model collocation that coincides with a criminal-law term of art. format-01 line 107 requires "natural or attested examples only; do not invent collocations".
2. The gloss "factual error" collides with that legal term, which the card's own line 29 warns about. Line 29 also describes the legal sense only as a mismatch between action and intention, which matches the civil-law and JMdict sense 2, not the criminal-law 事実の錯誤. So the learner meets a legal term in the example while the note points to a different legal sense.
3. In my non-certified judgment, a general factual error in an explanation would more naturally be 事実の誤り or 事実誤認. I have not verified this with a source, so I do not recommend it.

**Learning impact.** Low to moderate. A learner may reuse 事実の錯誤 as a neutral way to say "factual error" and unknowingly invoke legal terminology. Nothing in the text is a factual error in itself.

**Remedy.** Replace the example with a sentence built on a dictionary-attested collocation. Daijisen gives 錯誤を犯す, 試行錯誤 and 時代錯誤.
- Prefer a 錯誤を犯す or 試行錯誤 frame. Only the collocation is verified; the writer should verify the full sentence, for example against a corpus or dictionary example sentence.
- Alternatively, keep 事実の錯誤 but present it explicitly as a legal term with an accurate legal gloss. That conflicts with the card's general-noun teaching goal, so it is less preferred.
- Also align line 29 so it does not describe only the action and intention mismatch, since the criminal-law sense is about perception versus fact.

**Confidence.**
- Medium-high that the example is unattested and collides with a term of art.
- Low on any stronger claim that it is unacceptable.

## Verified by evidence (positive checks, not exhaustive)
**Strokes.** The articles' counts match all three sources: KANJIDIC2 in frozen-01, the KanjiVG path count in stroke-evidence, and the Kanjipedia counts in external-01. 酷 14, 醸 20, 采 8, 銘 14, 鋳 15, and 鋼, 錠, 錦, 錬 and 錯 16 each.

**Radicals** (KANJIDIC2, in frozen-01): 酷 and 醸 酉 164; 采 釆 165; the other seven 金 167. These match the articles. 采's 釆 indexing caveat in the article matches the paraphrase in external-01.

**Frozen readings.** The KANJIDIC2 rows total 22 (酷 2, 醸 2, 采 3, 銘 1, 鋳 5, 鋼 2, 錠 1, 錦 2, 錬 2, 錯 2), consistent with the snapshot claim.
- The 8 recognition-only rows I saw in the first pass, in quiz-readingDispositions, sum to 8: 采 と.る and いろどり, 鋳 イ, シュ and シュウ, 錦 キン, 錬 ね.る, and 錯 シャク.
- 酷's KANJIDIC2 kun reading ひど.い supports the new ひどい.md wording "酷 writes ひど and い is the adjective ending".

**Word and reading pairs, and spelling restrictions** (JMdict families from the first pass; the article statements were reconfirmed serially):
- 残酷: the rare forms 惨酷, 残刻 and 惨刻.
- 精錬: 製錬 grouped with it; the training sense restricted to 精錬 and 精煉; 精練 marked as an incorrect spelling of the metal sense.
- 醸し出す: the variants かもし出す and 醸しだす.
- 鋳る: Ichidan, with 鑄る as the old form.
- 鋼: はがね and こう, with こう restricted to 鋼; the sword sense; 刃金 as a rare form.
- 錠: the tablet sense restricted to 錠.
- 施錠: せじょう.
- 錦: 錦秋 キン.
- 錯覚: さっかく.
- 喝采: 喝さい is search-only.
- 感銘: 肝銘 as a rare form.
- めいめい: 銘々, usually written in kana.
- ひどい: 1602060, usually written in kana.
- 鋼.md links 剣 as (つるぎ), which matches the comparison-23 article.

**Word senses supported by packet receipts.** These are the writer's paraphrases, not my retrieval: 錦 (Daijisen), 錠 (Daijisen and 字通), 精錬 and 製錬, 鋼 (世界大百科事典), 残 sense 3 (cruel, illustrated with 残酷), 喝采's dice origin, 醸造, and 錠剤.

## UNVERIFIED (retained explicitly; not covered by any CLEAN verdict)
- **Origin and phonetic claims.** The kanji articles match the paraphrases in external-01's formationNotes:
  - 酷: 酉 + 告.
  - 醸: 釀 = 酉 + 襄.
  - 采: 爪 + 木.
  - 銘: 金 + 名.
  - 鋳: 鑄 = 金 + 壽.
  - 鋼: 金 + 岡.
  - 錠: 金 + 定, with the ritual-vessel sense.
  - 錦: 帛 + 金, as meaning-and-sound.
  - 錬: 鍊 = 金 + 柬.
  - 錯: 金 + 昔, plating, then mixing.

  These are the writer's paraphrases. I did not retrieve the Kanjipedia pages myself, and external-01 notes that the formation images were not interpreted. They are consistent with general knowledge, but unverified by fresh retrieval.
- **Source-only readings.** The kanji tables give extra readings that external-01 records and source-record lists as readingSafetyAdditions: Kanjipedia's 酷 きびしい, むごい and はなはだしい; 采 すがた and うね; 銘 ミョウ and しるす; 錠 テイ; 錯 ソ, まじる, あやまる and おく; and 字通's 錠 たかつき and なべ. They agree with external-01, but I did not verify them independently.
- **The 喝采 dice etymology** from 日本国語大辞典 rests on the receipt only.
- **Example sentences other than F1.** Each is grammatical and natural by my non-native-certified judgment. Particles and verbs match their notes: 醸し出す が and を; 鋳る で for the material and を for the object; 醸造する transitive versus 発酵する. None is independently attested. No native-speaker certification.
- **The 32 reciprocal pairs** were not checked.

## Optional (not defects)
- **O1. 錯誤.md line 31.** The related entries 2452390, 2849826 and 2849827 look like unrelated ミス homographs (MIS, Miss, myth), which is citation noise. Trim them if they came in by automated ミス lookup.
- **O2. 錯誤.md line 21.** "Both concern an error" glosses over the fact that 錯's base sense is mixing or confusion (external-01: plating, then mixing, then going wrong). Consider "錯 (mixed up, mistaken) and 誤 (error)", as 錯覚.md already does.
- **O3.** If 錠.md romanizes 字通 as "Jitsu", the conventional romanization is Jitsū. This is cosmetic.
- **O4.** 采.md groups 屯 under "gathering", which is loose. This is a comparison-wording nit only.

## Limits
- Bounded, sampled review; no finding quota and no exhaustive or native-speaker certification.
- Comparison and context articles were not checked, apart from the 剣 block.
- The origin, phonetic and source-only reading claims rest on the writer's paraphrased external receipts.
- My fresh web evidence is limited to the Kotobank and Weblio 錯誤 pages listed above.
- The first pass overlapped calls in parallel, as the coordinator's receipt shows: 13 overlapping calls, at most 6 per response, and 10 undelivered snapshot lines. That evidence is historical only; all reconfirmations listed in section A were serial.
- Consequential uncertainty: F1's severity depends on whether the writer accepts "unattested term-of-art collocation" as actionable under format-01 line 107. The strongest claim, that the example is impossible in non-legal use, is not established.