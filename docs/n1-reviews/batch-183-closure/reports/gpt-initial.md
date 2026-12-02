**Snapshot:** `7494731a691542437e17377886a93fb8e5a0c984` against `fdca8eea714f51db318e1b7909c4eb8d698dccea`. Committed draft only; no uncommitted changes included. **One demonstrated consistency defect; batch-wide quiz safety remains unverified.** The current `盲` reading warning is not a drawable collision in the inspected pools.

**Scope:** One blind, read-only review by GPT-6.2 Sol (`gpt-6.2-sol`). Read all 28 new articles, both `changed-*` files, and all four `reused-*` files completely. Reviewed consistency, meaning and reading quiz safety, navigation, source records, counts, manifest integration, and scoped coverage. General linguistic correctness and comprehensibility were not reviewed.

**Verdicts:** **C** = CLEAN within the inspected scope; **F** = NEEDS FIX; **U** = UNVERIFIED. For the new kanji, **U** concerns the unavailable reverse and partial meaning evidence, not the direct exclusions or the current reading paths checked. For the new words marked **U**, the reading proof was available, but the meaning-label coverage was incomplete.

| Article | Consistency / quiz | Scoped coverage | Basis |
|---|---|---|---|
| `kanji/癒.md` | U | C | ユ supported; two native words and two いやす spelling boundaries kept distinct. |
| `kanji/皇.md` | U | C | コウ and オウ supported; 天皇 does not introduce ノウ. |
| `kanji/盟.md` | U | C | メイ selected; 盟う points to canonical 誓う for recognition. |
| `kanji/盲.md` | U | C | モウ selected; sensitive めくら is recognition-only; ボウ cannot enter the inspected current reading pools. |
| `kanji/眉.md` | U | C | ビ and まゆ selected; 眉間 supports recognition-only ミ. |
| `kanji/眼.md` | U | C | ガン・ゲン・まなこ selected; め and whole-word めがね kept separate. |
| `kanji/睦.md` | U | C | 親睦 supports ボク; no modern example asserted for モク. |
| `kanji/瞭.md` | U | C | リョウ uses fallback; the text distinguishes frozen あきらか from written 瞭らか. |
| `kanji/矯.md` | U | C | キョウ selected; the recognition row covers bending into shape as well as straightening. |
| `kanji/硝.md` | U | C | ショウ supported; 硝子/ガラス is not divided into character readings. |
| `words/加盟.md` | U | C | Membership distinguished from participation; both direct exclusions present. |
| `words/同盟.md` | U | C | Alliance distinguished from joining; three direct exclusions present. |
| `words/明瞭.md` | U | C | Clarity contrasts are explicit without treating them as absolute. |
| `words/治癒.md` | C | C | Inspected labels distinguish healing from rest, diagnosis, and adhesion; direct overlap excluded. |
| `words/焦眉.md` | U | C | The の expressions anchor the urgency sense; see the reused-card defect below. |
| `words/癒着.md` | C | C | Inspected labels distinguish adhesion and collusion from healing and friendship. |
| `words/皇子.md` | U | C | 王子 excluded; みこ is not a reachable wrong reading in the modeled pool. |
| `words/皇帝.md` | U | C | 天皇・王・国王 excluded; sampled evidence did not cover the whole tied tier. |
| `words/盲導犬.md` | U | C | Assistance role and モウ reading are explicit. |
| `words/盲点.md` | U | C | Retinal and figurative senses separated; three weakness-related exclusions present. |
| `words/眉.md` | U | C | まゆ taught; old まみえ is not a reachable wrong reading in the modeled pool. |
| `words/眼.md` | U | C | まなこ taught; 目・瞳 excluded; め and がん are not reachable wrong readings in the modeled pool. |
| `words/眼科.md` | U | C | Specialty and department uses distinguished from the practitioner and homophone. |
| `words/矯正.md` | U | C | 修正・直す excluded; 強制 distinguished by meaning. |
| `words/硝煙.md` | U | C | Generic 煙 excluded; smoke distinguished from the shot or weapon. |
| `words/硝酸.md` | U | C | Substance distinguished from nitrate salts and saltpeter. |
| `words/親睦.md` | U | C | Four friendship-related exclusions; noun and gathering uses covered. |
| `words/開眼.md` | U | C | The reading restrictions are taught; かいがん is not a reachable wrong reading in the modeled pool. |

