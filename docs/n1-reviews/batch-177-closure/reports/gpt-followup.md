**Snapshot:** B177 `cfc7bf0dc799106ad0c9a4b7e74d8421458232df`, compared with `dc3e6fc52425675cde4a7d0988366d3dfa035d3a`; committed content only. **No actionable defect or consequential unresolved claim remains in the assigned facets on the supplied evidence.**

**Scope:** GPT-6.2 Sol. Read all `confirm-*` exhibits, including the six revised articles, their actual diff, and all eight recovered `confirm-original-*` files. Reviewed consistency, meaning and reading quiz safety, navigation, source records, counts, manifest integration, and scoped coverage. General linguistic correctness and comprehensibility were not separately reviewed.

**Verdicts**

| Revised article | Consistency / quiz safety | Scoped coverage | Evidence |
|---|---|---|---|
| `kanji/江.md` | CLEAN | CLEAN | Meaning, Readings, and Notes distinguish 江 `え` “inlet; bay” (JMdict 1279860 sense 1), archaic standalone 江 `こう` (2229860 sense 1), and the whole compound 長江 (1623070 senses 1–2). |
| `kanji/没.md` | CLEAN | CLEAN | The new Meaning passage cites death and absence (1521960 senses 1, 3) and dying and confiscation (2013080 senses 2, 4). The reading table retains the 沈む link and keeps the uncommon readings recognition-only. |
| `kanji/沿.md` | CLEAN | CLEAN | Notes distinguish 沿 `そ` plus kana `う` from suffix `ぞい`; the selected reading and exclusions are unchanged. |
| `words/日没.md` | CLEAN | CLEAN | The sunrise contrast now links to 日の出. JMdict 1464450 sense 1 still supports the selected `にちぼつ`; the alternative is recognition-only. |
| `words/欺く.md` | CLEAN | CLEAN | The revised passages distinguish active `客を` from passive `見た目に` and illustrate the comparison construction with `昼をも欺く月光` (JMdict 1225420 sense 2 and the supplied Digital Daijisen sense 2). |
| `words/沿う.md` | CLEAN | CLEAN | `期待に沿う結果になりました` illustrates meeting expectations, distinct from following a route or plan (JMdict 1176700 senses 1–3). |

`words/水槽.md` is now **CLEAN** on the supplied source evidence. The other eleven unchanged new articles and ten reused deltas retain their original **CLEAN** verdicts in both assigned facets.

**Findings**

- **Resolved — navigation.** `words/日没.md:28` now links `[日の出](日の出.md)` at the substantive contrast. The existing target reads `ひので`; the newly included complete JMdict family 1463790, sense 1, gives “sunrise” and names 日の入り as its antonym. The source inventory grows from 120 to **121 complete families**.
- **Resolved on supplied author evidence — alternative readings.** Digital Daijisen’s `みずぶね` entry licenses 水槽 in sense 2 for water or live-fish containers, not the boat sense. Its separate `にちもつ` heading supports the recognition note in `words/日没.md` and `kanji/没.md`; the 六時 context does not establish a six-o’clock gloss. Neither alternative is a reachable wrong key in the supplied exact word-reading model.
- **Withdrawn — lint accounting.** The arrays give **59 base warnings − 4 removed metadata warnings = 55 retained; + 2 qualified spelling-reuse warnings = 57 total**. The original snapshot’s 55 was correct. The two additions are supported by 殖える (1602440 sense 1) and 殴る (1181390 sense 1), without changing the reused cards’ written-kanji arrays. The four inherited reading-row errors remain; none is new.
- **No quiz regression found.** All six metadata blocks and modeled choices are unchanged. `Words.kt:169–199` applies symmetric meaning exclusions to the target and between distractors; all 16 declared word pairs stayed excluded in both directions in the supplied full- and partial-pool draws. In the inspected fallback and reverse labels, 沼 “swamp; marshy pond” and 湖 “lake” can reach each other but remain distinct (1350010 sense 1; 1267280 sense 1). `Words.kt:256–267` deduplicates reading strings before filling slots, so the two providers of `すいとう` cannot occupy two slots; the reverse checks for 姓・左右・草 did not newly reach `そう`. The equality record retains one extra note-location warning because 沈 moved to the reading table, one substring-only `没す` observation inside sourced `没する`, and changed lint ordering—not changed quiz results or a second lexical example.
- **Counts and manifest agree.** The batch remains 10 new kanji, 8 new words, 10 reused edits, 15 reciprocal link pairs, and 23 reading dispositions with 10 curated keys and no source-only keys offered. Comparing the exact manifest records, only the six revised article hashes changed from the review snapshot. Relative to the batch base, the manifest has 28 added paths (18 articles and 10 strokes), 10 modified, and none removed. The committed-archive record reports 10,398 verified runtime hashes with no mismatch, content version `9f57e64b946f067f`, and manifest SHA-256 `743566950e4d3e3f13b8693f40bd2aa0fe36321b8b507ccc5b90992231d0419c`.

**Optional:** Cite JMdict 1440810 sense 1 directly for 添う in `kanji/沿.md`; 1176700 sense 3 already supports the note. Document how the quiz inventory treats older/bound 沼 `ぬ`; it is absent from the printed reachable wrong keys.

**Limits:** The eight original local read failures were out-of-packet path errors; the in-packet copies were read in this confirmation. The earlier web fetches were denied, and I did not independently refetch the author’s dictionary rechecks. Quiz conclusions are bounded to the inspected source, models, pools, and reverse targets. No native-speaker, Android/device, or publication verification is claimed.
