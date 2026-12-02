## Snapshot

B188 `fec69a37d630943e404762f99901298a14da9043` against `ecfe3a020ddd8b4be6457f8d82250f97abfed49f`. No uncommitted changes included in the verdict. The packet identifies the pre-freeze selector results separately and binds them to the frozen candidate.

## Scope

Original-reviewer confirmation of **consistency and meaning/reading quiz safety**, with scoped coverage rated separately. Reviewed all 30 new articles, 19 reused articles, the 18-article diff, eight unchanged comparison cards, 244 complete pinned JMdict families, frozen metadata, and the supplied selector, source, and integration evidence. The word-meaning review covered all **2,721 printed labels and their memberships across 46 targets**, including fallback promotions and reverse exposure. Correctness and comprehensibility were not separately reviewed.

## Verdicts

**Assigned facet: CLEAN within the reviewed scope. Scoped coverage: CLEAN.** The original meaning-quiz defect and all eight navigation omissions are resolved. No new actionable defect was established in the revised passages or checked choices. Each name below denotes a `.md` article under the indicated directory.

| Disposition | Articles | Assigned facet | Scoped coverage |
|---|---|---|---|
| Original findings resolved | `kanji/` 肺; `words/` 店舗、肺、肺炎、胴、舗装、行脚 | CLEAN | CLEAN |
| Other revised new articles; no regression found | `kanji/` 胆、胴、脚、腸; `words/` 胴体、脅かす、脅す、脅威 | CLEAN | CLEAN |
| New articles unchanged from the initial review | `kanji/` 胎、胞、脅、膜、舗; `words/` 大胆、胃腸、胎児、胎盤、胞子、脚本、腸、膜、落胆、鼓膜 | CLEAN | CLEAN |
| Reused articles revised in this confirmation | `kanji/` 肝、行; `words/` 肝 | CLEAN | CLEAN |
| Other reused articles; scoped edits unchanged from the initial review | `kanji/` 体、児、大、威、子、店、本、炎、盤、胃、落、装、足、鼓; `words/` おどかす、足 | CLEAN | CLEAN |

## Findings

**Resolved — 胴／額 meaning ambiguity (consequential, high confidence).** `words/胴.md` front matter adds `額` to `quiz_exclusions`; neither displayed title changed. The drum-body example is backed by JMdict **1454010 s3**, “frame (of a drum, etc.).” The actual 額 card displays **“frame; amount”**: **1207500 ss1–2** are picture frame and monetary amount; **1207510 s1** is the separate forehead word. The original issue was ambiguous English on screen, not Japanese synonymy. In the actual initial-to-current delta, full-pool hits went **17→0** for 額 on 胴 and **13→0** in reverse. Both four-card directions went **100→0**, retaining two wrong choices rather than restoring the excluded answer. That is 400 full-pool and 400 partial draws across both snapshots and directions.

The current label dossier has neither forbidden membership. It still shows 額 and 胴体 as choices for one another; **1454050 ss1–2** and `words/胴体.md` teach torso, fuselage, and hull, not the drum-frame sense. Promoted choices such as 四肢 “arms and legs” for 胴体 do not answer “torso; fuselage.” The dossier’s `new-*` markers compare against removing **all** new-word exclusions, not against `ecfe3a0`; the one-pair delta establishes the actual revision. The broader supplied evidence covers **39 word pairs** and **34 kanji pairs**, including restricted-pool fallback and kanji wrong-choice pairing. The ten older kanji fallback prompts in `confirm-reverse-kanji.txt` do not admit a new B188 card.

**Resolved — eight missing comparison links (minor, high confidence).** `kanji/肺.md` Notes now links はい. `words/肺.md` links はい under *How the kanji combine* and 胸 under *Distinctive meaning*. The *Synonyms and antonyms* sections of `words/肺炎.md`, `words/店舗.md`, `words/行脚.md`, and `words/舗装.md` now link 病気、商店、散歩、敷く respectively; `words/胴.md` links どう under *How the kanji combine*. The unchanged destinations and JMdict **1010080 s1, 1237820 s1, 1490230 s1, 1347180 s1, 1303620 s1, 1497020 ss1–2, and 1008910 s1** support those comparisons. 肺 says 胸 *can* denote the chest, not that it never means lungs (**1237820 s4**). 敷く is a comparison, not evidence for the spelling 舗く. The original report’s prose undercounted the affected paths: eight links across **seven** articles is correct.

