**Snapshot:** `ecfe3a020ddd8b4be6457f8d82250f97abfed49f`, against `a26b5a1ca664a251ac3af8e13f4674388526ef18`. No uncommitted changes included. **Needs fix:** the word quiz for 胴 can offer a defensible second English answer, and six articles omit links at explicit comparisons. The static 膜 reading flag does not reproduce in the evaluated pools.

**Scope:** Independent, read-only review by GPT-6.2 Sol. Read all 30 new articles and the full supplied diffs and context for all 19 reused articles. Reviewed consistency, meaning and reading quiz safety, navigation, source records, counts, manifest integration, and scoped coverage. Standalone correctness and comprehensibility were not reviewed.

**Verdicts**

| Articles (`.md` implied) | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| New `kanji/`: 肺 | **NEEDS FIX** | **CLEAN** |
| New `kanji/`: 胆、胎、胞、胴、脅、脚、腸、膜、舗 | **CLEAN** | **CLEAN** |
| New `words/`: 胴、店舗、肺、肺炎、行脚、舗装 | **NEEDS FIX** | **CLEAN** |
| New `words/`: 大胆、胃腸、胎児、胎盤、胞子、胴体、脅かす、脅す、脅威、脚本、腸、膜、落胆、鼓膜 | **CLEAN** | **CLEAN** |
| Reused `kanji/`: 体、児、大、威、子、店、本、炎、盤、肝、胃、落、行、装、足、鼓 | **CLEAN** for the changes | **CLEAN** for the changes |
| Reused `words/`: おどかす、肝、足 | **CLEAN** for the changes | **CLEAN** for the changes |

**Findings**

**Moderate · Meaning quiz · `words/胴.md`, title and Meaning · High confidence.** The card teaches “torso; instrument body” and uses a drum’s body as an example. JMdict **1454010, sense 3** explicitly includes “frame (of a drum, etc.).” Yet 額 is displayed as **“frame; amount”** (`meaning-labels-7.txt`, label `L2650`), and it appears in both the modeled fallback and sampled draws for 胴 (`meaning-reach-29.txt`; score 7 in `gate-word_quiz-1.txt`). On the Japanese→English prompt, the unqualified “frame” branch is defensible even though the Japanese nouns are not synonyms. Exclude the pair or qualify 額 as “picture frame; amount.” This does not establish an English→Japanese ambiguity.

**Minor · Navigation · High confidence.** Link these existing cards where the prose explicitly contrasts them. The distinctions are already taught, so the omissions do not change the scoped-coverage verdict.

| Article passage | Missing link and evidence |
|---|---|
| `kanji/肺.md`, Notes, “the homophone はい, yes”; `words/肺.md`, How the kanji combine, “the response はい, ‘yes’” | `words/はい.md`; `labels-9.txt`, JMdict **1010080 s1** |
| `words/肺.md`, Distinctive meaning, “胸 … can refer to the chest area” | `words/胸.md`; `labels-26.txt`, JMdict **1237820 s1** |
| `words/肺炎.md`, Synonyms, “病気 … is a broader category” | `words/病気.md`; `gate-word_quiz-1.txt`, JMdict **1490230 s1** |
| `words/店舗.md`, Synonyms, “商店 … also names a shop” | `words/商店.md`; `labels-16.txt`, JMdict **1347180 s1**. The quiz exclusion already works. |
| `words/胴.md`, How the kanji combine, “not the question word どう” | `words/どう.md`; `labels-9.txt`, JMdict **1008910 s1** |
| `words/行脚.md`, Synonyms, “散歩 … is a walk or stroll” | `words/散歩.md`; `labels-20.txt`, JMdict **1303620**, walk/stroll sense |
| `words/舗装.md`, Synonyms, “敷く … is broader” | `words/敷く.md`; `labels-20.txt`, JMdict **1497020 s1**. This is not evidence for the spelling 舗く. |

**Unverified beyond the pin · Word reading · `words/胴.md`.** The bare-word quiz always offers `とう` as a wrong option (`b188-word-reading-proof.txt`). The pinned noun entry **1454010** gives only `どう`, including the torso and object-body senses; the supplied Kanjipedia observation for `0005265900` attests **トウ as a character reading**, not as a standalone pronunciation of that noun. I found no evidence of false grading on the pinned lexical record. An independent lexical attestation of bare 胴／とう would change that assessment.

**Other checks.** The native meaning selectors apply exclusions in both directions and between wrong choices. The packet exercises **38 word pairs in 76 directional fixtures** and **34 kanji pairs in 102 fixtures**. For example, 胴/胴体, 店舗/店・商店, and 胃腸/胃・腸 stay apart on either prompt; 胎/胞 and 胞/膜 likewise do not require duplicate metadata. The ten checked reverse kanji meaning prompts admitted no new distractor. Actual close distractors can be legitimate: 舗装／ほそう and 包装／ほうそう differ in both meaning and reading.

For 膜／マク, the static analyzer assumes three fallback slots even after curated choices fill them. In N1, All, and modeled Starter practice, 月・日・大 supply three distinct wrong keys in all eight combinations; 漠・爆・暴・麦 therefore cannot supply `ばく` there (`reading_options-port.txt`, `current-reading-measurements.txt`). 舗／ホ also does not expose `ふ`; where Starter needs a fallback, its last key is `ほく` or `ほん`. The exact word-reading proof covers all 20 new words and four reverse cases: written 脅かす does not offer the valid `おどかす`, and 腸 does not offer `はらわた` or `わた`. JMdict **2864722 s1** marks 行脚 search-only for a separate boat-momentum word; it is not evidence against **1281900 ss1–2**, 行脚／あんぎゃ.

The three legacy primary-array warnings are valid alternate mappings, not missing kanji: **胆／きも → 肝**, JMdict **1214630 s2** (courage; `たん` is restricted to 胆); **脅かす／おどかす → おどかす**, **1578070 ss1–2** (threaten/startle), distinct from **1578075 ss1–2**; and **脚／あし → 足**, **1404630 s2** (leg; transportation in s6 is restricted to 足). The reciprocal links preserve the primary arrays. The reused lint scope remains red at five exact-base errors and 69 warnings; that is not approval of the inherited text.

The supplied records reconcile **23 support + 16 supplementary = 39 reciprocal mappings**, and **19 frozen reading rows → 16 selected rows → 15 offered keys** after the shared 脅 stem collapses. 炎 retains `quizOnyomi: []` despite its new 肺炎 link. The manifest binds version `92d9197e7101430d` to **10,806 runtime paths**, with 40 additions, 19 modifications (including the newline-only `kanji/肝.md` change), no removals, and no mismatches. The four packages total **10,807 files**, including the manifest; the legacy ZIP has a different scope. Published Main remains **898/1,228**, with **330 absent**; the ten local candidates are not counted as published.

**Optional:** Make the static reading audit count only the slots left after curated selection. Preserve the attested outside-table readings rather than removing them to silence an audit flag.

**Limits:** This was a packet review, not a rerun of the selectors or manifest builder. I inspected actual labels for the comparisons above, not every one of the 2,721 distinct meaning labels or every reverse pairing. The native-order ports do not certify arbitrary depleted pools. Source checks used pinned entry extracts and supplied observations; no fresh dictionary fetch succeeded. The supplied 同胞 fetch was only a site shell; the usable lexical evidence is JMdict **1582360**. Packet inventory hashes, raw Git hashes, and canonical manifest hashes are distinct. No files changed, and no native-speaker, Android, or device acceptance is claimed.
