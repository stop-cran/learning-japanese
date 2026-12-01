## Snapshot

`bede5541a12b65bc63977b382b0395fb8dbcce37`, against base `2064c75d27ec605f6e35f3abaa39ecab49008f7d`. No uncommitted material was reviewed. **Two word-meaning quiz pairs need fixes: 浸る / 凝る and 浸す / 沈める.** The review found no new reading-quiz defect in the modeled pools and no navigation, source-record, count, or manifest discrepancy.

## Scope

One independent reviewer, GPT-6.2 Sol (`gpt-6.2-sol`). Read all 21 shared articles in full and reviewed the actual changes to the nine reused articles. The assignment covered consistency, meaning and reading quiz safety, and scoped coverage. Standalone linguistic correctness and comprehensibility were not reviewed.

## Verdicts

**CLEAN** means no actionable defect was established within the reviewed scope.

| Article | Consistency / quiz safety | Scoped coverage | Key evidence |
|---|---|---|---|
| `kanji/泌.md` | CLEAN | CLEAN | 分泌 supports ヒツ; 泌 / 浸 is excluded. |
| `kanji/泰.md` | CLEAN | CLEAN | 安泰 supports タイ; peaceful/calm overlaps are excluded. |
| `kanji/洞.md` | CLEAN | CLEAN | 空洞 supports ドウ; the cave/cavity labels 穴 and 孔 are excluded. |
| `kanji/津.md` | CLEAN | CLEAN | 津波 supports つ; 港 is excluded from meaning choices. |
| `kanji/洪.md` | CLEAN | CLEAN | 洪水 supports コウ; reachable “harbor” is distinct from “flood; deluge.” |
| `kanji/浄.md` | CLEAN | CLEAN | 浄化 supports ジョウ; セイ remains source-only. |
| `kanji/浜.md` | CLEAN | CLEAN | 浜 supports はま; 浦 and 岸 are excluded. |
| `kanji/浦.md` | CLEAN | CLEAN | 浦 supports うら; 浜, 湾, 江, and 岸 are excluded. |
| `kanji/浪.md` | CLEAN | CLEAN | 浪費 supports ロウ; 波 is excluded. |
| `kanji/浸.md` | CLEAN | CLEAN | Both linked verbs support ひた; the modeled pools keep classical かす out of the wrong options. |
| `words/分泌.md` | CLEAN | CLEAN | Attested ぶんぴ is not a reachable wrong answer. |
| `words/安泰.md` | CLEAN | CLEAN | The four direct exclusions hold; see optional label polish below. |
| `words/津波.md` | CLEAN | CLEAN | 波 is excluded from meaning choices; なみ is wrong for the full spelling. |
| `words/洪水.md` | CLEAN | CLEAN | Full-pool meaning choices are distinct; the reverse 香水 reading issue predates this batch. |
| `words/浄化.md` | CLEAN | CLEAN | Cleaning overlaps are excluded; 強化 and 雑巾 remain distinct. |
| `words/浜.md` | CLEAN | CLEAN | Overlapping shore labels are excluded; remaining full-pool choices are distinct landforms. |
| `words/浦.md` | CLEAN | CLEAN | Shore/inlet overlaps are excluded; 裏 cannot supply a duplicate うら answer. |
| `words/浪費.md` | CLEAN | CLEAN | 無駄 and 潰す are excluded; the article distinguishes neutral 消費 from waste. |
| `words/浸す.md` | **NEEDS FIX** | CLEAN | 沈める is reachable with an overlapping literal meaning. |
| `words/浸る.md` | **NEEDS FIX** | CLEAN | 凝る is reachable with an overlapping figurative meaning. |
| `words/空洞.md` | CLEAN | CLEAN | Hole and cavity overlaps are excluded; 真空 and 空中 are distinct. |

**Reused changes:** `kanji/分.md`, `化.md`, `安.md`, `水.md`, `波.md`, `空.md`, `費.md`, `words/消費.md`, and `words/漬ける.md` are each **CLEAN** for both facets on the actual diff only. The new backlinks, citations, and comparison links match their destinations; these edits did not change quiz front matter.

## Findings

