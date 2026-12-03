## B192 independent review

**Snapshot:** `7f7be7b49fd1bedfcded94a8eab2bf07402a1dd4`, parent `f2aa86a007068a2a0a3c130c812955711726df15`, `contentVersion` `73a73511f76a6f25`. Freshly verified; the worktree was clean before and after the review. No files were edited, and nothing was published, committed, or sent to another reviewer.

**Reviewer:** This session’s OpenAI GPT-family model. The exact serving model version was not exposed to me, so it remains **UNVERIFIED**. No other reviewers or prior review reports were used.

**Verdicts:** **Consistency and quiz safety — NEEDS FIX.** **Scoped coverage — CLEAN** for the B192 draft, not for the full N1 program. Standalone correctness and comprehensibility were not assigned.

### Scope and evidence

- **New kanji (`kanji/*.md` and corresponding `strokes/*.json`):** 該、誉、誠、諭、諮、諾、謀、謁、謄、謹.
- **New words (`words/*.md`):** 名誉、教諭、許諾、該当、誉れ、誠に、誠実、諭す、諮る、諮問、謀反、謁見、謄本、謹厳、陰謀.
- **Reused files:** `kanji/{厳,反,名,問,実,当,慎,教,本,見,許,陰}.md` and `words/ほめる.md`. Also inspected the six `docs/n1-sources/batch-192-*` records, frozen source index and snapshot, `manifest.json`, and the applicable article format, rubric, quiz, and N1 curriculum rules.
- **Fresh checks:** Read the 25 new articles and all 13 reused diffs, and matched their packet copies to the repository. `tools/validate.py` returned **0 errors**; `tools/audit_n1_batch.py --batch 192` passed. Regenerating the manifest in memory produced identical bytes. Independently checked 27 reciprocal mappings and spelling/reading/sense bindings, the ten stroke identity/count/point/hash bindings, written-kanji metadata, and exact-title uniqueness across all 1,938 kanji cards.
- **Supplied dossier, independently cross-checked:** Reconstructed all four distinct admission vectors for all 87 targets from 4,525 labels; verified the counts, committed labels and target exclusion constraints, including the `いいえ` quote normalization. Checked committed identities against all 2,160 reverse word-meaning and 126 reverse word-reading rows, and inspected the supplied direct-pair, partial-fixture, kanji-meaning, and reading evidence. The supplied admissions are modeled or sampled observations, not native draws. The focused fallback witnesses below are fresh checks.

### Findings

| Severity / facet | Files and evidence | Claim, impact, and remedy |
|---|---|---|
| **Moderate · Word quiz safety** | `words/誉れ.md:4,8,15–16`; `words/名.md:4,9,16–21`. **Fresh:** committed labels, ordinary senses, and a full committed word-corpus tie-order witness. **Supplied:** `word-labels-06.txt:2–3,157`, `currentModeledTier`. | **誉れ can be offered both “honor; renown” and “name; renown.”** 名’s renown sense is explicitly taught, not inferred from the character. Both cards exclude 評判, but that does not exclude them from each other. Add the direct 誉れ–名 word exclusion. **High confidence.** |
| **Moderate · Word quiz safety** | `words/誠に.md:4,8,14–19`; `words/なんとも.md:4,9,16–22`. **Fresh:** committed senses, JMdict family `1381160`, and a full committed word-corpus tie-order witness. **Supplied:** `word-labels-11.txt:77–79`, `currentModeledTier`. | **“Really; not at all” can compete with “truly; very (formal)” for 誠に.** The positive use of なんとも is explicitly “really; very; extremely”; the separate negative sense does not make the entire label a safe wrong answer. Existing exclusions through とても or 実に do not protect this pair. Add the direct 誠に–なんとも exclusion. **High confidence.** |
| **Minor · Word quiz safety** | `words/許諾.md:4,8,14–19`; `words/免許.md:4,9,14–21`. **Fresh:** committed meanings and a full committed word-corpus witness with 免許 as target. **Supplied:** `reverse-word-meaning-07.txt:157,188`, score 6, four-way tie. | **An 免許 prompt can offer “permission; consent” alongside “license; official permission.”** The articles distinguish licensing from other grants of consent, but the bare prompt does not supply that context; “permission” is an ordinary gloss of 免許. Both cards exclude 許可, which does not protect this pair. Add the direct 許諾–免許 exclusion. **High confidence in admission; medium-high in ambiguity.** |
| **Moderate · Kanji quiz safety** | `kanji/誠.md:3,14,23`; `kanji/衷.md:3,15,24–26,34`; `kanji/懇.md:3,14,23`. **Fresh:** committed labels and small-pool fixtures using `一` and `丁`. | **衷 (“inner feelings; sincerity”) and 懇 (“cordial; sincere”) each compete with 誠 (“sincerity; truth”) when curated distractors are unavailable.** Each pair was admitted in both target directions and together as wrong labels for `一`. The fixtures admitted each pair in all six tested input orders per target; a direct exclusion removed it in all six without filling the slot with the excluded card. Add **誠–衷** and **誠–懇** as separate direct kanji exclusions. **High confidence for the tested pools; no full-pool frequency claim.** |
| **Minor · Navigation consistency** | `kanji/該.md:26`; `kanji/諮.md:46`; `words/諮る.md:32`. **Fresh:** verified the existing destinations `kanji/亥.md`, `words/計る.md`, and `kanji/謀.md` and the absence of `words/謀る.md`. | The phonetic explanation for 該 and the substantive はかる spelling comparison leave useful existing destinations unlinked. Link 亥 at its introduction and 計る at the comparison; for 謀る, link the character card’s reading explanation rather than a nonexistent word article. No incidental backlinks are needed. **High confidence.** |

For the three word pairs above, I also ran focused four-card fixtures in both target directions and with the pair as simultaneous wrong choices. A single direct edge blocked each pair in every tested order. Those fixtures test the selection rule; they do not establish that the app exposes those exact four-word pools.

### Scoped coverage — CLEAN

**Freshly verified:** The committed membership is exactly the next ten absent Jōyō rows of the frozen named source at the parent, in order: rows 1012, 1015, 1019, 1024–1029, and 1033. The snapshot contains 952 of 1,232 named source members, up from 942 at the parent; 280 remain absent from this checkout. This counts source membership rather than N1 labels, preserves the six documented earlier N2 placements, and does not count the out-of-set 妖 exception as a source member.

All ten batch cards have linked support, reading-table examples, and strokes. The batch audit reports 20 reading dispositions, 16 offered keys, and no source-only keys offered. For **謁見**, I freshly checked JMdict `1175290`: the exact spelling and `えっけん` are unflagged and untagged, the superior-audience sense matches, and the retained 謁 spellings had no qualifying spelling priority. The ledger records a row-specific exception without borrowing tags or inferring a word JLPT level. External dictionary and formation observations remain **supplied** evidence. The ledger’s delivery figures are not a publication receipt; B192 remains a draft.

### Limits

This was not an exhaustive whole-pool reachability test, a native Android run, or phone acceptance. The full dossier was processed structurally, with semantic follow-up on candidate overlaps; I did not independently re-adjudicate every secondary sense in all 247 comparison articles or re-fetch every external source. Package, render, and native-source pin observations were supplied, not rerun. No claim is made about future pools or older clients that ignore the exclusion fields.
