**B222 delta consistency/quiz-safety review: NEEDS FIX for one low-severity reading-row contract residual.** The substantive exact-reading and Type-grading defects are corrected. Candidate reviewed: `cba46d0a081e878d5732e2d0d3a103980b758774`, parent `6b216f6467b5a6922f0a040dabd8bd0c36be4ef2`, tree `a475153aadf353e9cc927ac60a37856aa2f1aef9`, content version `d5d6ec4ca9a7ae73`. No new retained-vocabulary meaning/reading/Type defect was established for 碧玉.

### Reconciliation of original findings

**F1 — PARTIALLY RESOLVED; residual downgraded from P2 to P3.** Exact support and the missing explanation are resolved: `words/碧玉.md:3,22` supplies へき＋ぎょく unchanged, `kanji/碧.md:34` links it under ヘキ, `kanji/玉.md:28` supplies the reciprocal ギョク example, and the declaration now assigns entry 1509390—not 紺碧—as the selected ヘキ supplier. `words/紺碧.md:23` and `kanji/碧.md:34` explain ヘキ→ペキ. The remaining issue is that 紺碧 is still attached to that reading row; see F1-R below. This no longer means the practiced ヘキ lacks support.

**F2 — RESOLVED; no remaining actionable severity.** `words/紺碧.md:9,29` and retained `words/紺.md:10,32` explicitly declare and explain both directional typing alternatives. The existing meaning exclusion remains. In `08-type-installed.tsv:5,45`, 紺 for 紺碧 and 紺碧 for 紺 now receive `Alternative`; the exact target spellings and kana partial-recall behavior are preserved. I freshly inspected the actual pinned `TypedAnswer.kt` and `WordQuizScreen.kt`, not just the audit’s labels: the prompts still have the overlapping titles and noun/color cues, and the explicit alternative branch accepts the submitted written word before rejecting unequal-title words. The correction therefore addresses the actual grading cause rather than masking it with a cue. In the declaration-removal record, removing the new 紺碧 card’s declaration restores its rejection of 紺, while the retained 紺 card’s separately authored declaration still accepts 紺碧; that is the intended directional behavior, not inferred reciprocity.

### Per-path verdicts

“Scoped coverage” means the required B222 article/support/declaration obligations, not whole-issue completion or independent Android acceptance. Retained paths are assessed only for their changed passages and direct interactions.

| Full repository-relative path | Assigned consistency/quiz-safety facet | Scoped coverage |
|---|---|---|
| `kanji/皓.md` | CLEAN | CLEAN |
| `kanji/眸.md` | CLEAN | CLEAN |
| `kanji/碧.md` | NEEDS FIX | NEEDS FIX |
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

### Actionable residual

**F1-R — P3 / low: keep the sound-changed example outside the selected-reading row.**

- **Path/line:** `kanji/碧.md:34`.
- **Evidence:** The row headed ヘキ now correctly starts with 碧玉, but continues with a linked 紺碧 こんぺき and the explanation that 碧 is pronounced ペキ there. The public B156-onward supporting-word rule, [issue 60 comment 7058679348, point 3](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348), places sound-changed words in meaning/common-word text and explicitly says they are not attached to a reading row and give no quizzed reading. I freshly fetched that comment and reread the frozen format’s reading-row rules.
- **Consequence:** The content no longer misidentifies the exact supplier, and the sound change is clearly explained, so I am **not** retaining the earlier P2 unsupported-reading diagnosis. This is the remaining literal placement/consistency obligation under the public authoring rule, not evidence of an unsafe generated ヘキ question.
- **Remedy:** Keep 碧玉 as the linked ヘキ row example. Move the “Also 紺碧 … after ン …” clause to Meaning, Common words or Notes; the Common words link already exists. Preserve the sound-change explanation in both relevant articles, the exact supplier declaration, and the reciprocal links. No new article or practice-metadata change is needed.
- **Confidence:** High in the observed row and the public wording; low practical quiz impact, reflected in P3.

