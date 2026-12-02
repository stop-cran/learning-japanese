**Snapshot:** `0d501964d07c83131ef8faca40cfb09547f3d8b3`, compared with `507bb5a3fc20c5f2ae379fcf68f0558145a42b40`. **All four original findings and the word-reading provenance gap are resolved.** I found no new actionable regression in the bounded review.

**Scope:** Original reviewer, GPT-6.2 Sol. I read every `confirm-*` file in the approved packet, including the 16 complete revised articles, both diff parts, the dictionary and comparison extracts, and the complete supplied label lists for the six meaning targets. I checked the changes for consistency, meaning and reading quiz safety, navigation, source records, counts, manifest integration, and scoped coverage.

**Verdicts:** Each verdict applies to every article named in its row, within the confirmation scope.

| Revised articles | Consistency / quiz safety | Scoped coverage | Correctness | Comprehensibility |
|---|---|---|---|---|
| Kanji: 愚, 然, 瑠, 疎, 疾, 病, 痴, 音 | CLEAN | CLEAN | Not reviewed | Not reviewed |
| Words: 免疫, 天然痘, 愚痴, 瑠璃, 疫病, 疾患, 装甲, 音痴 | CLEAN | CLEAN | Not reviewed | Not reviewed |

**Findings — reconciliation**

| Original item | Status | Confirmation |
|---|---|---|
| `瑠璃` / `紺` | **Resolved** | `words/瑠璃.md` now excludes `紺` and explains under **Synonyms and antonyms** why “navy blue; deep blue” can overlap “lapis blue” without making the shade names identical (JMdict 1290590 sense 1; 1555900 sense 2). The native exclusion is symmetric: actual-initial → candidate pair draws were **100 → 0** for each target, and neither depleted-pool direction restored the excluded choice. |
| `疫病` / `天然痘` | **Resolved** | `words/疫病.md` adds `天然痘` to its exclusions and links it as a particular disease, not a synonym for the broad term (1576550 sense 1; 1439670 sense 1). Pair draws were **100 → 0** for 疫病 and **9 → 0** for 天然痘. In both depleted-pool directions, the selector returned two wrong choices rather than restoring the excluded card. |
| `音痴` / `稚拙` | **Resolved** | `words/音痴.md` now displays **“tone-deafness”** only. **Meaning** still teaches the compound-ending use with `方向音痴` (1607660 senses 1–2; 1517000 sense 1), and the 痴 and 音 cross-glosses match. `稚拙 — immature; unskillful` (1421790 sense 1) still co-occurs in **100/100** draws for each target. That is not a remaining collision: the displayed choices now distinguish musical perception from general skill or maturity. |
| Missing navigation | **Resolved** | `words/愚痴.md` links `こぼす` in “愚痴をこぼす,” and the existing card links back (2795180 sense 1; 1557640 sense 2). `words/疾患.md` links `症状` at the disease-versus-symptom contrast (1320580 and 1351030, sense 1 in each). Both destinations are present in the supplied comparison articles. |
| Word-reading proof provenance | **Resolved** | `confirm-word-reading-1.txt` identifies the candidate as its snapshot and records the batch base `0a00adb3…` separately. The wrapper requires a clean checkout, matches result and verified archive to `HEAD`, checks the manifest hash and absence of runtime mismatches, and records a digest of the complete **5,488-word** manifest map. The manifest hash and content version agree across the confirmation records. All 15 target rows have no attested wrong key in the modeled pool; the listed 甲板 and 疫病 alternatives remain outside the drawable sets. |

The replacement choices were also reviewed. Removing the blue-shade pair exposed **1,620** new conservative cutoff members per target, versus **98** newly sampled labels for 瑠璃 and **96** for 紺. For example, `ご存じ — knowing; being acquainted` was newly sampled; `色彩 — color; coloring` and `鉱物 — mineral` are tier-only in the export and name broad categories, not alternate glosses for the specific shade or stone. I found no replacement collision in the supplied labels. The six-direction result compares the **actual initial snapshot** with the candidate; the separate 24-pair run removes all direct exclusions as a counterfactual and is not that comparison.

The other edits preserve the reading selections. `kanji/然.md` now teaches the existing `ネン` through `天然／天然痘` and links the constituent, also linked from `words/天然痘.md` (1439580 and 1439670, sense 1 in each). `words/免疫.md` now cites the actual `予防接種` comparison (1543690 sense 1); the revised `装甲する` note is supported by 1402300 sense 1. Manifest `27b6c8bd2132127c` reports **10,575 runtime paths**, with 35 added, 22 modified and none missing, mismatched or removed; the four ZIPs contain 10,576 entries. The counts remain 36 reciprocal pairs and 838/1,228 published additions, with 390 absent. The 25 new articles have no retained lint findings; **19 errors and 95 warnings** in the existing scope are inherited. Only the `然/ネン` error was removed in this revision.

**Optional:** The original count wording suggestion is **resolved**: 21 frozen rows, **12 card-scoped offered readings**, and **11 unique normalized strings** because 璃 and 痢 both offer `り`.

**Limits:** Arbitrary pools, exhaustive semantic reachability, independent hash recomputation, and native/device or native-speaker acceptance remain **unverified**. Earlier kanji and reverse results carry forward on unchanged selector inputs, not fresh execution. The source record reports 160 inspected families; I read the supplied confirmation extracts, not all 160. The Kanjipedia observations are supplied author evidence, not my fresh access; the cause of the unchanged 璃 stroke-count discrepancy remains unverified. No publication or live-loader acceptance is established.
