**B222 `fullread-r3` final consistency/quiz-safety review: CLEAN within the assigned scope.** F1, F2 and F1-R are resolved; no additional actionable finding emerged from the complete shared-packet reread. Actual model: **GPT-6.1 Sol (`gpt-6.1-sol`)**.

Candidate: `a123edea489cca5eab052c24509e7952289e4a9b`; sole parent: `6b216f6467b5a6922f0a040dabd8bd0c36be4ef2`; tree: `3c4348049c74c68dc32ae7169329e674d71c79a6`; content version: `f40427f1aed817b1`.

### Per-path verdicts

“Scoped coverage” means B222’s required article shape, selected-reading support and declared direct interactions—not whole-N1 completion or independent app/device acceptance. The six retained article verdicts cover changed passages and their direct interactions; the ledger verdict covers the sampled batch declarations, changed passages and accounting, not unrelated historical assertions.

| Repository-relative path | Assigned facet | Scoped coverage |
|---|---|---|
| `kanji/皓.md` | CLEAN | CLEAN |
| `kanji/眸.md` | CLEAN | CLEAN |
| `kanji/碧.md` | CLEAN | CLEAN |
| `kanji/碩.md` | CLEAN | CLEAN |
| `words/明眸皓歯.md` | CLEAN | CLEAN |
| `words/碧玉.md` | CLEAN | CLEAN |
| `words/碩学.md` | CLEAN | CLEAN |
| `words/紺碧.md` | CLEAN | CLEAN |
| `kanji/学.md` | CLEAN | CLEAN |
| `kanji/明.md` | CLEAN | CLEAN |
| `kanji/歯.md` | CLEAN | CLEAN |
| `kanji/玉.md` | CLEAN | CLEAN |
| `kanji/紺.md` | CLEAN | CLEAN |
| `words/紺.md` | CLEAN | CLEAN |
| `docs/n1-sources/batch-222-progress.json` | CLEAN | CLEAN |

### Findings reconciled

**F1 — RESOLVED (formerly P2; no remaining actionable severity).** `kanji/碧.md:34` now links 碧玉 へきぎょく as its exact ヘキ supplier. `words/碧玉.md:3,22` supplies ヘキ＋ギョク unchanged, and retained `kanji/玉.md:28` links the same word for ギョク. Both `04-declarations.json` and the immutable ledger’s selected disposition name entry 1509390 / `words/碧玉.md`, not 紺碧. `kanji/碧.md:24` and `words/紺碧.md:23` explain the sound change rather than inventing ペキ as an independent full reading. Confidence: high.

**F1-R — RESOLVED (formerly P3; no remaining actionable severity).** No 紺碧 mention remains anywhere in 碧’s Readings section. Its linked appearance and ヘキ→ペキ explanation are in Meaning, with its Common words link preserved (`kanji/碧.md:24,41`). The ヘキ row retains 碧玉 and the exact-reading 碧空 textual example. The ledger’s revised support reason and r3 limit match that placement, satisfying the earlier point-3 concern without changing quiz metadata. Confidence: high.

**F2 — RESOLVED (formerly P2; no remaining actionable severity).** `words/紺碧.md:9,29` and retained `words/紺.md:10,32` explicitly declare both directions of Type acceptance and explain why overlapping prompts accept the other word without implying interchangeability in every expression. The meaning exclusion remains. Freshly reread candidate `08-type-installed.tsv:5,45`: both submissions receive `Alternative`; exact targets remain `Exact` and primary kana answers remain `KanaOnly`. Earlier direct inspection of the pinned Android prompt/grader established the actual title/tag ambiguity and the directional alternative branch. Those source checks are carried forward, not claimed as newly executed app tests. Confidence: high for the content and recorded compatible-client behavior.

No new finding requiring severity, remedy or code/content change. The full reread did not expose inconsistent examples, missing selected-reading suppliers, lost reciprocal links or a new retained-word collision.

### Substantive scope checks