**Moderate · Meaning quiz · `words/浸る.md`, front matter and “Meaning” · High confidence.** The title “be immersed; be absorbed in” and the example `思い出に浸りました` teach figurative absorption, supported by pinned JMdict **1362570, sense 2**. The full-pool cutoff admits 凝る, displayed as “become stiff; get absorbed” (`gate-word_quiz-9.txt`, `## 浸る`). The reverse inventory also lists 浸る for the older 凝る prompt (`gate-word_quiz-20.txt`, “shown for 凝る”). Neither card excludes the other. The verbs need not be interchangeable in Japanese for both labels to be defensible in a quiz without context. Add one `quiz_exclusions` entry for the pair; the selector applies it symmetrically.

**Moderate · Meaning quiz · `words/浸す.md`, front matter and “Meaning” · High confidence in forward reachability.** The title “soak; immerse; moisten” and the `布を水に浸しました` example cover putting something into liquid; pinned JMdict **1362560, sense 1** explicitly includes immersion. 沈める, displayed as “sink; submerge something,” is at the score-7 full-pool cutoff (`gate-word_quiz-8.txt`, `## 浸す`). Submerging something is a defensible translation for the literal use, even though 浸す does not always imply complete submersion. Add a symmetric exclusion through either card. The reverse draw was not established.

**Direct exclusions and reading reachability.** The supplied `Words.kt` excerpt, lines 169–205, uses one selector for both meaning directions and applies exclusions to both target–choice and choice–choice pairs, including fallback. The archived proof covers 27 unordered pairs over 10,800 full-pool and 5,400 four-word partial-pool draws; it does not reinsert excluded choices to fill a slot. Its “before” is the draft without the new word exclusions, not the base commit. For kanji meaning, the ten inspected curated triples were distinct, and none of the 11 older cards identified as needing full-pool fallback could draw a new kanji in the supplied reverse inventory.

The native word-reading excerpt, `Words.kt` lines 256–267, seeds the used set with the correct reading and deduplicates exact strings across mutations and corpus choices before counting slots. The corrected full-pool inventory keeps 分泌’s ぶんぴ (JMdict **1583810, sense 1**) and the separately headed classical 浸す／かす out of wrong options. It also accounts for the generated/corpus `こうすい` overlap on 洪水. The reverse flag for 香水／こうずい is real in the model but drawable **both before and after** this addition. For kanji 浸, the old audit lists 貸／かす as a possible provider, but 書・学・友 fill all three wrong slots in the modeled draft pools, including Starter padded with 貸. The three new reverse 津／つ observations are name-only, not ordinary on/kun collisions.

**Navigation, sources, and accounting.** The article links and actual reused diffs support 11 principal and seven supplementary reciprocal pairs. The 21 frozen reading dispositions reconcile with 11 selected raw rows and ten distinct-stem prompts: 浸す and 浸る share ひた. All principal support spellings qualify by their pinned priority tags. The source records identify the frozen KANJIDIC2, JMdict, and KanjiVG versions. The exact-archive manifest evidence reports 10,429 verified runtime hashes with no missing or mismatched paths, 31 additions (10 kanji, 11 words, 10 strokes), nine modifications, and no removals. Content version: `9f57e64b946f067f` → `dc43ca2ac9714643`. Delivery remains **798/1,228**: 792 N1 additions and six N2 placements. Of 430 undelivered, ten are local drafts and 420 are not started. The retained lint errors match the base; they are not new article defects.

**Consequential unresolved claims:** None beyond the evidence boundaries below. The two meaning collisions are demonstrated in the reviewed model, not merely suspected from matching English words.

## Optional

Qualify 厳重’s “secure” as “tightly guarded” or “under strict security.” It was sampled for 安泰 and is reachable in reverse, but the complete labels distinguish strict precautions from an enduring secure condition (`words/安泰.md`, “Meaning”; JMdict **1154070, sense 1**). This is label polish, not a claim that the words are synonyms. For source traceability, `kanji/洞.md` could point more precisely to Digital Daijisen’s **仙洞** heading; the scan’s missing JMdict ID does not invalidate the article’s explicit Daijisen attribution. Likewise, `kanji/津.md` cites **興味津々**, JMdict **1591690, sense 1**; the scanner’s extracted `津々` does not independently require another entry.

## Limits

The review used pinned entry extracts and attributed external-source observations. A fresh fetch of the cited Digital Daijisen 浸る page was denied, so no live dictionary verification is claimed. Older distractor labels are attested here by the supplied card and option extracts, not by independently fetched entries. I inspected the Kotlin excerpts, archived proof outputs, and relevant gate slices; I did not rerun the ports, recompute hashes, or exhaustively audit every older card or possible smaller stack. There was no native execution, device or native-speaker verification, or publication acceptance. The release ZIP gates and Android #147 remain separate.
