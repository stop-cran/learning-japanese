Snapshot: packet b236-checkpoint-review-8062488968de (receipt commit 8062488968de7ea3018da8b432e75f1843f90003)
Model: GPT-6.1 Sol (gpt-6.1-sol)
Verdict: NEEDS FIX

Findings

1. Review-reconciliation link is not supported by the packet’s target evidence.
Draft sentence/link (01-draft.md:13): “[Review reconciliation](https://github.com/stop-cran/learning-japanese/blob/49824a0c1e8d61b38b011b9d8a12d264b5dfd7c2/docs/n1-reviews/batch-236-closure/reconciliation.md)”
Problem: The draft links B236, but the only checked link target supplied in the packet is batch-235-closure/reconciliation.md. Its blob/hash and same-blob-at-receipt assertion therefore do not verify the draft’s B236 link. This is an evidence-target mismatch, not proof that the B236 URL is absent or broken.
Evidence: 06-article-evidence.json:410–432, linkTargets (batch-235 path); compare 01-draft.md:13. The content commit itself matches 02-delivery.json:2–20.
Proposed fix: Keep the intended B236 URL only after supplying its exact target binding (commit, B236 path and blob). Do not change the draft to B235 merely to match the currently supplied evidence. If that binding is unavailable, omit the unverified link.

2. The categorical JMdict claim for 阿’s オ and くま overstates the supplied evidence.
Draft sentence (01-draft.md:7): “They are オ and くま for 阿, which JMdict records only in rarely used spellings; …”
Problem: The packet establishes that 阿蘭陀 is a rarely used spelling of オランダ and 阿 is a rarely used spelling of くま. It does not establish the broader “only” claim for both reading forms. The オ disposition also cites entry 2662540 and distinguishes the publishers’ kun お in 阿国 from KANJIDIC2’s on オ. Compressing these source-specific qualifications into an exhaustive JMdict assertion loses that distinction.
Evidence: 04-scope.json:54–85 (オ disposition, both entry IDs and publisher kun お qualification; くま disposition); 06-article-evidence.json:147–182 (kanji/阿.md’s quoted reading rows). The packet supplies dispositions and article quotations, not an exhaustive JMdict search proving “only.”
Proposed fix: Replace the clause with “They include オ and くま for 阿: the card cites the rarely used spelling 阿蘭陀 for オランダ and the rarely used spelling 阿 for くま.” The remainder of the source-only list can stay unchanged.

Optional suggestions

None. In particular, the 手鞠 reading-question correction is properly scoped rather than a contradiction: 04-scope.json’s closure limit is broad, while 05-quiz-limits.json’s rows and explicit correction identify the deliberately undersized arm as the sole two-option case.

Other checks

The packet supports the accounting figures (1,190/1,228; 38 remaining; 1,184 N1 and six retained N2; separately counted pre-existing members and 妖), both delivery commit IDs, both CI URLs, version 670153e877b5ae14 and 11,742 runtime hashes per delivery. The packet reports valid signatures and unauthenticated download with five assets; the draft describes these as receipt evidence, not checks performed by this reviewer.

The five word summaries and nine retained-card link descriptions agree with the quoted article evidence. The thirteen-pair count and 靖国 rejection agree across 04 and 05. The selected readings, two withheld-question kanji and their reasons, seven recognition-only readings and ten source-only readings are correctly counted and assigned; finding 2 concerns only the stronger explanatory claim about 阿. The 手鞠 alternate spellings are acknowledged as dictionary-valid spellings while the requested-spelling exercise grades them Wrong, matching the supplied rows and hint.

The quiz figures agree with 05: 680 arms × 128 draws; 31,744 unavailable = 28,160 sparse-pool + 3,584 unselected-reading requests; selected-reading larger pools of 119–2,180; six boundary arms with 64/64 available four-distinct-option questions and zero attested wrong choices. The 竜 N1-only figures are 9/128 before and 11/128 after, with decks of 1,184 and 1,189. These deck counts are distinct from the current delivered-addition accounting, not an inconsistency. All five word questions have four options in the full deck, reverse order and four-card pool; only 手鞠’s deliberately undersized カメラ/ホテル arm has two, てまり and でまり. The native/handset limitation is preserved.

The review narrative agrees with the closure’s finding dispositions: two resolved correctness inaccuracies; the applied 霞 suggestion; withdrawn genre/exclusion suggestions; accepted retention of the 鞠 note; two acceptable later wording alternatives; no remaining actionable defects in the recorded facet verdicts. The packet names three facet models (claude-opus-5.5, gpt-6.1-sol and gemini-4-neon), and supplies three distinct delta-report hashes across the article records, not nineteen independent reviewers. The draft does not inflate that count. Its distinction between writer-located residual source clauses and reviewer-verified evidence agrees with 04. Public-main stability/no integration merge is also expressly recorded there. I did not reopen any card-review verdict.

Files and ranges read

All files are under <writer-files>\b236-checkpoint-review-8062488968de\.
- inventory.json: full file, lines 1–37.
- 01-draft.md: 1–15, full.
- 02-delivery.json: 1–42, full.
- 03-accounting.json: 1–11, full.
- 04-scope.json: 1–300, 301–600, 601–900, 901–1200, 1201–1346, full.
- 05-quiz-limits.json: 1–300, 301–600, 601–900, 901–1065, full.
- 06-article-evidence.json: 1–300, 301–432, full.
Read in the requested file order, with one direct view per response and no chunk exceeding 300 lines.

Limits

This is a read-only consistency/factual-support review of the draft against the seven supplied packet files only. No edits, Git, shell commands, web requests, other agents, live link checks, independent signature/hash verification or runtime execution were performed. Delivery, article extraction, test aggregation and review provenance are writer-supplied evidence. Finding 1 identifies an unverified target, not a confirmed broken link. Finding 2 recommends a narrower statement supported by the packet, not a new linguistic verdict on 阿.