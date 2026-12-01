**Snapshot:** `7ec982034f0d9b1e8add4c90f83921eb867cc336`, base `3928f407940dfaadea158200456a35d40ca327c9`. The packet represents local pre-publication drafts; no additional working-tree changes were supplied. The modeled meaning quiz can offer defensible wrong answers for **把握** and **扶養**. No reading collision was established in the supported pools. Manifest integration remains unverified.

**Scope:** Independent, blind, read-only review by GPT-6.2 Sol. I read all 20 new articles and the actual changes and complete after-text for all nine reused articles. I checked consistency, scoped coverage, navigation, sources, counts, and the supplied forward and reverse quiz choices. General linguistic correctness and comprehensibility were not assigned.

**Verdicts:** For all ten new **kanji** cards, the curated meaning choices and modeled forward reading choices are **CLEAN**; reverse kanji choice safety is **UNVERIFIED**. The word verdicts below cover consistency and quiz safety on the supplied paths. Scoped coverage is **CLEAN** for both articles in every row.

| Kanji and selected keys | Word and JMdict evidence | Word verdict | Scoped coverage |
|---|---|---|---|
| 戒 — カイ | 警戒 — 1252310 s1 | CLEAN | Vigilance vs. warning; いまし.める retained for recognition. |
| 戯 — ギ | 戯曲 — 1225010 s1 | CLEAN | Script vs. performance; Chinese-opera sense out of scope; 悪戯 is recognition only. |
| 扉 — とびら | 扉 — 1483380 s1–2 | CLEAN | Door and title page; ヒ retained but not quizzed. |
| 扶 — フ | 扶養 — 1496990 s1 | NEEDS FIX | Supporting a dependent vs. general aid; rare 扶ける spelling identified. |
| 抄 — ショウ | 抄本 — 1349540 s1 | CLEAN | Excerpt or partial copy vs. full 謄本. |
| 把 — ハ | 把握 — 1470910 s1 | NEEDS FIX | Grasping a situation, the two vowel beats in はあく, and the separate counter use of 把. |
| 抑 — ヨク | 抑制 — 1547290 s1 | NEEDS FIX | Curbing vs. setting a limit; おさ.える remains recognition only. |
| 披 — ヒ | 披露 — 1483490 s1 | CLEAN | Showing or unveiling vs. exposing a secret; 疲労 homophone distinguished. |
| 抹 — マツ | 抹茶 — 1525220 s1 | CLEAN | マツ + チャ → まっちゃ; matcha distinguished from tea in general. |
| 露 — ロ, ロウ | 暴露 — 1601280 s1 | CLEAN | Separate examples for both on-readings; つゆ retained; 暴露/曝露 not presented as freely interchangeable. |

For the **reused changes**, `kanji/{曲,養,制,茶,警,暴}.md` and `words/悪戯.md` are **CLEAN**. `kanji/{本,握}.md` **NEED FIX** for citation provenance only. Scoped coverage is **CLEAN** for all nine changes; none alters quiz metadata. I matched all **20 reciprocal pairs** in the text: 11 reading-support links, one recognition-only link, and eight links to reused kanji. All **21 reading dispositions** and **11 selected keys** match the front matter and supporting examples. 悪戯’s `いたずら` is a whole-word reading, not a reading of 戯 (JMdict 1151580, reading tag and s1).

The counts reconcile: **722 N1 + 6 N2 = 728** delivered out of **1,228** scoped additions from **1,232** original members; the **500** undelivered are **10** local drafts and **490** not started (`sources-1.txt`, `quiz-2.txt`). These are recorded counts, not a publication receipt. The source record separates the frozen **2026-11-02 KANJIDIC2** metadata from the **2026-12-01 JMdict** pin. The reported agreement covers **420 saved projections across 141 entry families**, not byte identity or fields omitted from those projections.

**Findings:**

1. **Moderate · Meaning quiz · `words/把握.md` and `words/抑制.md`, `title` and `quiz_exclusions` — high confidence.** A bare 把握 prompt can draw 抑制’s **“restraint; control”**, and the English 抑制 prompt can draw 把握 in return (`gate-word-options-5.txt`, `-7.txt`, score 7). The **“control”** branch is supported for both by JMdict 1470910 s1 and 1547290 s1; 把握’s *Meaning* explicitly says “a physical grip or control.” The same branch creates a reverse case on the existing 支配 prompt, **“rule; domination; control”** (`comparison-5.txt`, JMdict 1310270 s1 and s3; `gate-word-options-15.txt`, score 5, tie of 396). Exclude 把握 from both pairings, or narrow the competing labels and recheck both directions. The defect is in the choices, not a claim that the Japanese words are interchangeable.
2. **Minor · Meaning quiz · `words/扶養.md`, `quiz_exclusions` — medium confidence.** A bare 扶養 prompt can draw 応援 **“support; cheering”** or 維持 **“maintenance; preservation”** at the last-slot score (`gate-word-options-2.txt`–`-4.txt`). JMdict 1496990 s1 licenses **“support”** and **“maintenance”** in the dependent-support sense taught in *Meaning*. The first branch of either displayed label can therefore fit even though cheering and preservation do not. Keep **“supporting dependents”** as the target and exclude those two choices; this finding is limited to Japanese-to-English.
3. **Minor · Source records · high confidence.** In `kanji/握.md`’s citation block, the diff inserts **“Word pairs: JMdict … 1470910.”** between **“Metadata: KANJIDIC2,”** and **“2026-11-02 snapshot.”** Keep the date next to KANJIDIC2. In `kanji/本.md`, the added Word pairs list cites **1755110** alongside a *Readings* row that labels `山本 やまもと` a **surname**. The retained JMdict entry’s s1 is **“foot/base of a mountain,”** not a surname (`families-5.txt`). Cite a names source for that example or remove the mismatched citation. The new 抄本 backlink is supported by 1349540 s1.

**Optional:** Consolidate duplicate citations in the reused cards and redundant mirrored exclusions such as 披↔露 where one side already blocks the pair. Reachability alone did not establish a defect for 警戒 vs. 防止 (**vigilance** vs. **prevention**, JMdict 1252310 s1 and 1520380 s1), or 披露 vs. 通知 (**presenting or unveiling** vs. **notice or notification**, JMdict 1483490 s1 and the printed 通知 label).

**Limits:** The word port enumerates **1,467 reverse meaning pairs** and **75 reverse reading pairs**. I inspected the choices, not just the error total. For example, 披露/暴露 are blocked in meaning but their distinct readings can serve as reading distractors. In kanji reading, 扉 reaches `とら`, and 披 reaches `ひつ`/`ひん` after `ひ` is discarded. The exposure port shows no non-name collision in N1/All or the modeled Starter pools; the additional-holder cases for 露’s `や`/`ゆ` are name-only. The kanji meaning gate names 11 legacy fallback prompts but does not print their resulting options, and the packet does not establish reverse kanji reading choices.

**Manifest integration is UNVERIFIED:** the packet has no generated `manifest.json`, manifest diff, or loader output. The 20 reciprocal links were checked in Markdown, not in the app. I used the supplied extracts without recomputing hashes. The cited live Daijisen page for 把握 was unavailable to fetch; no live dictionary page was verified. No native-speaker, phone, or Android verification was performed.
