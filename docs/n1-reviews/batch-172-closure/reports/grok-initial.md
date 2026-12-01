Snapshot: 9512eb31aed1494a89c98b225f82e0ad069befb7 (packet copies of the local drafts; no git worktree). Correctness and quiz safety were not reviewed.

Scope: Comprehensibility and scoped coverage for ten new kanji, fifteen new word articles, and the fourteen reused diffs. Reviewer: Grok 4.7 (grok-4.7). Cited lines are article lines; packet files add a leading `FILE` line.

Verdicts: Correctness: not reviewed. Reused diffs and all new word articles: scoped coverage CLEAN, comprehensibility CLEAN. Kanji: 拐, 拒, 拓, 拠, 挑 CLEAN/CLEAN. 拙 coverage CLEAN, comprehensibility NEEDS FIX. 拳, 拷, 据 coverage CLEAN, comprehensibility NEEDS FIX. 拘 NEEDS FIX/NEEDS FIX.

Findings:
- Moderate; comprehensibility and scoped coverage; `kanji/拘.md:32` and `:40`. The source row glosses 拘る かかわる only as JMdict 1589880 sense 4, "adhere to; be particular about," then says the same spelling is also こだわる, "be particular about," and that sense 4 "specifically requires this spelling, but that does not restrict 拘る to only the fourth sense." A reader cannot tell which reading means "particular" or whether 拘る かかわる can mean "be involved." 拘束 itself is protected by the コウ warning. Remedy: two short contrasts. 拘る is usually こだわる (normally kana). かかわる "be involved" is learned as 関わる; 1589880 sense 4 is written only 拘る, while senses 1–3 are not limited to that spelling. Evidence: families entries 1589880 and 1004480; `words/関わる.md` already states the restriction clearly. Confidence: high.
- Minor; comprehensibility; `kanji/拳.md:43`. "Compare 挙, 奉 and 奏 by their entire upper and lower shapes" gives no gloss or visible cue. The other nine new cards do. Remedy: add the same short gloss-plus-shape pattern. Confidence: high.
- Minor; comprehensibility; `kanji/拙.md:23`. The humble self/work use is introduced with no word, reading, or example. Remedy: one attested example with kana, or delete the sentence. Confidence: high that the aid is missing; the sense itself was not re-fetched.
- Minor; comprehensibility; `kanji/拷.md:39`. "not as a source of a supposedly impossible コウ reading" can be read as denying コウ, against the previous clause. Remedy: delete it. Say コウ is outside the practice table and is not 拷's practiced reading. Confidence: high.
- Minor; comprehensibility; `kanji/据.md:41`. "The excluded readings" names nothing on the page. Quiz exclusions are other kanji; キョ and すわる are already marked source-only. Remedy: delete the sentence. Confidence: high.

Optional: On reused 誘 and 問, one clause that 誘拐 is not an invitation and 拷問 is not ordinary questioning. On reused 骨, note that 拳骨 keeps こつ, unlike 骨折. Not defects: the new glosses and links already prevent equating the words.

Limits: Weblio fetch for 拳骨 was denied, so Daijisen wording is the packet's author observation, not a fresh fetch. JMdict XML in the packet was read directly. Example idiomaticity, including 拳骨で机を軽くたたいた and the fence sentence in 拒む, was not corpus-checked and is not treated as a demonstrated defect. No phone or Android layout check. Quiz files were sampled only so validation status was not treated as learner approval; that facet was not reviewed.
