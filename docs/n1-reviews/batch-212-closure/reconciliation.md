# B212: 晋 and 智

Review target: `52d1624e4858c88ea178d152c244aebbf5fef80d`, on the B211 public checkpoint `55bedc330a7a29e254e796ed8a055145e7449ea9`. The runtime manifest identifies version `6fde336e0bbc98cb`. A review target is not a delivery receipt.

## What changed after the first readings

- **A real use of 叡智.** The first version explained the spelling but gave an actual context only for 叡知. The [University of the Ryukyus](https://www.u-ryukyu.ac.jp/aboutus/president_room/%E5%AD%A6%E9%95%B7%E7%B4%B9%E4%BB%8B/) uses 叡知 in its slogan. [Sophia University](https://www.sophia.ac.jp/jpn/aboutsophia/) writes 叡智 in its account of wisdom gained through study. This supplies a reason to recognize 智; it does not rank the spellings. JMdict 1588680 supplies the reading えいち and shared sense. Neither 叡 spelling has written priority. The tags on 英知 and on the reading are separate facts.
- **Keep the word identity and the question distinct.** The existing article teaches the alternate 叡智 and links 智 back. Its primary spelling is still 叡知, with constituents 叡 and 知. Typing 叡智 is not an answer to a prompt that explicitly asks for 叡 and 知. We did not duplicate the article, add 智 to the primary spelling or erase the real reading tags. The remaining limitation is that 智 is encountered in the article's prose, not as the word quiz's target spelling.
- **What 智 is read here.** The note names KANJIDIC2 rather than calling it a “frozen character entry.” It separates Kanjipedia's supplementary readings ちえ and さとい from the ち in 叡智. The pair 叡智/叡知 illustrates a possible replacement; 知る shows why it is not an unrestricted two-way rule.
- **Reading and frequency on 西.** 西日本 (にしにほん) belongs on the にし row, not under サイ. The new note contrasts セイ in 西洋 with サイ in 関西 and its voiced form in 東西. The link to the new historical word 西晋 stays on the セイ row without presenting a dynasty name as core N5 vocabulary.
- **Citations.** The cards identify standalone 晋 and the comparison words by headed entry. R3 had the right associations, but the historical extractor did not recognize their formatting. R4 uses `word (entry N)` throughout: five references on 晋, two on 智 and eleven on 西. All 18 correspond to the same words and numbers as on R3. No quiz header changed from R1.
- **Format diagnostics.** The historical batch linter still exits 1 with three errors and twelve warnings. It prescribes `structure-unclassified` for every pending row and rejects the optional `phonetic` key. The [current format](../../../docs/content-format.md#kanji-card) and canonical validator allow a sourced `phonetic-compound` and an optional phonetic component; Kanjipedia supports the analyses, and 智 qualifies 知 as the modern form. Both reviewing facets withdrew their interpretation of those three diagnostics as blockers. The linter and its nonzero log were not modified to obtain closure. Separate metadata-scan gaps concern unchanged 知 and substring matches; they are not missing citations on the new cards.

## Acceptance and evidence

The final verdicts are **CLEAN** for correctness (`claude-opus-5.5`), consistency/quiz safety (`gpt-6.2-sol`), comprehensibility (`gemini-4-neon`) and scoped coverage in each assignment. This is a bounded editorial judgment, not exhaustive correctness.

| Article | Scope | Basis for the final verdict |
|---|---|---|
| 晋 | Full | Separates “go forward” from the dynasty name. 西晋 supports シン; the source-only 晋む points to everyday 進む. |
| 智 | Full | Identifies the sound ち in a real 叡智 spelling, explains the different sources, and qualifies the relationship to 知. |
| 西晋 | Full | The original article, examples and quiz are byte-identical to R1. The museum and timeline examples distinguish historical period from location. |
| 西 | Changed passages and direct interactions | The corrected 西日本 row, voiced example and 西晋 reciprocal link do not change the quiz declarations. |
| 叡知 | Changed passages and direct interactions | The two university uses teach two spellings of the same word. The displayed typing cue still singles out 叡知. |

The original comprehension reviewer confirmed the learner-jargon fix, re-read all five final articles and inspected nine final desktop/mobile images for the four changed articles. The unchanged 西晋 images and two unchanged mobile table crops were carried from R1, not counted as fresh. The reviewer suggested optionally naming Ryukyus again in the later phrase “the university's slogan.” Only Ryukyus is identified as the source of a slogan; Sophia's example is described as prose. This is useful polish, not an ambiguity requiring another content change.

The initial blind reviews share `bac2bbe339968548cf51a8fd91299f343bec41f3` and the same five-article sample. No R2 check was used as final confirmation. The correctness reviewer examined the substantive R3 changes and compared each of the 18 R4 citation bindings; the consistency reviewer examined the full R1-to-R4 change and candidate-bound quiz outputs. See [original reports and their hashes](acceptance.json), [actual response and usage models and returned read extents](review-execution.json), [R1-to-R4 diff](evidence/revision/02-since-prior.diff) and [exact-base mechanical audit](evidence/checks/gate-audit.txt). Matching bytes and read extents do not certify comprehension.

The tested しん and ち are the two offered readings. すす.む is documented for recognition, not offered. Ten direct kanji Meaning pairs were exercised in 3,840 sparse and 1,536 full selections; the kanji Reading witness made 384 draws. The new word's Meaning and Reading witnesses made 2,560 and 320 selections respectively. Type parsed 5,841 installed words and exercised 14 cases each with and without the selected cues. These are bounded JVM results, not every possible pool, Android UI, scheduling, physical-device or font acceptance. A hypothetical smaller pool can collide with name-reading じ on 智; it was not drawable in the sampled shipped/Starter cases.

Only 晋 and 智 are in the batch. 晨朝 was withheld after an attested second reading appeared as an incorrect choice. The separate probe for 晋山 concerned a reading verified for the ceremony name but not conclusively for bare 晋山. Neither withdrawn word ships. No claim is made for unsolved name-use characters, native-device behavior, or delivery before its separate receipt.
