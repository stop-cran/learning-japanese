**Snapshot:** 507bb5a3fc20c5f2ae379fcf68f0558145a42b40, as supplied in the packet. I identified no uncommitted changes. Line numbers refer to the packet files, where the `FILE` header is line 1.

**Scope:** The assigned facet is correctness (readings, allocation, restricted senses, constructions, examples, formation claims) plus scoped coverage. I used Claude Sonnet 5.5 (claude-sonnet-5.5) as the only reviewer. Comprehensibility and consistency/quiz safety were not reviewed. I read:
- snapshot.txt, rubric.txt and format.txt;
- all 25 shared articles;
- all changed-* and reused-* files;
- primary-1 and families-1 to 7 (the pinned JMdict XML);
- external.txt, sources-sources.txt, quiz-readingDispositions, quiz-supportMappings, quiz-curatedProjection and quiz-reusedDistractorChanges;
- labels-1 and labels-2, and b182-word-reading-proof.txt.

**Verdicts** (correctness / scoped coverage; comprehensibility not assigned)
- **Kanji 班, 瑠, 璃, 甲, 疎, 疫, 疾, 痘, 痢, 痴:** CLEAN / CLEAN.
  - 璃's 15 strokes against Kanjipedia's 14 is disclosed in the card, and no cause is invented.
- **Words 下痢, 免疫, 天然痘, 愚痴, 班長, 瑠璃, 甲板, 疎遠, 疫病, 疾患, 疾走, 種痘, 過疎, 音痴:** CLEAN / CLEAN.
  - Each cited sense, reading, part of speech, restriction and allocation matches the pinned JMdict entry.
  - Allocation checks that held: 甲板 かん+ぱん and こう+はん, 疫病 やく+びょう, 班長 and the suffix ぱん, 疾 as と/はや/はし with kana remainders, and しっ- before the next consonant.
- **Word 装甲:** UNVERIFIED (minor, one sentence) / CLEAN. Finding 1.
- **Changed articles** (kanji 下, 免, 天, 患, 愚, 日, 板, 然, 病, 種, 装, 走, 速, 過, 遠, 長, 音; words こぼす, とっくに, 人口, 走る, 速い): CLEAN / CLEAN.
  - The 疾る, 疾い and 疾っくに notes are correct. In 1404975, senses 2 and 3 are restricted to 早い (`stagr`/`stagk`), and 疾い is not restricted.

**Findings**
1. **Minor, correctness (example), confidence low–medium.** `words-装甲.md:21` says "装甲した車両 … means an armored vehicle" with no qualification.
   - JMdict 1402300 sense 1 is "armoring; armor" and transitive, so the relative clause is grammatical.
   - The phrase is an unattested collocation. The lexicalized forms are 装甲車両 and 装甲車, which the packet does not cite.
   - I could not check attestation, because fetching was denied.
   - Remedy: use 装甲車両, or add a qualifier.
2. **Minor, source accuracy, confidence medium.** `words-免疫.md:35` cites "related entries 1175070, 1576550".
   - 1175070 is 疫病神, which 免疫 never mentions.
   - 予防接種 (1543690, in families-5) is discussed in the synonyms section but not cited.
   - Remedy: replace 1175070 with 1543690.
   - This overlaps the unassigned consistency facet.

**Optional**
- 然 card (reused-2, Common words, `天然痘 てんねんとう`): 然 is ネン in this word, but the table has only a ゼン row and says other readings are "preserved in the metadata". A ネン row, or a note, would close the visible allocation gap.
- `words-瑠璃.md:18` "博物館で瑠璃の玉を見た" is translated as a lapis-lazuli bead.
  - The article itself notes older uses meaning glass, and a museum context could suggest that sense. I could not verify this.
  - 瑠璃玉 is the compound I would expect to be attested.
- Related-entry lists omit some discussed items: 水痘 in 天然痘 and ラピスラズリ (2119130) in 瑠璃.
- The 班 card does not mention the suffix ぱん; only the 班長 article does.
- The 板 card does not mention the ぱん form of ハン after ん; only the 甲板 article does.
- 疫病 says "Both えきびょう and やくびょう are dictionary readings." That is true of 1576550. Entry 2736580 also records an archaic えやみ, with 疫病 as a search-only spelling.
- Outside my facet:
  - The 愚 card row contains the process note "The earlier quiz selection remains unchanged."
  - The 病 metadata line repeats "Additional word pair".

**Limits**
- web_fetch was denied (no interactive approval), so I made no independent Kanjipedia or dictionary fetches. Kanjipedia claims rest on the author's external.txt and sources-sources.txt:
  - 璃 at 14 strokes;
  - 疫 ヤク as a standard reading;
  - the 疎 ショ outside-table status;
  - the 瑠璃 Sanskrit origin.
- JMdict was inspected only through the supplied XML. No-match results do not prove nonexistence.
- I did not read the quiz-*, gate-*, probe/port, comparison-*, meaning-*, sources-members/pin/strokeEvidence, manifest, package-check or inventory.json files (inventory hashes are not verified), and quiz safety is not reviewed.
- Kanji 瑠, 璃, 疎, 疾, 痘 and 痴 were checked in an earlier full pass, with no fresh full re-read.
- I cannot make native or device claims.
