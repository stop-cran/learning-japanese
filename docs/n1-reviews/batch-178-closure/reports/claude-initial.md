# Review report: correctness and scoped coverage

**Snapshot:** bede5541a12b65bc63977b382b0395fb8dbcce37 (base 2064c75d27ec605f6e35f3abaa39ecab49008f7d). Review was read-only and I made no edits.

## Scope
- **Facet:** correctness (readings, allocation, restricted senses, grammar, examples, formation claims) plus scoped coverage. Comprehensibility and consistency/quiz safety were not assigned.
- **Articles read in full:**
  - 10 kanji cards: 泌 泰 洞 津 洪 浄 浜 浦 浪 浸
  - 11 word articles: 分泌 安泰 津波 洪水 浄化 浜 浦 浪費 浸す 浸る 空洞
- **Evidence read:**
  - snapshot, rubric, format
  - changed.txt, reused-1 and reused-2
  - primary-1, families-1 to 6, external-1, external-exception-1
  - sources-1 and 2, comparison-1 to 3
  - word-reading-targets, word-reading-proof
  - labels-1 (partial)
  - quiz-1, but only the reading-disposition section, as correctness cross-check
  - reverse-reading-1, skimmed and not assessed
- **Quiz safety:** I did not assess it. I did not read quiz-2, labels-2, gate-*, manifest-*, meaning-*, the reading-option ports, the native builders or inventory.json.

## Verdicts

Comprehensibility and consistency/quiz safety are **not assigned** for every article below.

| Article | Correctness | Scoped coverage |
|---|---|---|
| kanji/洞 | **NEEDS FIX** (F1) | CLEAN |
| kanji/浜 | **NEEDS FIX** (F4, minor) | CLEAN |
| kanji/泌, 泰, 津, 洪, 浄, 浪, 浸 | CLEAN | CLEAN |
| words/浦 | **NEEDS FIX** (F2) | CLEAN |
| words/浜 | **NEEDS FIX** (F3, F6, minor) | CLEAN |
| words/洪水 | CLEAN, with a citation-scope nit (F6) | CLEAN |
| words/浸る | CLEAN, with a naturalness note (F5) | CLEAN |
| words/分泌, 安泰, 津波, 浄化, 浪費, 浸す, 空洞 | CLEAN | CLEAN |
| 9 reused articles | CLEAN | CLEAN |

- **words/分泌:** ぶんぴつ and ぶんぴ are correct (JMdict 1583810), as are 泌尿器 ひにょうき and ひつにょうき (1602070).
- **words/安泰:** the na-adjective/noun grammar and the 願う を usage are correct. There is an optional も nit (see Optional).
- **words/津波:** the 津波 allocation matches JMdict 1432220.
- **words/浄化:** senses 1 and 2 are taught correctly.
- **words/浸す:** the godan-su transitive grammar and the rare 漬す spelling are correct (1362560).
- **words/空洞:** the に-location and になっている constructions are correct (1245930).
- **Reused articles:** the diffs in changed.txt, reused-1 and reused-2 are link and metadata additions only, with no content errors.
- **Other checks that passed:**
  - Stroke counts match sources-2.
  - Kanji metadata matches the frozen KANJIDIC2 in sources-1.
  - The rendaku and handakuten notes (こうずい, ぶんぴつ) are correct.
  - 洪 Hungary (2842507) and 泰 Thailand (2005380) are correct.
  - 浪漫 is correctly marked ateji (1147940).
  - 興味津々 (1591690) is correct.
  - 曲浦 きょくほ is correct (1870480).

## Findings

**F1. Likely defect, moderate, medium confidence — correctness, kanji/洞.md, Readings table, ほら row**
- **Claim:** the example is "木の洞 (きのほら), a hollow in a tree".
- **Impact:** a learner will memorise ほら for a tree hollow. The conventional reading is きのうろ.
  - The tree-hollow sense belongs to JMdict 2036320 (洞/空/虚 うろ: "hollow; cavity; hole").
  - JMdict 1453850 (洞 ほら) glosses "hollow; cavity; hole; cave" and shows no 木の洞 collocation.
  - quiz-1 `readingDispositions` cites 1453850, 2036320 and 1453890 for this single ほら example, so the うろ entry is being used as support for a ほら claim.
  - The card's own Notes line treats うろ as a separate "further recognized hollow reading".
