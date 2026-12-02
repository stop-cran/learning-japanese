# Correctness review: snapshot f06d8352310f72560222583d65a901f83af8e2b9

## Snapshot
Reviewed against the supplied snapshot only. Line numbers are as displayed in the packet files.

## Scope
- **Facet:** correctness only (readings, allocation, restricted senses, constructions, examples, formation claims, scoped coverage).
- **Not reviewed:** quiz safety and comprehensibility.
- **Read:** snapshot, rubric, format, all 10 kanji cards, all 17 word articles, changed-1/2, reused-1/2/3, primary-1, families-1..9, sources-sources/members, external, quiz-readingDispositions and b184-word-reading-proof.
- **Not read:** inventory.json (so file hashes are unchecked), and the comparison, labels and gate files.

## Verdicts
**Kanji**
- 硫, 礁, 祉, 祥, 租, 秩, 称, 禍: UNVERIFIED (F5 only). Everything else matches JMdict/KANJIDIC.
- 禅: NEEDS FIX (F4), plus F5.
- 碑: UNVERIFIED (F2).

**Words**
- CLEAN: 不祥事, 名称, 座礁, 座禅, 戦禍, 暗礁, 発祥, 硫酸, 硫黄, 禅, 福祉, 秩序, 称賛, 記念碑.
- NEEDS FIX: 租税 (F1), 禍根 (F3).
- UNVERIFIED: 碑 (F2).

**Changed articles (17):** 不, 事, 名, 序, 座, 念, 戦, 暗, 根, 発, 福, 税, 記, 賛, 酸, 黄, ほめる are all CLEAN. The 称める paragraph in ほめる and the 硫黄 row in 黄 are correctly hedged. The reused files showed no correctness defect.

**Scoped coverage:** complete. Each of the ten kanji has at least one linked word article, and the entry IDs match primary-1.

**Checks that passed**
- Readings: 硫黄 いおう/ゆおう, 福祉 ふくち, 発祥 はっしょう and 禅譲 ぜんじょう match JMdict.
- Senses: 発祥 correctly picks sense 1 and leaves out archaic senses 2–3. 座禅 is a noun, not automatically a suru-verb.
- Separate families: 称える たたえる (1351230) and となえる (1351240) are distinct from 唱える (1347490). 称める is tagged rare.

## Findings

**Unresolved**

- **F2: 碑 examples read bare 碑 as いしぶみ. Medium, moderate confidence.**
  - Where: `words/碑.md` lines 18–19 give furigana いしぶみ for a bare 碑 in neutral sentences. Line 33 acknowledges ひ, and `kanji/碑.md` line 13 sets `quizKunyomi: [いしぶみ]`.
  - Evidence: JMdict 1702990 lists いしぶみ first, and ひ is restricted to the 碑 spelling. So both readings are valid. The packet has no collocation or frequency evidence. In ordinary modern text I would expect a standalone 碑 to be ひ, with いしぶみ literary. This is not confirmed; external.txt only records the Kanjipedia heading.
  - Impact: learners may take いしぶみ as the neutral reading. Format rule 4 requires natural examples and says dictionary inclusion does not show commonness.
  - Remedy: label いしぶみ as literary or uncommon and name ひ as the usual reading of a bare 碑, or switch the examples to 石碑/記念碑, or add attestation.

- **F5: source-only claims I could not fetch. Low.**
  - Learner-facing lines: 硫.md:43 (ル), 礁.md:43 (かくれいわ), 租.md:42 (みつぎ, ちんがり), 秩.md:42 (ついで, ふち), 祉.md:42 (さいわい), 禍.md:44 (まが), 祥.md:33 (祥い), 禅.md:35 (禅る).
  - Historical glosses: 禅.md:34, 祥.md:35–36, 称.md:35–38 (Jitsu).
  - Evidence: these rest on the author's Kanjipedia/Jitsu inspections recorded in external.txt. Only 禍's まが has independent JMdict support (2261020, archaic), and that supports the word family, not the Kanjipedia claim. KANJIDIC supports the kana of 祥 and 称 only.
  - Impact: low, because the rows are hedged, source-only and not quizzed.
  - Remedy: confirm with network access.

**Demonstrated defects**

- **F1: unsupported 課税 claim. Low–medium, moderate–high confidence.**
  - Where: `words/租税.md` line 29 says 課税 "can also refer to the tax imposed".
  - Evidence: JMdict 1195790 glosses only "taxation" (n, vs, vi). The 税 card says "taxation; imposing tax".
  - Remedy: delete the clause or cite support.

- **F3: 禍根 translation drops "trouble". Low, moderate confidence.**
  - Where: `words/禍根.md` line 19 translates 争いの禍根を断つ as "eliminate the root of the conflict". That reads 禍根 as the cause of the conflict.
  - Contradiction: the article's own definition (lines 16 and 21) is a source of trouble.
  - Remedy: use something like "cut off the source of further trouble from the dispute".

- **F4: wrong direction word. Low.** `kanji/禅.md` line 45 says "The historical しずか gloss below". The gloss is in the Readings table above (line 34). Change "below" to "above".

## Optional
- **O1:** `words/福祉.md` line 33 (and 祉.md:42) says 福祉 also has the reading ふくち. JMdict 1501060 supports this, but the packet's own Daijisen entry omits it and no frequency evidence is given. "Without declaring the alternative incorrect" may suggest the two readings are equal. Add "rare" only if verified.
- **O2:** `words/座礁.md` line 25 says the word "also covers grounding on a shoal". JMdict glosses don't say this, though example line 18 (浅瀬) supports it. I recall Daijisen listing 浅瀬 but did not verify this.
- **O3:** 発祥's "beginning" gloss isn't in JMdict, which gives only "origin". It is harmless.
- **O4:** `kanji/禍.md` line 44 mentions 曲 (きょく), which may confuse learners. This is outside my facet.
- **O5:** Some changed metadata lines repeat "Additional word pair:" (不, 念, 戦, 根, 税). This is cosmetic.

## Limits
- All web fetches (Kanjipedia, kotobank, weblio) were denied, so external sources are unchecked.
- JMdict evidence comes only from the supplied files.
- No native-speaker or device verification, and no check of links to articles outside the packet (e.g. 詳.md, 課税.md).
- CLEAN means no defect found within these limits, not exhaustive correctness.