**Changed passages only:** `kanji/焦.md` **F/C**. `kanji/{加,同,天,子,導,帝,明,正,治,点,煙,犬,目,着,科,親,酸,開}.md` and `words/{ガラス,天皇,目,眼鏡,誓う}.md` are each **C/C** for their changes, not for inherited material or unchecked quiz paths.

**Findings**

- **Minor · demonstrated consistency defect · `kanji/焦.md`, “Common words” and “Notes.”** The new `[焦眉] … しょうび — pressing urgency` row makes “The other kanji in the common words is [点] … in 焦点” false. `words/焦眉.md`, “How the kanji combine,” identifies 眉 as the second character; pinned JMdict **1656690, sense 1** verifies 焦眉/しょうび, “emergency; urgency; imminence.” Name both 点 in 焦点 and 眉 in 焦眉, or narrow the note to 焦点. **High confidence.**
- **Consequential unresolved · meaning quiz safety.** The **19 kanji and 28 word exclusion pairs** are symmetric in the inspected selectors, including after fallback and in either word direction. For example, `皇帝` (“emperor”) cannot face `天皇` (“Emperor of Japan”), and `眼` (“eye; eyeball”) cannot face `目` (“eye”). `Words.kt` uses the same IDs in both directions but renders English titles forward and Japanese spelling plus kana in reverse. The actual kanji labels in `gate-quiz_safety.txt` and the available word tiers were distinct on the paths reviewed. That does **not** close the semantic audit: `meaning-reach-45.txt` shows sampled IDs outside 開眼’s five modeled IDs, and I could not resolve the complete label set or inspect the raw reverse kanji cases. Review those actual labels before signing off; neither an inventory match nor an unavailable row establishes a collision.
- **Reading warning resolved for the inspected current pools · `kanji/盲.md`, `distractors` and “Notes.”** The old diagnostic reports ボウ, an outside-table reading in the supplied Kanjipedia observation. The actual builder fills all three slots from 目 (モク/ボク), 日 (ニチ/ジツ), and 白 (ハク/ビャク). All eight combinations are valid and distinct, leaving no fallback slot in N1, All, or padded Starter with those cards present. The three-state probe source distinguishes the initial full-pool hits, 14 one-holder hits after the first correction, and zero after the final correction; the raw case logs were unavailable. Separately, JMdict **1584760, sense 1** marks 盲/めくら sensitive, and `quizKunyomi: []` keeps it out of practice. For word readings, the exact fallback proof also leaves out `開眼`’s かいがん: JMdict **1202590, sense 3** restricts eyesight to that reading, **sense 4** restricts consecration to かいげん, and **senses 1–2** prefer rather than require かいげん. The reverse `仮名`/かめい check is unchanged and not drawable in that proof.
- **Integration reconciles.** The source records and cards agree on **26 frozen reading rows and 14 selected card-scoped keys**. The batch audit records **45 reciprocal pairs**, including two existing activations; the changed passages preserve all five canonical reused identities. In particular, JMdict **1604890 s1 / 2662230 s1** separates 眼/め from 眼/まなこ, **1381210 s1** supports 盟う under 誓う, and **1040380 s1 / 1577670 s1** support whole-word ガラス and めがね. The manifest records **38 added runtime paths** (28 articles and 10 strokes), **24 modified**, none removed, and **10,613 verified runtime hashes**; the exact package record totals **10,614 files** including the manifest. Publication remains **848/1,228** (842 N1, six N2); the ten drafts are part of the 380 undelivered. New-article lint is clean in the supplied record; the 24 legacy errors are unchanged, with 80 warnings remaining.

**Optional:** Link 皇帝 at its first explanatory mention in `kanji/帝.md`; the Common words link already works. Mark the retained reading-options `HIT` as approximate in its own output so it cannot be mistaken for an actual draw.

**Limits:** Some label shards, reverse and partial kanji proof files, and the raw three-state logs were denied without interactive approval. Public dictionary fetches were also denied; character-entry observations above are supplied evidence, not fresh checks. I did not rerun or rehash the packet, inspect every dictionary family or label, or verify native execution, phone behavior, or future pools.
