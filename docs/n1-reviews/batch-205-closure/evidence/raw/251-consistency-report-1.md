B205 second blind review — CONSISTENCY AND QUIZ-SAFETY facet (+ scoped coverage). Read-only; no edits/commits/posts; strictly serial calls; no subagents; no access denials.

Snapshot: 1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1 (base 03ab49d3…; contentVersion e43c81ed1ef15980). Packet inventory SHA256 bdbcf9b9…a85a7 and mechanical a9bcb032…3d53233 both verified; all 193 packet per-file hashes match. Line numbers were taken read-only via `git show <snapshot>:path` in the worktree.

Scope
- Complete reads: snapshot/scope*, inventory; common-01/02 (all 13 new articles); reused-01 (four complete retained bodies); changed-01; frozen-01; pin-01; primary-01; all source-* records; publisher observations; n1-contract, format, rubric, support-policy; content-contract quiz/curated-reading/word-field/typing sections (other contract parts were skimmed for relevance only).
- Native sources read: QuizBuilder, KanjiReadings, Words.
- Gate outputs read: audit, lint, meta_scan, quiz_safety, reading_options, reading_exposure (head and summary), word_quiz (head/tail), manifest, package, budget, unittest, canonical, native run index, kanji-meaning/kanji-reading/word-meaning summaries and case files.
- Targeted reads: families entries 1206110, 1415740, 2008990, 1579220, 1677690, 1863680, 2823380, 1296660, 1399530, 1605820 and 1283190. Comparison bodies: words/角, 木, 材木, 満悦, 大木, 完成, 実る, 実現.
- Full catalogs (2,045 kanji, 5,808 words): label-searched, and native fallback reachability projected in both directions. This is my own Python model of the pinned Words.select/score and QuizBuilder logic: a superset approximation that ignores curated quiz_distractors (not projected) and chosen-chosen exclusion skips. It is not native evidence.
- Not read in full: the other ~110 comparison bodies, remaining families, level-policy, grammar contract, word_quiz shards 2–15, pre-guard/harness stdout shards, render captures (no image files viewed), and Android FrontMatter/license.
- Carried, not fresh: publisher observations, native JVM results, gate outputs.

Verdicts (consistency/quiz-safety | scoped coverage)
- kanji/叶 CLEAN | CLEAN. The 与/授 "grant" exclusions are justified. Native stem collapse means one kun prompt, かなえる; かなう stays protected.
- kanji/哉 CLEAN | CLEAN (limit L2).
- kanji/啄, kanji/喬, kanji/圭: CLEAN | CLEAN.
- kanji/嘉 CLEAN | CLEAN (optional O1).
- words/叶う, words/叶える, words/嘉納: CLEAN | CLEAN.
- words/喬木 CLEAN | CLEAN (optional O2).
- words/快哉 CLEAN | CLEAN (optional O4).
- words/啄木: NEEDS FIX (F1) | CLEAN.
- words/圭角: NEEDS FIX (F2, low) | CLEAN.
- Retained 快, 木, 納, 角: CLEAN | CLEAN.
  - The 材木→モク row move matches 1296660 ざいもく and words/材木.md.
  - The 納 header is unchanged. The quiz text "select ナッ and おさ.める; 嘉納 illustrates ノウ outside selection" matches quizOnyomi [ナッ] and the native projection.
- All 12 required reciprocal links are present in both directions, and all link targets exist.
- Cited IDs are all in the 130-family index.
- Manifest delta is 19 additions + 4 modifications, no removals (carried).
- No retained frontmatter or level changes; new words have no jlpt.

Findings
F1 — Minor; consistency with source record. words/啄木.md:27.
- Claim: "Learn きつつき as the reading of that whole spelling; do not extend the タク + ボク split to it."
- Evidence: packet family 1415740 (cited at kanji/啄.md Metadata) lists 啄木鳥 readings きつつき, たくぼくちょう, けら, けらつつき. Only the non-たくぼくちょう readings carry gikun marks, so たくぼくちょう is a regular on reading that does use タク+ボク.
- Impact: learners are told an attested reading is invalid. There is no quiz path, since no 啄木鳥 card exists.
- Remedy: qualify it as "when read きつつき" and/or mention たくぼくちょう; add 1415740 to the 啄木 Dictionary line. kanji/啄.md:48 is accurate as worded.
- Confidence: high on the source fact. This overlaps the unassigned correctness facet.