### 碧玉 and changed-passage checks

**Article and allocation.** Read all 32 lines of `words/碧玉.md` in full, together with `kanji/玉.md` and the revised 碧 row. The complete pinned family 1509390 has the single reading へきぎょく and mineralogy sense “jasper,” with no rare/irregular spelling/reading flags or frequency tags. The two constituent readings are exact and sourced; 玉 already has a card. The article does not turn the character’s blue-green association into a false restriction on jasper’s mineral colors. All required sections, declared kanji and two full Japanese/kana/translation examples are present. The examples describe the mineral sense and its documented bead use; I found neither complete sentence in the publisher context I fetched. This is not a global originality or native-speaker certification.

**Fresh publisher verification.** Fetched https://kotobank.jp/word/%E7%A2%A7%E7%8E%89-129181 and actually inspected the Digital Daijisen and Seisenban headings and surrounding definitions. They support the modern reading, opaque quartz/mineral description, multiple colors, historical bead use, and the separately labeled literary jewel/sky-water senses. This fetch did expose both named sections; I do not substitute the packet’s heading-recheck claims for that observation. No whole publisher definitions or examples are reproduced here.

**Meaning, both directions.** 碧玉’s seven direct guards cover 宝石, 玉, 石, 岩, 鉱物, 鉱石 and 瑠璃. Freshly inspected actual pinned `Words.kt`: its exclusion check is symmetric, applies against the target and already chosen wrong options, and is not transitive. Examined both Japanese→English and English→Japanese installed sparse rows for all seven pairs, including each retained target as well as 碧玉; the protected pair is absent in both target directions. Read the four full 碧玉 native option-union rows across the two orders. Their recorded error count is zero. Three safe choices in a sparse protected pool are not a failure, and unions across seeds are not single simultaneous menus.

I also freshly scanned all 5,885 immutable word headers, inspecting the mineral/gem title matches and relevant incoming Type declarations. 碧玉 is the only installed identity with a jasper title or the primary reading へきぎょく. Read the retained `words/玉.md`, `words/宝石.md` and `words/瑠璃.md` in full, plus the headers for the remaining stone/mineral neighbors and 真珠. Their ordinary prompts distinguish a mineral species from a general jewel/stone, a ball/coin-suffix word, lapis lazuli or a pearl. No retained same-prompt synonym requiring another Type alternative was established.

**Reading, both directions.** The four 碧玉 native reading arms in `words-reading-01.txt` give zero recorded hits across full, reversed full, stocked small and undersized pools. Checked the generated kana options against the complete selected family and freshly verified publisher headword: none of the wrong options is another documented current reading of this word. 紺碧’s こんぺき is not a reading of 碧玉; conversely へきぎょく is not a reading of 紺碧 or retained 玉. The reverse projection’s incoming 碧玉→玉 candidate therefore is not an alternate-reading collision. The packet’s complete-family reverse screen finds no retained spelling accepting a new whole-word donor reading; that broader dictionary join remains an accepted recorded source screen, not independently rerun JVM evidence.

**Type, both directions.** Read all 54 installed cases and all 54 declaration-removal cases. Exact 碧玉 is accepted, へきぎょく is partial recall, and the tested retained 宝石/玉/瑠璃 forms are rejected for 碧玉; 碧玉 is rejected for those retained prompts. These rejections are consistent with the differing visible meanings/cues, not a rule that every related stone word is wrong Japanese. Fresh source inspection confirms that origin labels such as kango are filtered out of Type’s visible cues; I did not use an invisible origin tag to invent a distinction.

**Other changed passages.** The 碩学 translation now retains “great” in the second example, matching its praise/register. No reading/identity/declaration change accompanies it. The five retained kanji additions preserve their existing levels/readings/examples and add the expected exact constituent examples. The 紺/紺碧 Type explanations retain the distinction between ordinary usage and acceptance for overlapping standalone prompts; no semantic equivalence in every expression is asserted.

