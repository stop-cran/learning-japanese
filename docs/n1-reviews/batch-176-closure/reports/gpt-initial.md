**Snapshot:** `5e5aa3476b37e5464d649ecbb3e72e133636a4a0`, against `2669fda9206efe12aac2e969ec122f90425c28d1`. No uncommitted changes included. **Needs fix:** three reachable meaning-quiz pairs can reject defensible translations. No new reading-quiz collision was established in the supplied pools.

**Scope:** Independent, blind, read-only review by GPT-6.2 Sol of all 21 new articles and the seven reused deltas. Reviewed consistency, meaning and reading quiz safety, and scoped coverage, including navigation, source records, counts, and manifest integration. General linguistic correctness and comprehensibility were not separately reviewed.

**Verdicts:** Scoped coverage is **CLEAN** for each article below: the findings concern quiz choices, navigation, or source and format consistency, not missing instruction within the articles’ stated teaching scope.

| New kanji card | Consistency / quiz | New word card | Consistency / quiz |
|---|---|---|---|
| `枠` | CLEAN | `枠` | NEEDS FIX |
| `枢` | NEEDS FIX | `中枢` | CLEAN |
| `某` | NEEDS FIX | `某` | NEEDS FIX |
| `核` | CLEAN | `核` | NEEDS FIX |
| `栽` | CLEAN | `栽培` | UNVERIFIED |
| `桟` | CLEAN | `桟橋` | NEEDS FIX |
| `棄` | CLEAN | `廃棄` | NEEDS FIX |
| `棟` | CLEAN | `棟` | NEEDS FIX |
| `棺` | CLEAN | `棺` | NEEDS FIX |
| `楼` | NEEDS FIX | `鐘楼` | CLEAN |
| — | — | `病棟` | NEEDS FIX |

The reviewed deltas in `kanji/中.md`, `培.md`, `廃.md`, `橋.md`, `病.md`, `鐘.md`, and `words/捨てる.md` are each **CLEAN** on both assigned axes. The 17 required reciprocal pairs are present. `棄てる` remains a recognition-only spelling (JMdict **1322320**, sense 1); `鐘` links both attested `鐘楼` readings (**1352040**, sense 1) to the same article without changing its metadata or `quizOnyomi: []`.

**Findings**

1. **Moderate · Meaning quiz · `words/枠.md` · High confidence.** Meaning teaches “Please write your name inside the box”; JMdict **1562610**, sense 2, explicitly gives “border; box.” The exclusion list omits **箱 — “box; case”**, drawable at the score-5 cutoff (`gate-word_quiz-3.txt`). The reverse target also draws **枠 — “frame; allotted limit”** (`gate-word_quiz-26.txt`). The prose distinguishes an outlined field from a container, but the bare Japanese-to-English prompt does not. Add a direct `箱` exclusion or disambiguate the labels, then recheck both target orientations.
2. **Moderate · Meaning quiz · `words/棟.md` · High confidence.** “This article selects むね and the roof-ridge sense” is a reasonable teaching scope, but the quiz shows bare `棟`. JMdict **1448350**, sense 2, also gives “back of a sword” for **the same reading**. The only authored exclusion is `軒`; **峰 — “mountain peak; back of a blade”** is drawable at the score-5 cutoff (`gate-word_quiz-8/9.txt`). Add a direct `峰` exclusion. The article need not teach the sword sense to avoid penalizing it.
3. **Moderate · Meaning quiz · `words/廃棄.md` · Medium confidence.** Distinctive meaning explicitly teaches “ending a treaty’s force.” JMdict **1472030**, sense 2, supports annulment and abrogation; the supplied Digital Daijisen observation for `はい‐き【廃棄】` identifies treaty termination. **終了 — “ending; termination”** appears in the modeled wrong-answer draws (`meaning-pair-checks-2.txt`), and the reverse target can draw **廃棄 — “disposal; scrapping; annulment”** (`gate-word_quiz-31.txt`). The two Japanese words are not generally interchangeable, but the unqualified English distractor can describe the taught legal sense. Exclude the pair or narrow the labels.
4. **Minor · Navigation · High confidence.** Link these existing cards where the articles substantively introduce or contrast them: `words/病棟.md`, “外科 (げか) means surgery or the surgical department” (JMdict **1203380**, senses 1–2; card in `gate-word_quiz-8.txt`); `words/某.md` and the `それがし` row in `kanji/某.md`, the contrast with **私** (**1519690**, sense 2, and **1519700**, sense 2; `labels-1/2.txt`); `words/桟橋.md`, “岸 (きし), ‘shore’”; and `words/棺.md`, “墓 (はか), ‘grave’.” The last two are navigation findings, supported by the actual **岸 — “shore; riverbank”** and **墓 — “grave; tomb”** card labels in `gate-word_quiz-2.txt` and `gate-word_quiz-1.txt`.
5. **Minor · Source consistency · `words/核.md` · High confidence.** “核 can also abbreviate nuclear weapons, as in 核兵器” uses the full compound to illustrate the standalone use. JMdict **1205510**, sense 3, supports standalone `核`; **1205700**, sense 1, supports `核兵器`. Cite sense 3 and identify the compound as related, not as the example. The Dictionary line lists only senses 2, 4, and 5; add sense 1 for the fruit-stone claim and avoid “older” unless the chronology is sourced.
6. **Minor · Reading-row format · `kanji/枢.md` and `kanji/楼.md` · High confidence on the omission.** The `からくり` and `たかどの` rows transparently state that no exact lexical examples were verified, but `format.txt` requires a real example for each metadata kun reading. JMdict **1003010** does not list `枢`; **1809380**, sense 1, has `高殿`, not `楼`. The frozen character records support retaining the readings, not inventing lexical examples. Supply attested examples or explicitly document a source-only exception; keep both readings out of practice.