F2 — Low; source/navigation. words/圭角.md:28 and :38.
- Claim: "[角](角.md) (かど) can also describe harshness".
- Evidence: this is true per JMdict 1206110 sense 3, whose glosses are identical to 圭角 sense 1. That family is in the packet, but it is not cited on 圭角.md:38. The linked words/角.md teaches and cites only senses 1–2 ("corner; edge").
- Impact: the navigation lands on an article without the sense. The quiz is unaffected; the 角/圭角 exclusion is well founded.
- Remedy: cite "1206110 sense 3" on 圭角.md:38.
- Confidence: high.

Optional
O1 — 嘉 exclusion clusters are internally incomplete. kanji/嘉.md:15 excludes 幸/福 ("good fortune") and 褒/称/賛/賞 ("praise"). It does not exclude:
- 倖 "unexpected good fortune", which itself excludes 吉 and 祥 (both "auspicious");
- 誉 "honor; good reputation" or 彰 "make known; commend", which exclude the same praise kanji.
My projection reaches 倖←嘉 only in an N1-only pool. The reading_exposure gate shows the app's N1 stack is cumulative (N1–N5), and in All/cumulative/Starter pools 倖's curated 倍/供/位 fill all slots. There is no shipped-pool path, so this is optional; consider adding 倖 (and 誉/彰) if custom pools exist.

O2 — In the All word pool, 杏 "apricot tree; apricot" can draw 喬木 "tall-growing tree" (score tier 7). 杏 excludes 木/植物/植木 as hypernyms. "Tall-growing tree" is not an ordinary answer for apricot (a small tree), so this is optional.

O3 — Type direction for 啄木: the title "woodpecker" plus the article's advice to use キツツキ means a typed キツツキ/啄木鳥 is graded wrong. There is no article, so typing_alternatives cannot help; the kango tag partly cues the answer. Consider a title such as "woodpecker (literary name)".

O4 — 快哉 and めでたい "auspicious; joyous" share an exclusion cluster (both exclude うれしい/幸せ/幸福) but are not paired. In my projection they are unreachable from each other in either direction.

Other declined pairs (judged not reasonably defensible or not reachable): 哉/那 "what?", 喬/岳 "lofty mountain", 喬/卓 "eminent", 叶/允 "permit", 叶/賜, 嘉/賀, 嘉納/受付·受け取り·いただく, 叶う/望む·願う, 快哉/喝采·感激.

Signal dispositions
- Lint (6 errors) is a legacy prefix rule. The current format allows verified phonetic and structure tags; accepted N1 cards 倖 and 賀 carry phonetic-compound; and the classifications rest on carried Kanjipedia/字通 observations. Not a defect. The 15 warnings are on unchanged legacy files.
- The 22 quiz_safety "exclusion not in Notes" warnings are not a contract requirement.
- meta_scan:
  - 高い and 良い are navigation links (1605820 is in the families).
  - 高木 こうぼく is backed by the carried Daijisen observation, not a JMdict pair.
  - 字通 is a false positive.
  - The 木 and 納 unlisted words predate this batch, including the old words on the modified 木 rows.
  - 叫ぶ falls under the cited expression 1863680.

Limits
- L1: My reachability results are a Python projection, not native/Android evidence. Native runs used literal pairs, the All pool and cumulative "N1" only.
- L2: 哉/か (Kanjipedia/Daijisen) and the 叶/かの name reading are absent from the metadata, so native excludedKeys cannot protect them. Their safety in shipped pools depends on closeness ordering and curated fill (the gate reports 0 drawable). A tiny custom pool could show カ.
- Not certified: linguistic correctness, naturalness of examples, formation claims, comprehensibility, rendering/pixels/fonts/Android/importer/device.
- Comparison coverage was targeted, not exhaustive across all 125 bodies.