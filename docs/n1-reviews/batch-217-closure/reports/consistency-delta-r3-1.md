**B217 R3: CLEAN in the assigned scope.** The 洲 citation finding is closed; no new consistency or quiz-safety regression found on `e90c017fb2a18a4e30302bfc5f6ccf76024952da` (`b9457d5ea90bf8a2`) against R2 and public parent `ed78ce679a5b9bc2709b61c77770e6be6894be78`.

| Path | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| `kanji/洲.md` | CLEAN | CLEAN |
| `kanji/洵.md` | CLEAN | CLEAN |
| `kanji/洸.md` | CLEAN | CLEAN |
| `kanji/浩.md` | CLEAN | CLEAN |
| `kanji/淳.md` | CLEAN | CLEAN |
| `words/五大洲.md` | CLEAN | CLEAN |
| `words/洵美.md` | CLEAN | CLEAN |
| `words/洸洋.md` | CLEAN | CLEAN |
| `words/浩然.md` | CLEAN | CLEAN |
| `words/淳良.md` | CLEAN | CLEAN |
| `kanji/五.md` | CLEAN | CLEAN |
| `kanji/大.md` | CLEAN | CLEAN |
| `kanji/美.md` | CLEAN | CLEAN |
| `kanji/洋.md` | CLEAN | CLEAN |
| `kanji/然.md` | CLEAN | CLEAN |
| `kanji/良.md` | CLEAN | CLEAN |

**Reconciliation.** `kanji/洲.md:48` now links directly to the [Digital Daijisen 洲 character entry](https://kotobank.jp/word/%E6%B4%B2-526146), which I reopened and confirmed has `しゅう【洲】［漢字項目］` with `[訓] す`. It keeps the separate 州／洲 noun-spelling link. The article still explains the KANJIDIC2 classification separately; the quiz remains シュウ-only. The only other article delta is the English translation of the second 浩然 example: “a sense of ease and inner freedom” is consistent with the literary spirit sense rather than the archaic water sense, preserves the role of 安楽, and changes neither Japanese nor kana. Neither change touches front matter, cues, reading keys, exclusions, or backlinks. All 11 reciprocal mappings remain present in the supplied text. The older lint remains separately non-clean (`lint: 1`); no new lint fix or clearance is claimed.

**Optional observations.** The exact R3 淳＋圧 witness replaces the former model-only lead: the synthetic two-card selector generates 128/128 and offers あつ as wrong in 128/128 (first: `じゅん|あつ|えん|おう`). あつ is a name reading, not a valid answer to this on-reading prompt. The singleton generates nothing (128 unavailable); the 4-card no-holder, 5-card with-curated, and full 2,102-card arms all generate 128/128 with zero あつ exposure. This is a real synthetic fallback observation, not a shipped-pool blocker. The 13 inherited word sparse hits remain unchanged, including 州/す・しま and the separate-sense leads 広々/こうこう and 止す/さす; keep any selector follow-up separate from B217.

**Evidence and limits.** Firsthand: read `shared-read-list.json`, all 11 named files in full (bounded ranges for 04/18), both supplement files and both あつ files; rechecked the 洲 heading live; verified Git commit/parent/tree, signature header presence (not signer trust), manifest SHA/version, all 16 LF-normalized article hashes, and the exact two-article diff against Git. Recomputed the あつ stdout and supplement XML hashes. Compared 23 raw files byte-for-byte with R2: declarations, selected families and index, both Type TSVs, all kanji/word Reading and Meaning slices, and all three sparse TSVs; all matched. Recorded rather than rerun: selector/Type outcomes (including the current-candidate sparse bindings and the dedicated あつ witness), current canonical validator zero errors, and reciprocity zero missing/direction failures. Scoped coverage is ten complete new articles plus changed passages and direct interactions of the six retained kanji, not all historical print fragments, arbitrary pools/seeds, handset rendering/IME, import/scheduling, or publication. No edits or external posting.