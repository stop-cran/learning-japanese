**Snapshot:** `dc3e6fc52425675cde4a7d0988366d3dfa035d3a`, compared with `ca64fc0165745e9fd963a64349a2b67b19624573`. No uncommitted material was identified in the packet.

**Scope:** Blind, read-only review by GPT-6.2 Sol of consistency, meaning and reading quiz safety, and scoped coverage. I read all 18 new articles, all ten reused articles and their exact diff, the 120 pinned JMdict families, and the available source, option, and manifest records. Linguistic correctness and comprehensibility were not separately reviewed.

**Verdicts:** No ambiguous answer was established in the inspected quiz choices. One navigation defect and one packet-accounting discrepancy need correction. `UNVERIFIED` below is limited to independent confirmation of the cited external reading, not whether that reading appears as a wrong option.

| Article | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| `kanji/槽.md` | CLEAN — ソウ selected; ふね recognition-only | CLEAN |
| `kanji/欺.md` | CLEAN — 偽 excluded; キ not drawn in the inspected full pool | CLEAN |
| `kanji/款.md` | CLEAN — 条 and 項 excluded; curated labels distinct | CLEAN |
| `kanji/殉.md` | CLEAN — death/following exclusions in place; duplicate じゅん skipped | CLEAN |
| `kanji/殖.md` | CLEAN — qualifying 殖える example under the stable 増える identity | CLEAN |
| `kanji/殴.md` | CLEAN — qualifying 殴る example under the stable なぐる identity | CLEAN |
| `kanji/江.md` | CLEAN — river/bay exclusions; え supported by 江戸 | CLEAN |
| `kanji/没.md` | UNVERIFIED — external にちもつ citation only; ボツ selection supported | CLEAN |
| `kanji/沼.md` | CLEAN — 池・沢・湖 excluded at kanji level | CLEAN |
| `kanji/沿.md` | CLEAN — そ.う selected; -ぞ.い kept separate | CLEAN |
| `words/日没.md` | NEEDS FIX — missing 日の出 link; external にちもつ confirmation also unresolved | CLEAN |
| `words/欺く.md` | CLEAN — だます blocked both ways; no reading collision found | CLEAN |
| `words/殉職.md` | CLEAN — general death choices blocked; 就職 is a distinct reading distractor | CLEAN |
| `words/水槽.md` | UNVERIFIED — external みずぶね citation only; not a reachable wrong key in the inspected pool | CLEAN |
| `words/江戸.md` | CLEAN — 東京 blocked both ways; city and metropolis distinguished | CLEAN |
| `words/沼.md` | CLEAN — 池 blocked; reachable 湖 label remains distinct | CLEAN |
| `words/沿う.md` | CLEAN — four direct exclusions; identical `そう` string cannot become a duplicate option | CLEAN |
| `words/約款.md` | CLEAN — contractual overlaps blocked; reachable labels are distinct | CLEAN |

**Reused deltas:** `kanji/戸.md`, `日.md`, `水.md`, `約.md`, `職.md` and `words/だます.md`, `なぐる.md`, `増える.md`, `日の入り.md`, `東京.md` are each **CLEAN / CLEAN** for the changed passages. The four inherited reading-row omissions in 約 and 職 are not regressions.

**Findings**

- **Minor · navigation · `words/日没.md:28` · high confidence.** “日の出 (ひので), sunrise, contrasts with sunset” leaves the existing `words/日の出.md` unlinked, unlike the neighboring comparisons. Link it as `[日の出](日の出.md)`. `local-proofs.json` lists the existing card, and JMdict **1463800 sense 1** explicitly pairs 日の入り with 日の出.
- **Minor · packet accounting · `snapshot.txt`, lint summary · high confidence.** “Retains … 55 old warnings” conflates base and draft. `local-proofs.json` lists four removed baseline warnings (`Metadata:` on 日・水・約・職): **55 base, 51 retained**, separate from the two qualified new spelling-reuse warnings. The four inherited omissions remain.
- **Unresolved · external source confirmation.** `words/水槽.md` and `words/日没.md`, **Distinctive meaning**, and `kanji/没.md`, **モツ** row: the packet reports Digital Daijisen’s **みず‐ぶね【水船】 sense 2** permitting 水槽, not its boat sense, and a separate **にち‐もつ【日▽没】** heading. The live fetches were denied. JMdict **1371800 senses 1–2** and **1464450 sense 1** establish the selected readings, not those alternatives. Both alternatives are absent from the exact modeled wrong-key sets, so this is not a demonstrated quiz defect.

**Quiz and integration evidence:** The supplied Kotlin at `7b547e97…`, `Words.kt:169–199`, checks exclusions in both directions and between selected distractors. All 16 declared word pairs stayed out in both target roles in the supplied checks; the four-word pools left a slot empty rather than restoring an exclusion. The printed cutoff is not exact: `条件` reached `事件` (“incident; case”) outside it, without introducing a competing meaning. Likewise, `沼` and `湖` can co-occur in both target roles, but “swamp; marshy pond” and “lake” are distinct in JMdict **1350010 sense 1** and **1267280 sense 1**.

`Words.kt:256–267` deduplicates exact reading strings **before** filling slots: 水稲 and 水筒 supply one `すいとう` option, not two. The reverse reading records did not show a newly drawable attested answer for the tested old targets. The kanji gate’s curated meaning labels were distinct, and none of the new cards reached the eleven listed reverse fallback targets.

The diff and manifest records reconcile **15 reciprocal kanji–word pairs**, **23 frozen reading dispositions**, and **10 selected keys**. `manifest-1.txt` and `manifest-delta-1.txt` bind the snapshot to content version `87a0df818a23207d`: **28 additions** (18 articles, 10 strokes), **10 modifications**, no removals, and **10,398** reported matching runtime hashes. Publication accounting remains **788/1,228 delivered**; the **440 absent** include these ten local drafts.

**Optional:** Add JMdict **1440810 sense 1** to the 添う note in `kanji/沿.md:43`; **1176700 sense 3**, already cited, supports the narrower claim. Explicitly record whether the older 沼 reading `ぬ` reported in the external notes is outside the reading inventory; it is not among the printed reachable word keys.

**Limits:** Four reverse word-gate shards (`5–7`, `9`), the standalone lint and reading-exposure gates, and two inherited port extracts were inaccessible. The report uses the readable reverse rows, exact source excerpts, and supplied proofs; it does not certify every pool or every reverse pairing. External dictionary observations are packet paraphrases, not fresh source reads. I did not recompute archive hashes or run the app; no native-speaker, Android/device, or publication verification is claimed.
