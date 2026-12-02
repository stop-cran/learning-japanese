# B183 review reconciliation

Initial snapshot: `7494731a691542437e17377886a93fb8e5a0c984`.
Confirmed snapshot: `83821d0894bc2c55948399dd78382e5916467769`.
Base and selection snapshot: `fdca8eea714f51db318e1b7909c4eb8d698dccea`.

The three blind initial reviews and three original-reviewer confirmations used
verified request/dispatch/response families: Claude Sonnet 5.5 for correctness,
GPT-6.2 Sol for consistency and quiz safety, and Grok 4.7 for comprehensibility.
Each assignment included scoped coverage. All initial shared articles returned
fully; all six common confirmation files returned fully to all reviewers, and
all 42 confirmation files returned fully to GPT. Processes and tool requests
were serial. Original reports, failed calls and evidence limits are preserved.

## Dispositions

| Item | Disposition | Evidence and scoped judgment |
|---|---|---|
| 焦's note said 点 was the only other common-word kanji after adding 焦眉 | Resolved | The note now names 点 and 眉; JMdict 1656690 supports the compound. This is a demonstrated minor consistency defect. |
| Free-use まなこ model versus the article's expression-focused guidance | Resolved | Remove the unsupported model and retain 寝ぼけ眼. Complete pinned family 1642800 and the short Kanjipedia clause support the expression. This does not establish that every free use of まなこ is incorrect. Claude and Grok raised equivalent concerns; this is one underlying issue. |
| 眉間/びかん lacked independently accessible evidence | Resolved within supplied evidence | The verified earlier author fetch explicitly says 「ビカン」とも読む. The original reviewer confirmed the exact claim; the card did not need a reading change. This is not a fresh reviewer fetch or a frequency claim. |
| 瞭らか's あき-らか boundary lacked independently accessible evidence | Resolved within supplied evidence | The short source heading reads △瞭らか / あき－らか. The card now links the lexical entry. Frozen あきらか metadata remains intact; no new practice key was added. |
| Source-only notes said “below” and exposed priority/query jargon | Resolved | 睦 and 瞭 now refer to the table and explain recognition versus practice in learner terms. Claude's optional observation and Grok's finding overlap. |
| Separate 硝子/しょうし reading | Clarified; original reading not invalidated | JMdict 2855337 is distinct from ガラス 1040380. Add a short distinction on 硝, 子 and ガラス. The original no-split warning was already limited to ガラス; another reading did not make it incorrect. Grok confirmed the bounded clarification. |
| 皇子/みこ historical framing | Resolved optional clarification | Remove the unnecessary historical framing. Entry 1693760 sense 2 permits 皇子 for an emperor's child without the restriction governing its Son-of-God sense. |
| 硝煙 “both vowels across うえ” | Resolved optional clarification | Explain long しょう before えん and distinguish しょえん. No reading metadata changed. |
| GPT's incomplete semantic, reverse and partial-case coverage | Resolved within supplied models | Many denied local requests omitted the actual packet directory. Correct paths supplied access to all 4,083 distinct labels with complete target membership, all 45 targets, and all raw kanji/reverse/three-state cases. The original reviewer inspected all 42 confirmation files and found no actionable ambiguity. No permissions were broadened. |
| Retained reading-options ボウ warning for 盲 | Resolved as a bounded overapproximation, not a passing old report | Its analysis still counts fallback keys after the three curated slots fill. Exact reachability and native-order sampling show 目/日/白 prevent the final collision in the named pools. Preserve the exit-1 report, the initial failures, and the intermediate 14 one-holder failures. |
| 開眼 example wording; omitted archaic 眼 senses; a 子/ジ note | Optional, unchanged | The article scopes and linked explanations remain sufficient. No extra senses or lessons are required solely to exhaust a dictionary family. |
| Naming 艮 in the 眼 mnemonic | Withdrawn | Claude's confirmation found the existing comparison coherent. The mnemonic remains explicitly nonhistorical. |
| Additional がんきょう lesson and sensitive めくら senses | Optional, unchanged | The whole-word めがね warning and person-use caution remain accurate. Recognition-only めくら is excluded from practice. |
| First-mention 皇帝 link and diagnostic-output labeling | Optional, unchanged | Navigation already works in Common words; the conservative diagnostic is explicitly qualified in the retained evidence. No unrelated shared-tool change was made. |

No actionable defect or consequential unresolved claim remains in the reviewed
scope. CLEAN is bounded, not exhaustive linguistic or native-speaker approval.
No model ranking is inferred from these facet-separated assignments.

## Evidence and retained limits

- Ten kanji, eighteen new words, twenty-four changed existing articles, 45
  reciprocal pairs, 201 fully inspected pinned families, 26 frozen reading rows
  and 14 selected card-scoped keys. Canonical identities, readings, easier levels
  and original exclusions are preserved; no new word JLPT level is guessed.
- Word-reading evidence is rerun on the corrected committed candidate and bound
  to its manifest and all 5,506 word files: 18 targets, 1,800 draws and one
  unchanged reverse case. It does not conflate meaning exclusions with reading
  filtering.
- The 28 word-pair counterfactual has 11,200 full-pool and 5,600 partial-pool
  draws; the complete label dossier adds 4,500 draws across 45 targets. All
  labels, including outside-cutoff samples, are supplied without semantic
  filtering. Conservative tier membership is not actual draw evidence.
- The 19 kanji pairs have 57 partial fixtures, 11,400 before/after draws and
  2,600 full-pool draws over 26 targets. Reverse checks cover ten existing
  meaning prompts and 28 reading cases: no new non-name collision; six newly
  reachable nanori-only cases remain explicit. The three-state 盲 proof has
  63 cases and 6,300 draws.
- Those earlier selector probes carry forward by byte-identical headers after
  the nine prose corrections, not as fresh execution. Six rerun diagnostics
  are byte-identical. The current native source binding is
  `3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5`; these are Python ports, not native
  tests.
- Initial failures are retained (Claude 1, GPT 35, Grok 4), as are GPT's two
  confirmation failures. Every required confirmation payload nevertheless
  returned completely. Source clauses are recovered from earlier successful
  author fetches; reviewers' unavailable live access is not relabeled.
- New-article lint is clean. Twenty-four unchanged baseline errors and eighty
  warnings remain. Raw diagnostics and exact-base comparisons are retained.
- The corrected local manifest has 10,613 verified runtime hashes: 38 additions,
  24 modifications, no removals. Package checks pass for that exact commit.
  Publication, immutable GitHub ZIP and public-release checks remain separate.
- Native-speaker, phone, native-selector and whole-set Android acceptance remain
  unperformed. The user has directed adding needed rare glyphs to app fonts
  after all N1 content is complete, rather than rewriting the cards. That future
  Android work has not started.