**Unresolved · Meaning quiz · `words/栽培.md`.** **栽培 — “cultivation; growing crops”** and **育苗 — “seedling raising”** are drawable for each other above the cutoff, at score 9 (`gate-word_quiz-4/29.txt`). JMdict **1294910**, sense 1, supports “cultivation.” The packet does not establish whether the broad label is a defensible translation for bare `育苗`, rather than merely describing a broader activity. Check the exact `育苗` entry and resolve the label distinction or exclude the pair; reachability is established, ambiguity is not.

**Batch checks:** The supplied Android `Words.kt` excerpt at `7b547e97af1ed611681a2ae58f92f34ddc352f8e`, lines 169–206, applies direct exclusions in either target orientation and against already chosen distractors, including fallback. The modeled checks covered 29 unique authored pairs in 11,600 full-pool and 5,800 four-word partial-pool draws; the partial pools left a slot empty rather than restoring an exclusion. The counterfactual removes authored exclusions; it is not the Git base. The ten new kanji’s displayed meaning choices were distinct in sense, and none was drawable for the 11 inspected legacy kanji fallback targets.

The native word-reading excerpt, lines 256–267, deduplicates **exact strings**, not all valid readings. None of the 11 new targets’ modeled wrong keys matched a supplied attested alternative: examples include `桟橋/さんきょう`, `棺/ひつぎ`, and `鐘楼/しゅろう`. The 11 reverse attested checks found no newly drawable key; `卯/ぼう` and `鵬/ぼう` were already drawable at base. The kanji reading checks exercised actual fallback, including `桟` after all curated reading choices were rejected; `棟/かしら` was not drawable in the supplied production or bounded small-pool checks.

Source accounting reconciles **21 frozen reading dispositions: 11 selected** (9 on, 2 kun) and **10 recognition-only**, with qualifying priority tags for every selected spelling and no exception. The 1,228-addition tally is **778 delivered** (772 N1 and 6 N2 placements) plus **450 absent** (10 local drafts and 440 not started). `manifest-1.txt` and `manifest-delta-1.txt` report content version `1c86ab3c8371ddab` → `dc795d7f8d1270c4`, 10,370 verified runtime hashes with no missing or mismatched paths, 31 additions (10 kanji, 11 words, 10 strokes), seven modifications, and zero removals. The ten stroke hashes agree with the source record.

**Optional:** Remove one mirrored `枢`/`核` exclusion declaration; either declaration already protects both orientations. Keep the explicit mixed-reading explanation for `桟橋`; the repository’s coarse `type` list has no dedicated mixed category.

**Limits:** Inspected the pinned JMdict extracts directly. Kanjipedia and Digital Daijisen evidence was limited to attributed packet observations; attempted public fetches did not yield fresh verification. The supplied archive hashes were not independently recomputed. The fallback and reverse inventories are bounded models, not exhaustive checks of future pools. The retained `病/ヘイ` omission and 16 legacy lint warnings are outside the changed passages. No Android execution, device or rendering check, native-speaker review, stroke-geometry review, or deployment verification was performed.