**Resolved in the tested pools — reading exposure.** The raw `reading_options` exit **1** remains visible. Its 膜／ばく diagnostic counts fallback without subtracting filled curated slots. In the exact native-order model, 月・日・大 fill all three wrong slots in all **eight** combinations in N1, All, and modeled Starter practice. For 舗／ホ, 古・金・博 fill all slots in N1 and All; Starter’s remaining slot draws `ほく` or `ほん`, not `ふ`. The reconciliation records **600** sampled draws and no exposure in the **4** 膜 and **18** 舗 one-holder cases. The broader exposure report retains **10 latent collisions**, with zero production, modeled Starter, or one-holder hits. The word-reading model finds no pinned alternate offered as wrong for the 20 shipped targets or newly reachable in its four named reverse checks. In particular, written 脅かす does not offer `おどかす`; the kana-only card is not a reading-corpus provider. 細胞 remains withheld because valid `さいほう` (**1295740**) is generated as a wrong choice from `さいぼう`, not because the word is rare or invalid.

**No regression in source allocation, reused passages, or integration.** `kanji/胆.md` now names 胆のう／たんのう (**1419050 s1**); `words/肝.md` keeps the alias limited to courage/nerve (**1214630 s2**), with `たん` restricted to 胆. The added personal-intimidation example in `words/脅かす.md` matches the supplied attributed *Digital Daijisen* **おびやかす s1** observation and JMdict **1578075 s1**, distinct from its endangering sense and from **1578070**. `words/脅す.md` no longer implies disclosure actually occurred; `words/脅威.md` now describes the shown `脅威に感じる` pattern and preserves the **1238090 s1** `する` qualification. `kanji/行.md` does not equate アン with religious use: **1281900 ss1–2** cover pilgrimage and walking tour; **2864722 s1** has 行脚 only as a search form for the separate momentum word. 脚／カク and 腸／はらわた・わた remain recognition-only (**1226820, 2863260, 2863261**). The revised `kanji/肝.md` Notes adds the 胆 link and restores the original final newline.

The supplied records agree on **23 support + 16 supplementary mappings = 39**, **19 frozen reading rows**, **16 selected rows**, and **15 scheduled keys** after the shared 脅 stem collapses. 炎 gains the 肺炎 link without enabling `quizOnyomi`. The exact base had **5 errors and 72 warnings**; the candidate has **5 inherited errors and 72 warnings**, comprising **69 inherited + 3 verified alias warnings**. The three removed warnings were missing `Metadata:` lines on 店、行、足. The alias warnings do not justify rewriting primary arrays `[肝]`, `[]`, or `[足]` (JMdict **1214630 s2, 1578070 ss1–2, 1404630 s2**). The inaccurate original “69 base warnings” count is corrected in the confirmation record, not retroactively in the initial packet. The manifest binds version `dff532232c0f4032` to **10,806 runtime hashes** with no reported mismatch: **40 additions, 19 modifications, no removals**. Raw Git, LF-normalized manifest, and packet hashes are distinct. These are local candidate records, not published Main: **898** frozen records are published and **330** remain undelivered, including these ten local drafts.

## Optional

**Still optional:** Make the raw reading analyzer count only the slots left after curated selection. This would remove the misleading 膜 diagnostic without removing valid readings. The optional 胆 link from `kanji/肝.md` is implemented.

## Limits

**Unresolved beyond the pin:** The bare-word 胴 quiz offers `とう` as wrong, but the complete **1454010** family lists only `どう`. The attributed character-level トウ is not evidence that the standalone noun also reads `とう`; the kanji quiz separately filters that mutation. No lexical false grading was established, and the review does not assert universal non-attestation.

**Evidence limits:** The earlier incomplete label coverage is resolved for the supplied 46 targets, not for arbitrary pools. Access to `confirm-ledger-requiredReciprocalPairs.txt` was denied and not retried; the mapping count is supported by the separately supplied mapping lists and audit, not by inspection of that file. External evidence is attributed, not fresh reviewer retrieval: the 同胞 fetch returned only a site shell, and the 行脚 page extraction omitted its reading line, which pinned **1281900** supplies. The supplied ports, samples, and archive checks do not establish native execution, native-speaker or device acceptance, or publication approval.