- Four practiced on readings remain コウ, ボウ, ヘキ and セキ, each with a matching linked declaring article. Source-only kun readings, ム and ヒャク remain recognition material, not practice promises. 明眸皓歯’s メイ＋ボウ＋コウ＋シ, 碩学’s セキ＋ガク, 碧玉’s ヘキ＋ギョク, and 紺碧’s コン with explicitly sound-changed ペキ remain mutually consistent.
- All four new word articles contain the required sections and two complete Japanese/kana/English examples. Their declared kanji match their spellings and links. Literary beauty, high praise for learning/scholars, the jasper mineral sense versus older figurative uses, and the color-only 紺碧 sense remain distinguished. 碩学’s revised translation preserves “great,” rather than weakening its register.
- 碧玉’s mineral prompt does not become an ordinary synonym of retained 宝石, 玉, 瑠璃, 真珠 or general stone/mineral words merely because the referents overlap. The seven meaning exclusions protect the identified menu overlaps. My preceding delta review examined both directions against retained vocabulary, actual visible Type cues, the full retained 玉/宝石/瑠璃 articles, all 5,885 immutable word headers, and relevant native option rows. This reread provides no reason to reverse that result. The four selected JMdict families freshly reread here agree with the spellings/readings/senses; broader publisher-supported senses are not misrepresented as extra JMdict glosses.
- Ledger sampled accounting agrees with the packet: four new kanji, four new words, one changed retained word, five changed retained kanji, and ten required reciprocal pairs. Its source-only, preselection, publication and native-acceptance limits remain explicit. It does not award delivered credit to this unpublished candidate.

### Fresh verification in `fullread-r3`

Read `shared-read-list.json` first, then **every one of its twelve named files directly and completely, serially, including those read before**: `00-readme.txt`, `01-snapshot.json`, all three `02-articles` files, `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `17-since-initial-review.diff`, `17b-since-prior-candidate.diff`, `23-citation-declarations.json`, and `23-heading-live-recheck.txt`. Declarations were returned in non-overlapping ranges **1–250, 251–500, 501–700, 701–825**, including the final closing brace. The 649-line initial-review diff was returned as **1–220, 221–440, 441–649**, through its final line. This closes the missing complete shared-list read; hashes alone were not substituted for reading.

After that reread, independently verified:

- Inventory SHA-256 `7c4d3b46bfbf49bf6414872d8660b4eec9df29d4107a1dce096777a68e699218`; **all 72 entries** match their bytes, line counts and SHA-256 values.
- Actual immutable commit, sole parent and tree; manifest SHA-256 `f9f9add9c50ac7c2fcb31e60b20fef84c4a807500a21cb12402be9778f517785` and content version.
- All **14 complete article packet texts** match immutable Git and both snapshot/manifest hashes after LF normalization. All **112 local link occurrences** resolve in the manifest, and all **ten reciprocal pairs** exist in both directions. The occurrence count is one lower than r2 because the duplicate 紺碧 reading-row link was removed; it is not a missing target.
- Ledger’s actual draft accounting, selected 碧 reading dispositions and reciprocal-pair list against the shared declarations.
- Freshly read the complete **54-case installed Type record**, gate summary, lint-scope record, canonical-validator result, and all four selector-binding summaries, checking that the latter identify this exact candidate/manifest/version.

### Accepted records and limits

The packet records zero canonical-validator errors; native-selector summaries record zero errors/hits for 36 kanji meaning pairs, four practiced kanji readings, 45 word meaning pairs / 48 targets, and four new word reading targets. **These executions were not rerun by me.** Reading their bound results is not independent JVM, importer or Android acceptance. Historical lint remains nonzero: **19 errors / 19 warnings**, with the previously analyzed obsolete phonetic-field and inherited literal-row complaints; I am not claiming all gates pass.

The 20-heading live recheck and citation-declaration scan were fully read as writer-produced records, not freshly repeated network checks. My earlier direct publisher fetches, complete-family review, Android-source inspection, retained-vocabulary scans and original bounded selector-log inspection remain prior evidence with the limits already reported. No publisher fetch or new image inspection was performed during this full-read follow-up. Earlier r3 visual checks viewed **`mobile-06.png` and `mobile-06-table-00.png`**, with the full-image hash checked; they confirm local article layout only, not handset/font acceptance. Earlier r2 visuals must not be relabeled as r3 captures.

No exhaustive random-pool, native-speaker, global originality, importer/Room/scheduler, physical-device or independent coordinator Android certification is made. Preselection and isolated sparse trials remain distinct from final stocked/full-pool evidence. Existing inherited failures are not reclassified as B222 regressions. Whole issue 60/N1 completion remains outside this batch verdict.

**Optional/nonblocking:** ジャスパー is correctly taught as the loanword for jasper but has no installed article and is rejected by the recorded Type grader. That is an out-of-deck synonym limitation, not proof it is incorrect Japanese and not a new retained-card collision. Review the pair if that article is later introduced; do not add a dangling alternative now. No expansion is required for this closure.

Read-only throughout; no edits, commits, external posts, publication, subagents or concurrency. No permission denial occurred.