**Snapshot:** B173 `160418ccc5225d39910ef606eac43bd8eec30228`, compared with `247c12b5c0f271d2117086e4c27e03d3f3e6f62a`. All five meaning-quiz findings are **resolved**. The reading-audit gap is **resolved** by separate evidence, and I withdraw the alleged 利用 label mismatch.

**Scope:** Bounded, read-only confirmation by GPT-6.2 Sol. I read every `confirm-*` file and checked the eight complete revised articles, their diff, and the relevant original evidence. General linguistic correctness and comprehensibility were not re-reviewed.

**Verdicts:** **CLEAN** for consistency and quiz safety, and separately **CLEAN** for scoped coverage, on 控え、控える、搬送、搭乗、携える、携帯、摂る、絞る. No verdict changes elsewhere.

**Findings:** The five additions are all in `quiz_exclusions`; the diff preserves card identities, displayed titles, readings, and prior exclusions. The counterpart labels below are unchanged.

| Resolved pair | Original modeled exposure | Preserved counterpart label |
|---|---|---|
| 搭乗 / 乗車 | Both directions | “boarding a vehicle” |
| 搬送 / 配達 | 配達 → 搬送 | “delivery” |
| 携帯 / 電話 | 携帯 → 電話 | “telephone” |
| 控える / こらえる | こらえる → 控える | “endure; hold back” |
| 控え / 代わり | 控え → 代わり | “substitute; replacement” |

`Words.kt:169–206` applies exclusions symmetrically to curated and fallback choices, so each pair is blocked with either card as target in both meaning quiz modes. `confirm-meaning-1.txt` covers all ten target directions and reports no new printed-cutoff labels. Across 2,000 before/after Python draws, the only addition to a sampled set was 建設 (“construction; establishment”) for 配達. It was already in the modeled tier and is not another answer to “delivery.”

**Reading audit — resolved.** `Words.kt:256–267` deduplicates exact strings before filling a slot. The Python proof shows that 措置 draws corpus `いち` at score 6 when generated `そうち` has already been used; otherwise corpus `そうち` fills the slot at score 7. Neither is an attested reading of 措置 (JMdict **1396530**: `そち`). The proof found no attested wrong key across the 17 new targets or in the one relevant reverse check. It also confirms that `つまむ` is not drawable for 摘む and that same-string providers cannot duplicate the correct `しぼる` or `とる`. No reading selection changed.

**利用 — withdrawn.** The original article front matter (`comparison-1.txt`) and the 搾取 exclusion row (`gate-word_quiz-11.txt`) both say “use of a service or resource.” The cited `labels-2.txt` lists 利用 only as an exclusion, not as a standalone label. “Use or utilization” is article prose, not a conflicting quiz title.

**Coverage and integration:** The five comparison links point to the supplied cards and cite matching families. The six additional complete families bring the total to **57** without promoting obsolete はいだつ, suffix がわり, or restricted こたえる into reading selections. 携える now explains the actual `訪ねてきた` construction, 摂る uses a declarative English example, and 絞る labels its existing 搾る example without changing the card. The **27 reciprocal pairs**, **21 reading dispositions**, and **15 offered kanji keys** are preserved. The **21 recorded reused edits** still affect **nine articles**. Comparing manifests, exactly the eight reviewed article hashes changed from the original snapshot; against the project base the delta remains **37 added, nine modified, none removed**. The local committed-byte record reports **10,278** runtime hashes with no missing or mismatched paths, content version `ece20f4592217dce`.

**Optional:** The suggested 乗車 link and contrast are implemented in 搭乗. No further polish is needed for this confirmation.

**Limits:** The quiz evidence is source inspection and bounded Python modeling, not native execution or exhaustive reachability across arbitrary pools. The manifest evidence covers committed local Git bytes, not a future GitHub ZIP, live loader, device, or publication acceptance.
