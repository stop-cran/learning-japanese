**Snapshot:** `22c364d02b20ad1476d2ae94d267be1e5bd772d6` against `99e6afab4651cd1398513557e6a81125a1a9c158`. Three original findings are resolved. The 漏らす article citation is fixed; the ledger records the matching update, but the revised mapping row is not reproduced. The 煩悩 inventory-access limit is resolved for the specified full pool.

**Scope:** Read-only confirmation by GPT-6.2 Sol. I read all `confirm-*` files, including the eleven complete revised articles, exact article diff, full 煩悩 inventory, and supporting records. I reviewed changed passages and their effects on consistency, meaning and reading quizzes, and scoped coverage. Correctness and comprehensibility were not reviewed.

**Verdicts:**

| Articles | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| Kanji 暖, 濫; words 伯爵, 漏る, 漸次, 潤う, 潤む, 濫用, 煩う, 煩雑 | CLEAN | CLEAN |
| 漏らす | CLEAN in the article; UNVERIFIED for the literal support-mapping row | CLEAN |
| 煩悩, unchanged | CLEAN for the exact full-pool/default-selector question | CLEAN, unchanged |

**Findings:**

1. **Resolved — 漸次/着々.** `words/漸次.md:8` adds the symmetric exclusion, and the linked comparison explains why “incrementally” and “step by step” are both defensible without sentence context. JMdict **1394650 sense 1** gives “little by little; incrementally”; **1597480 sense 1** gives “steadily,” and the existing 着々 card actually displays “steadily; step by step.” Against the actual initial metadata, the pair was reachable in both target directions in the full pool and in both four-word pools. It is now blocked in all four cases, with no new cutoff labels.
2. **Partially resolved on direct evidence — 漏らす source record.** `words/漏らす.md:32–34` now cites JMdict **1605320 sense 4** for “wet one’s pants.” The revised attachment explanation also matches sense **6**, including omission by mistake. `confirm-ledger-1.txt` explicitly records that the support mapping includes sense 4, but supplies the change summary rather than the revised row. No residual omission was demonstrated.
3. **Resolved — 暖 navigation.** The first Notes bullet in `kanji/暖.md:55` now links 炉 alongside 温 and 房. It agrees with the Common words list and the existing 暖炉 → 炉 link; JMdict **1419900 sense 1** supports the compound.
4. **Resolved — standalone 煩う coverage.** The revised Meaning section shows independent **煩って待っていた**, marked as literary recognition, and separately explains the stem attachment in **言い煩う**. That covers JMdict **2861485 senses 1–2**; the supplied Daijisen recheck identifies the quotation in sense **1** and the attachment in sense **4**. 思い煩う is now separately cited as JMdict **1852700 sense 1**.

The author’s **煩う/憂慮** hypothesis is resolved as a **partial-pool** issue, not a full-pool defect. “Worry; struggle to do something” overlaps “anxiety; concern; fear” (JMdict **2861485 sense 1**, **1540910 sense 1**). The pair was below the full-pool cutoff in both directions but drawable in both four-word pools. The new exclusion blocks it without restoring it to fill a slot. The two-pair **actual-initial** comparison used **800 full / 400 partial draws** and introduced no new cutoff labels. The separate **52-pair exclusion-removal counterfactual** used **20,800 full / 10,400 partial draws**; it is not a historical snapshot comparison.

**Resolved — 煩悩 inventory access.** I inspected all **1,597** score-5 labels and the four close comparisons. Against **“worldly desires; mental afflictions”** (JMdict **1481980 senses 1–2**), 妄想 “wild fancy; delusion” and 欲張り “greedy; a greedy person” name a narrower state or trait; 憂慮 “anxiety; concern; fear” names worry, and 苦痛 “pain; suffering” names what the article distinguishes as a consequence. I found no defensible second answer in the tier. With no curated or higher-scoring choice and at most **13** labels blocked per accepted choice, at least **1,571** remain after two choices; the default selector can fill the third slot without dropping below the tier. All **1,000** supplied draws stayed in it.

The packet accounts for **175 complete families** (168 retained plus seven new), **31 reciprocal pairs**, and **33 reading rows** (20 selected, 13 source-only), yielding **17 distinct prompts**. Only two word exclusion lists changed in front matter; identities, readings, and kanji quiz metadata stayed unchanged. The retained word-reading inventory and bounded reverse kanji evidence therefore still apply. The 29-spelling 濫 census confirms that only 氾濫 qualifies on its own tags and would require an out-of-scope constituent; 濫用 remains the documented exception, with 乱用 presented as a writing default rather than a frequency claim. The exact manifest records version `ebeacbb09c94c00f`, **10,505** checked runtime hashes, no mismatches, and **40 additions / 17 modifications / 0 removals** against the accepted base. Published accounting remains **818/1,228**; the ten drafts are not deliveries.

**Optional:** None.

**Limits:** The **11 inherited lint errors, 45 warnings**, and conservative 漸/ざん diagnostic remain; ざん is not drawable in the bounded pools checked. The five successful Daijisen rechecks are the author’s, not fresh reviewer access; my original denied reads and 濫用/濫 lookup failures remain on record. I did not rerun or rehash the supplied artifacts. The 煩悩 bound applies only to the exact full All-word pool and default four-option selector, not arbitrary subsets. No Android execution, device, live ZIP, importer, or publication verification is claimed.
