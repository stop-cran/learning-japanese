**Both original evidence gaps are resolved for B172 revision `bafbe30366e0e3dea36b2098f793faa47d9f8a31`.** No regression was found in the five revised cards against `9512eb31aed1494a89c98b225f82e0ad069befb7`.

**Scope and verdicts.** I read every `confirm-*` file, including the five complete cards and their teaching diff. Each revised card is **CLEAN** for consistency and quiz safety and **CLEAN** for scoped coverage. Unassigned facets were not reviewed.

| Revised card | Confirmation |
|---|---|
| `kanji/拘.md` | Notes distinguish `こだわる` (JMdict 1004480 ss. 1–2, usually kana) from `かかわる` (1589880 ss. 1–3 unrestricted by spelling; s. 4 requires 拘る). The 関わる link remains, and neither native reading is substituted for `コウ` in 拘束. |
| `kanji/拙.md` | Removing the aside about humble self-reference leaves the stated lack-of-skill and poor-execution lesson intact: 拙い (1385260 ss. 1–2) and 稚拙 (1421790 s. 1). |
| `kanji/拳.md` | Notes now say what to look for in 挙, 奉 and 奏. The comparisons agree with the quiz labels in meaning; the new relative link to 天 explains 奏’s shape without making 天 a distractor. |
| `kanji/拷.md` | Notes still distinguish `ゴウ` in 拷問 (1285440 s. 1) from Kanjipedia’s outside-table `コウ` and `うつ`. The earlier shape-comparison link to 考 remains. |
| `kanji/据.md` | Removing the repeated quiz disclaimer leaves both recognition-only rows intact and preserves the 据える／据わる／座る distinction (1373480 ss. 1–2, 2868912 s. 1, 1291800 s. 1). |

**Quiz and batch regression check.** The diff changes prose only. Titles, readings, distractors, direct exclusions and other selection inputs are unchanged, so the prior forward, fallback and reverse reachability conclusions still apply to the modeled pools. The batch evidence preserves all 26 reciprocal pairs and 22 reading dispositions: 15 selected keys and no source-only keys offered as correct answers. Source pins are unchanged. The metadata scan’s four whole-run hits remain a dictionary-name false positive (`字通`) and three inherited references (`約束`, `束ねる`, `鉄砲`), not new source gaps. Pre-publication accounting remains 738 delivered plus 490 undelivered, including these ten local drafts, out of 1,228.

**Reconciliation**

- **Resolved — manifest integration.** `confirm-manifest.json` verifies 10,240 runtime hashes in the exact committed local Git archive, with no missing or mismatched paths. Against the batch base it lists 35 additions (25 articles and ten stroke files), 14 updated reused articles, and no removals. Content version: `175b26086c5a4fd0`.
- **Resolved — duplicate reading labels for `words/据える.md`.** At Android revision `7b547e97af1ed611681a2ae58f92f34ddc352f8e`, `Words.kt:256–267` seeds `used` with the correct reading and routes every generated and corpus candidate through `used.add(r)`. The final `WordOption(it, it)` uses that same string as key and displayed label. 勧める and 進める can therefore supply at most one `すすめる` choice per draw. The article’s quiz-safety verdict is now **CLEAN**.
- **Optional — legacy audit precision.** Reporting only candidates that can fill an open slot would make the 挑 `とう` warning clearer. It remains optional: the curated choices still fill all three wrong-answer slots in the relevant modeled pools.

**Limits.** This was packet and exact-source inspection, not an Android execution or captured draw. Local Git archive verification does not verify the future GitHub ZIP, release package, or live loader. No native-speaker or device acceptance is claimed; Android #147 remains separate.
