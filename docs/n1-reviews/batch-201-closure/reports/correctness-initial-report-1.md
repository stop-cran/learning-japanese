B201 BLIND CORRECTNESS REVIEW — facets: linguistic correctness + scoped coverage (assessed separately)

## Snapshot
Signed local unpublished 39c357fdff8467546d66eb18c2460b8c25e2408a; base 20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3; content version 41929426ecf19223. Read in place from the frozen common packet b201-packet-39c357fdff84 only. I did not use the mutable checkout. Runtime model: Claude Opus 5.5 (claude-opus-5.5).

## Scope
- **Read in full:** snapshot.txt, inventory.json, rubric-01, format-01, content-contract-01, common-01/02 (all 13 new articles), reused-01/02 (all 10 retained articles), changed-01 (the complete diff), primary-01/02, families-01..04 and external-01/02. I also checked line numbers in kanji-騰.md, words-沸騰.md and kanji-魂.md.
- **Not read:** content-contract-02..09 (format and quiz material outside my facets), source-record-*, frozen-*, stroke-evidence-*, pin-*, the mechanical supplement, and the 113 comparison articles. I did not need comparisons to decide anything.
- **Metadata:** I checked strokes, radicals and radical numbers against the pinned/Kanjipedia evidence. All match: 騰 20/馬187, 髄 19/骨188, 魂 14/鬼194, 麗 19/鹿198, 麻 11/麻200.
- **Not reviewed:** consistency/quiz-safety (including distractors, quiz_exclusions and quiz reading eligibility) and visual comprehensibility.

## Verdicts
Correctness / scoped coverage:
- **kanji/騰.md:** NEEDS FIX (Minor, F1) / CLEAN
- **words/上がる.md (retained):** CLEAN, with the F1 cross-reference noted / CLEAN
- **words/沸騰.md:** UNVERIFIED (F2) / CLEAN; one optional point, O2
- **kanji 髄, 魂, 麗, 麻:** CLEAN / CLEAN
- **words 高騰, 骨髄, 真髄, 魂, 霊魂, 麻, 麻酔:** CLEAN / CLEAN
- **Retained kanji/上, 沸, 真, 酔, 霊, 骨, 高 and words/きれい, 御霊:** CLEAN / CLEAN. The bounded edits (link additions, metadata lines, "麗 supplies レイ", the 御魂 clause) are accurate against the pinned entries 1591900, 1694870 and 2860283.

## Findings
**F1 — Minor, linguistic, NEEDS FIX — kanji/騰.md line 50 (Notes), with a related point at line 38 (のぼ.る row)**
- **Claim:** The note says "The source preserves あが.る, but the verified writing 騰がる uses 騰 for あ … Do not generate a spelling just by removing the metadata dot." This presents KANJIDIC2's あが.る boundary as unattested.
- **Contrary evidence:** Pinned JMdict 1352290 (上がる), sense 6 "to increase; to be raised (e.g. of a salary)", has s_inf "occ. as 騰る in ref. to money" (primary-01.txt line 132). So 騰る read あがる is attested, with 騰 covering あが, exactly as the あが.る boundary marks. Both 騰がる (rK, unrestricted) and 騰る (あがる, money context) exist.
- **Line 38:** This row presents 騰る only as のぼる. A learner who meets 騰る in a money context would have no cue that it reads あがる.
- **Learning impact:** Low. These are recognition-only rare forms. However, the card teaches a false rule ("the dot boundary is not a real spelling") and leaves 騰る ambiguous.
- **Remedy:** Rewrite line 50 to say that both 騰がる (rare) and 騰る (あがる, occasionally used for money/salary rises, per JMdict 1352290 sense 6) occur. Optionally add to row 37 or 38 that 騰る can also read あがる in money contexts. No quiz change is implied.
- **Confidence:** High on the evidence. The wording of the remedy is up to the writer.

**F2 — UNVERIFIED (possible Minor), linguistic — words/沸騰.md line 30 (Distinctive meaning)**
- **Claim:** The example 株価が沸騰する (かぶかがふっとうする) means "share prices soar".
- **What the evidence supports:** JMdict 1501720 sense 3 (soaring of prices) and the Kotobank observation ("soaring share prices") support the sense.
- **What it does not support:** No supplied evidence attests this exact predicate collocation. In my judgment, prices with 沸騰 more typically appear as noun-modifying or headline uses, for example 株価沸騰 or 人気沸騰, while 株価が高騰する is the default verbal collocation. The Kotobank 沸騰 inspection read only lines 1–38 of 116.
- **Learning impact:** If the phrasing is unnatural, learners would produce a marked collocation.
- **Remedy:** Verify against the full Kotobank or a corpus. Otherwise, consider 株価の沸騰, or a more secure example of the excitement sense, such as 議論が沸騰する.
- **Confidence:** Medium-low that it is a defect; this is not native-speaker validated.

## Optional
- **O1 — kanji/騰.md line 44:** "Common words" lists 騰がる, which is marked rare/recognition-only. Consider moving it to the Readings or Notes section so the heading stays accurate. This is a judgment about the heading, not a frequency claim.
- **O2 — words/沸騰.md line 16:** The heated-excitement/debate sense is stated but has no example (for example 議論が沸騰する). This is a scoped-coverage nicety only.
- **O3 — kanji/魂.md lines 37/49:** The only example for たま is the alternate spelling 御魂. 魂消る (たまげる) could be a more vivid recognition example, but I did not verify it against the pinned families, so it is only a suggestion. Whether たま (line 14) belongs in the quiz is a quiz-safety facet question, not reviewed here.

## Limits
- Dictionary and Kanjipedia/Kotobank content is supplied packet evidence; I did no fresh external retrieval.
- Kotobank inspections are partial, as recorded per entry.
- No native-speaker, Android, device or font acceptance.
- The disclosed lint result (13 errors/33 warnings, with baseline qualifications) and the mechanical proofs were not used as linguistic approval.
- I did not read any author decision records, peer reviews or other B201 review children.
- Available for bounded same-task confirmation if F1 or F2 is corrected.