- **Remedy:** move 木の洞 to the うろ note as きのうろ, or give ほら a cave example such as ほら穴 (JMdict 1453870).
- **Confidence:** medium. I could not open Daijisen or Weblio to confirm the collocation (see Limits).

**F2. Demonstrated defect, minor to moderate — correctness, words/浦.md, Meaning, example 2**
- **Claim:** 浦の景色を絵に描きました, "I painted the coastal scenery". The article says it "uses the broader coastal meaning".
- **Impact:** nothing in the sentence forces sense 2 (seashore/beach, JMdict 1172540). It reads equally as the inlet sense, so it does not demonstrate the claimed allocation.
- **Related:** both examples are invented, near-literary collocations for a word now used mainly in place names and set phrases. The article should say so.
- **Remedy:** use an attested sense-2 expression, such as 浦風 or 津々浦々 from the families files. Alternatively reword the contrast claim and qualify the examples.

**F3. Demonstrated defect, minor — correctness, words/浜.md, Synonyms and antonyms, 浦 sentence**
- **Passage:** "浦 can name an inlet and also a shore or beach, so it is not restricted to the water while 浜 is restricted to sand."
- **Impact:** this asserts that 浜 is sand-only. That contradicts the Meaning section ("sand … is not required") and the kanji/浜 card.
- **Remedy:** "so 浦 is not restricted to water, and 浜 is not restricted to sand."

**F4. Unsupported claim, minor, low to medium confidence — correctness, kanji/浜.md, Notes, "Shores can be rocky as well as sandy."**
- **Evidence:** JMdict 1490710 glosses only "beach; seashore". The packet's Daijisen paraphrase says a flat shore of sea or lake, "not only sand". Neither mentions rocky.
- **Impact:** rocky shores are usually 磯 or 海岸.
- **Remedy:** drop "rocky", or cite a source.

**F5. Naturalness, minor — correctness, words/浸る.md, example 1**
- **Passage:** 温泉にゆっくり浸りました.
- **Evidence:** the idiomatic verb for an onsen is 浸かる (つかる). The article itself notes that 浸かる overlaps. The Daijisen paraphrase in external-1 supports 温泉 as an example under ひたる, so recognition is defensible.
- **Remedy:** prefer 湯/水に浸っている, or add a short note that 浸かる is the more usual onsen verb.

**F6. Citation scope, minor — correctness, words/洪水.md and words/浜.md**
- **words/洪水:** it cites "JMdict sense 1" but also teaches the figurative 情報の洪水. JMdict 1279930 has only "flood; flooding". The figurative use rests on Daijisen (external-1).
- **words/浜:** it cites sense 1 only but discusses the Yokohama abbreviation (sense 3) and the Go ハマ (sense 2).
- **Remedy:** cite Daijisen, or the specific senses.

## Optional
- **words/安泰 ex. 1:** この会社も… uses も ("too/also") but the translation says "Even this company's". Align them.
- **kanji/水:** it now lists 洪水 こうずい in Common words, but its reading table has no ずい/rendaku note. The 洪水 article explains it.
- **Extra kun on cards:** the non-table kun readings are disclosed unevenly across cards.
  - Disclosed: 泌 にじむ, 洞 うろ/トウ, 浸 しみる.
  - Not disclosed: 泰 やすい/やすらか, 洪 おおみず, 津 しる, 浪 なみ/ラン.
- **kanji/津:** it could note that 津 is essentially a bound element in JMdict (suffix, and the city Tsu, 2609820).
- **kanji/洞:** the anatomical ドウ ("sinus/cavity", JMdict 2844351) is omitted, which is acceptable.

## Limits
- **Web access:** every web_fetch (Weblio Daijisen for 洞, the Jisho API) was denied. All evidence is therefore from packet files, including the author's paraphrases of Daijisen and Kanjipedia in external-1 and sources-1. F1 and F4 could not be checked against those dictionaries.
- **Unreviewed files:** labels-1 was read only partially, and quiz-2, the gate/manifest/meaning/reverse files, the native builders, the reading-option ports, local-proofs.json and inventory.json were not read. I skimmed reverse-reading-1.txt but did not assess it. I did not verify file sizes or hashes.
- **Verification claims:** no native-device or Android verification, and no model ranking.
