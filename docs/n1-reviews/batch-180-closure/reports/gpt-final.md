**Snapshot.** B180 `f51aa8bbd974b57bf340c0d082b84eca7ca695d8` against `22c364d02b20ad1476d2ae94d267be1e5bd772d6`. The literal 漏らす support-row gap is **resolved**. The only runtime article delta is contextual prose in 漏る; no regression was found in the assigned facet.

**Scope.** Read all eight final packet files, including the complete 漏る, 煩う, and 漏らす articles and the actual diff. Carried forward prior quiz conclusions only where selector inputs were unchanged.

**Verdicts.** **Assigned correctness (consistency and meaning/reading quiz safety): CLEAN. Scoped coverage: CLEAN.** 漏る is clean on the changed text; the unchanged 煩う and 漏らす are clean on the carried findings. General linguistic correctness and comprehensibility were not reviewed. No consequential in-scope claim remains unresolved.

**Findings.**

| Item | Disposition and evidence |
|---|---|
| 漏る final delta | **No regression.** Lines 18–20 translate `ので` as “Since” and explicitly tie the `から` explanation to `古い屋根から雨が漏っています`, the example that actually contains it. JMdict `1560840` sense 1 remains the citation for the intransitive leak. Japanese examples, navigation, title `leak; let water through`, reading `もる`, identity, and meaning exclusions `[漏れる, 漏らす, 漏出]` are unchanged. |
| 漏らす support mapping | **Resolved.** `confirm-ledger-row.json` reproduces the literal `supportMappings` row from the signed record and identifies it as identical at the previous correction. It lists JMdict `1605320`, senses `1–6`, matching the unchanged footer at line 34. Sense 4 supports “wet one’s pants”; sense 6 supports the accidental omission construction at line 32. This closes an evidence gap, not a new edit. |
| 暖 navigation; independent 煩う | **Remain resolved.** `kanji/暖.md:55` links 炉 alongside 温 and 房, matching the 暖炉 constituent navigation. `words/煩う.md:18–22` distinguishes the standalone literary `煩って待っていた` from the attachment `言い煩う` (JMdict `2861485` senses 1–2). The supplied author excerpt of Daijisen sense 1 shows the headword placeholder and `〈漱石・それから〉`; the article expands the placeholder and retains the attribution and literary label. |
| 漸次/着々; 煩う/憂慮 | **Remain resolved.** The symmetric exclusions are unchanged and fallback does not restore an excluded mate. The actual-initial comparison (800 full / 400 partial draws) showed “gradually; incrementally” vs. “steadily; step by step” reachable in both full-pool target directions; “worry; struggle to do something” vs. “anxiety; concern; fear” was reachable in both specified four-word pools, not the full pool. No new cutoff labels appeared. That is separate from the 52-pair counterfactual (20,800 full / 10,400 partial draws). |
| 煩悩 inventory limit | **Remains resolved only for the exact full All-word pool and default four-option selector.** No equivalent to “worldly desires; mental afflictions” was established among the 1,597 reachable tier labels. With no curated or higher-scoring choices and at most 13 labels blocked per accepted choice, at least 1,571 remain after two. The prose edit changes none of those inputs. |

The supplied final reading model counts distinct strings before determining the fallback cutoff. Across 20 new targets it reports no reachable attested wrong key: 漏る can draw `もうる`, `もらす`, or `もれる`, but its attested key is `もる`. For 潮, attested `うしお` remains unreachable as a distractor; for standalone 潟, drawable `がた` is the compound form in 干潟, not an attested standalone key. The reverse `形` / `かた` check remains negative; the prior bounded reverse kanji results carry forward unchanged.

Coverage remains **175 complete source families, 31 reciprocal constituent links, and 33 frozen reading rows** (20 selected, 13 source-only) yielding **17 kanji quiz prompts**. Published accounting remains **818/1,228**. The final manifest records content version `a910568df2f9cb40`, **10,505 verified runtime hashes**, zero missing or mismatched paths, and **40 added / 17 modified / 0 removed** against the accepted base—not against the previous correction. The local package report totals 10,506 files.

**Optional.** None.

**Limits.** The Daijisen excerpt is supplied author evidence, not fresh reviewer access; prior access failures and the inherited **11 lint errors / 45 warnings** are not cleared by this packet. Quiz reachability is source/model evidence, not native execution or a guarantee for arbitrary pools. Manifest and package evidence is local; no independent rehash, live ZIP, importer, publication, or device acceptance was established.