### Fresh verification and evidence boundary

- Read `00-readme.txt` and `17-since-initial-review.diff` in full first, then `shared-read-list.json` and every file it names in full. This includes all three article packets, full retained diff, all 825 declaration lines, selected families, citation-declaration summary and 20-heading recheck log. No other review reports or writer rationale were opened. Read the complete five added comparison families (玉, 石英, 宝石, 勾玉 and ジャスパー); the earlier review had read the other 67 complete families. I did not relabel an unchanged family as freshly reread merely because its file was hashed.
- Independently checked the inventory hash `6612d2cde7fccb2ed63c3a6ef3a1656624cbfe174e58e09e49f0f0464001a68c`. All 71 inventory-listed files match their byte counts, line counts and SHA-256 values; a final hash check found no packet changes. Verified actual Git parent/tree and manifest SHA `34dbcfa095e9d9930c562716d8691469ccba9c9395845e26e1001aba57d17567`. All 14 article packet texts match immutable Git and manifest hashes after standard LF normalization. Independently resolved all 113 local links and all ten required reciprocal pairs.
- Independently compared the actual candidate delta paths against `b95991…`; the listed runtime changes are 玉, 碧, new 碧玉, 碩学’s translation and the two color word articles, plus regenerated manifest. Unchanged article verdicts carry the earlier full semantic review plus this fresh byte/delta verification, not a new whole-repository recertification.
- Freshly read the actual pinned Android Type prompt/grader and meaning-exclusion source at `fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20`. No app/core code was executed. Word-meaning slices were machine-read and filtered for the new interactions; I manually inspected the relevant sparse directional option labels and the four complete 碧玉 full-pool unions, not every unrelated union in all sixteen slices. I do not treat their 0/1 order markers as declaration-off runs.
- **Images actually viewed in this delta:** `mobile-10.png` (碧玉), `mobile-06-table-00.png` (碧 reading-table far edge), `mobile-12.png` (紺), `mobile-13.png` (紺碧). Checked the three full-image hashes against the render index. Their changed text is visible and legible in these local layouts. No other delta screenshot or live Type/Android display was viewed. These are Python-Markdown renders, not handset/font acceptance.
- **Accepted as recorded, not independently rerun:** canonical validator `0 error(s)`; 528 tests ending `OK`; 11,538 local-archive runtime hash checks; package 11,539 files / 39,374,294 compressed bytes; wider reciprocity inventory; citation-heading scan/rechecks except the newly fetched 碧玉 sections; dictionary-wide reverse join; selector and typing executions. The candidate-bound native word summary records 45 meaning pairs / 48 targets, 34,560 installed sparse trials, 34,560 control trials and 12,288 full-pool trials with zero recorded errors; reading records 16 arms / 1,024 trials, zero hits. These are finite writer-run witnesses, not new independent execution or exhaustive random-pool proof.
- Legacy lint is still **not clean**: recorded 19 errors and 19 warnings. The pre-existing literal-row and obsolete phonetic-field complaints are not a new 碧玉/Type regression. No independent coordinator Android receipt exists. No importer/Room/scheduler/physical-device/font testing was performed. The four-kanji source membership is unchanged, so this batch still does not complete the entire N1 assignment.

### Optional suggestions / nonblocking limits

`words/碧玉.md:26` correctly names ジャスパー as the same stone. That word has **no installed article**, and the recorded Type trial rejects it. This is a real out-of-deck synonym limitation, not evidence that ジャスパー is incorrect Japanese and not a newly created collision with retained vocabulary. If that loanword is later added, review its reciprocal Type/meaning interaction with 碧玉; do not add a dangling `typing_alternatives` ID now. No additional content expansion is required by this scoped re-review.

No edits, tests/builds, commits, external posts or publication were performed.