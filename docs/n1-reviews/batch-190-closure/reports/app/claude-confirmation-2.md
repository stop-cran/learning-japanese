REVISED B190 App-child confirmation report (supersedes my first report; fresh App child, not the original CLI reviewer; read-only, no commands run).

**Snapshot**: c825cd88c7d78d6e56ef4ccf05e4580426278c5a vs pre-correction e8b355ee61730be9ef1af81db607f602fa595bfa.

**Scope**: changed 褐色 card and its direct 褐色/紺 quiz exclusion, correctness and scoped coverage only. Not whole-B190 closure.

**Verdicts**
- Correctness: CLEAN (scoped).
- Scoped coverage: CLEAN for the 褐色/紺 pair, with the limits below. Native Android and arbitrary-pool behavior are UNVERIFIED.
- Comprehensibility: UNVERIFIED (not assigned).

**Evidence inspected**
- The diff changes `quiz_exclusions` from [茶色, 茶色い, 茶] to [茶色, 茶色い, 茶, 紺]. The article hash in inventory (60c51d29…) equals the manifest's new hash for words/褐色.md.
- batch-190-jmdict.xml 4797-4826, entry 2723690, shows keb 褐色 (plus 搗色 and 勝つ色), readings かちいろ, かついろ and かちんいろ (かちんいろ restricted to 褐色), and the sense "dark indigo (almost black)". This directly confirms the editorial premise: the same spelling 褐色 also names a dark indigo color.
- batch-190-external-evidence.json 199-208 and 296-303 record supplied Kanjipedia observations, not fresh web verification by me. かちいろ is very dark indigo, explicitly distinct from かっしょく (dark brown, including tanned skin), and カチ is go-on. The note says it supports the classification, not a frequency ranking or a new practice reading.
- words/紺.md (complete) has title "navy blue; deep blue", is a color noun, jlpt 2, and declares quiz_exclusions [青, 青い]. This confirms the card exists. The 紺/褐色 direction is covered by the 褐色 declaration, because the contract says an exclusion applies in both directions even if declared on one card.
- Prompt evidence: the JP-to-EN question renders the bare written word. A reading-help control appears only when kanji help is supplied, and the reading is not in the prompt itself. So a learner can see 褐色 without a disambiguating reading and plausibly accept "navy blue" (indigo), which justifies the direct exclusion. Whether help is populated for this word is not shown.
- Selector proof (summary text): full-pool hits 55 -> 0 for target 褐色 (forbidden 紺) and 50 -> 0 for target 紺 (forbidden 褐色). Partial-pool hits are 100 -> 0 in each direction. The 400 draws per pool cover both directions and both snapshots, so 400 is not a per-direction denominator. The initial counts differ between directions. Each direction keeps 2 remaining wrong choices, and the excluded choice is never restored. initialTierContainedPair is true and correctedTierContainsPair is false.
- Checks as read from packet (I ran none): validate.py 0 errors; audit_n1_batch --batch 190 manifestFresh true and base runtime preserved outside recorded changes (mechanical audit only, per its own limits); build_manifest --check version 457b37df4e5fb8e0; content_packages check passed. Commit signature line reads G 9D94B9D311BD26A7 (not verified by me).

**Findings**: no actionable defect found. No finding quota applied.

**Limits (not defects)**
- The selector evidence is a Python port, not native Android execution.
- The partial pool was target + pair + カメラ + ホテル, which shows pair filtering, not arbitrary-pool safety.
- The draw seed or determinism is not stated.
- The Kanjipedia and JMdict observations are supplied evidence; I did no fresh website verification.
- The article's other JMdict related-entry ids (1208800, 1422670, 1422720, 1983730) and the 紺 card's dictionary claims were not checked. They are not needed for exclusion correctness.
- I did not inspect other reviewers' reports or the rest of B190.

**Read coverage (actual tool-return extents)**: snapshot.json 15 lines; article-hakushoku.md 36; actual-diff.txt 42; quiz-contract.txt 43; prompt-source-evidence.json 39; selector-proof-summary.json 49; checks.txt 34; inventory.json 31 (all complete). Source files: jmdict.xml lines 4797-4826 (30 lines); external-evidence.json lines 199-208 and 296-303; 紺.md complete. Model: your records name claude-sonnet-5.5; I can't independently verify that.
