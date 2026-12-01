## Snapshot

**Both original meaning-quiz findings are resolved** in B178 revision `69dbda24e13fe4abb178def3b6c97e99044eb7cf`, compared with the actual initial snapshot `bede5541a12b65bc63977b382b0395fb8dbcce37`. No new actionable defect was established in the assigned facet.

## Scope

Read all 15 `confirm-*` files in full, including the seven revised articles, exact diff, full 凝る and 沈める comparison articles, and source and quiz evidence. One reviewer: GPT-6.2 Sol (`gpt-6.2-sol`). This was a bounded, read-only confirmation of consistency, meaning and reading quiz safety, and scoped coverage.

## Verdicts

| Revised article | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| `kanji/浜.md` | CLEAN | CLEAN |
| `kanji/浪.md` | CLEAN | CLEAN |
| `words/浜.md` | CLEAN | CLEAN |
| `words/浦.md` | CLEAN | CLEAN |
| `words/浄化.md` | CLEAN | CLEAN |
| `words/浸す.md` | CLEAN — resolved | CLEAN |
| `words/浸る.md` | CLEAN — resolved | CLEAN |

**Correctness:** not reviewed. **Comprehensibility:** not reviewed. The unchanged 凝る and 沈める articles were read in full as comparisons; the verdicts do not extend to an independent audit of those cards. Other original article verdicts are unchanged.

## Findings

**Resolved — both meaning exclusions.** The only runtime metadata changes are adding `凝る` to `words/浸る.md` and `沈める` to `words/浸す.md`. All prior exclusions, titles, readings, tags, and kanji quiz metadata are unchanged. The pinned `Words.kt` selector applies either one-sided entry symmetrically, in both meaning directions, during curated selection and fallback.

| Pair | Actual initial full pool | Revised full pool | Four-word partial pools |
|---|---|---|---|
| 浸る / 凝る | Reachable from either target | Blocked from either target | Both ways: drawable → blocked |
| 浸す / 沈める | Reachable for 浸す; 浸す was outside 沈める’s initial cutoff | Blocked from either target | Both ways: drawable → blocked |

The four directional partial checks leave **two wrong choices** each; neither excluded card is restored to fill a slot. The actual-snapshot proof (`confirm-meaning-regressions-{1,2,3}.txt`) shows no newly entering cutoff label, newly sampled label, or sample outside the printed tier for any of the four targets. I checked the remaining labels, including しびれる “become numb; be enthralled” and 沈む “sink; become downcast” for 浸る, and 浮かべる “set afloat; bring to mind” for 沈める. They do not reproduce the removed overlaps. The **separate** all-pairs proof covers **29 unordered pairs**, 11,600 full-pool draws and 5,800 partial-pool draws across 58 directional checks. Its “before” is a counterfactual with the eleven new words’ direct exclusions removed, **not** the initial commit.

**Revised teaching and navigation.** The new “Synonyms and antonyms” passages link to the actual comparison cards. 凝る’s hobby example supports the figurative overlap without implying a liquid sense (JMdict **1239070 s2** and **1362570 s2**). 沈める’s stone and weight examples illustrate movement below a surface; the 浸す comparison retains moistening as a separate use (**1431680 s1**; **1362560 ss1–2**). The 浜 articles now agree that sand is not required without treating every rocky coast as 浜; the word citation separates landscape, Go, and Yokohama (**1490710 ss1–3**). The revised 浦 commentary no longer assigns `浦の景色` uniquely to one of **1172540 ss1–2**. 浪’s 波浪 and 放浪 examples and its two qualified 浪人 uses are supported by **1471100 s1**, **1516900 s1**, and **1560780 ss1–2**; they do not add practice keys. 浄化’s `政治を浄化する` illustrates **1356630 s2**, corroborated by the supplied author Daijisen recheck, without changing the word’s quiz label.

**Source scope, counts, and manifest.** The ledger reconciles **137 complete families**: 133 initial plus four comparison families. Only 凝る／こる **1239070 s2** and 沈める／しずめる **1431680 s1** support the new comparisons. Five recognition-only rows now point only to evidence for their stated readings: 泌／ヒ, 洞／ほら, 津／シン, 浄／きよい, and 浸／シン. Whole-card citations remain separate. The 18 required reciprocal pairs remain intact; 21 reading dispositions and 11 selected raw rows still yield ten practice prompts, with no recognition-only keys offered. Compared with the initial manifest delta, exactly the seven revised articles have changed runtime hashes. The committed-archive evidence for `0600801c4b17d039` reports 10,429 verified runtime hashes, no mismatches or removals, and the same base-relative 31 additions and nine modifications. Delivery remains **798/1,228** (792 N1 plus six N2 placements); the ten drafts are among the 430 undelivered, leaving 420 not started. Retained lint and kanji diagnostics are unchanged from the initial revision.

## Optional

**Still optional:** qualify 厳重’s “secure” label to distinguish tight precautions from 安泰’s secure condition; make `kanji/洞.md`’s existing Daijisen **仙洞** citation more precise. The narrowed 津／シン row points to **興味津々, 1591690 s1**; the scanner’s `津々` substring still does not require a separate citation.

## Limits

**Partially resolved — source access.** The author’s six documented Daijisen rechecks add specific entry evidence, including `温泉に―・る` under **ひたる**, and the pinned extracts now supply both older distractors’ exact senses. Those rechecks are not my fresh access: my original 浸る fetch was denied, and I made no fresh dictionary fetch for this confirmation.

**Unchanged reading limits.** Exact-string deduplication in the pinned word-reading builder keeps attested 分泌／ぶんぴ and classical 浸す／かす out of the modeled full-pool wrong options. For kanji 浸, the older superset still flags 貸／かす, but 書・学・友 fill the wrong slots in the modeled full and Starter pools, including Starter padded with 貸. The three 津／つ reverse observations remain name-only. **香水／こうずい remains a baseline issue**, drawable before and after the batch, not a regression fixed here.

**Unresolved outside this confirmation:** arbitrary-pool and exhaustive reverse coverage, native execution, device or native-speaker acceptance, and publication. I inspected the supplied source excerpts and proof outputs; I did not rerun the ports or recompute archive hashes. Release ZIP gates and Android #147 remain separate.
