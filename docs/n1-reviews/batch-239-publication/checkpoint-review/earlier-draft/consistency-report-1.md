Snapshot: packet b239-checkpoint-review-1cab47c75f17 (receipt commit 1cab47c75f17ddd0c7605660d51109e92cc2093d)
Model: GPT-6.1 Sol (gpt-6.1-sol)
Verdict: NEEDS FIX

## Findings

**F1 — The merge-output equivalence sentence gives an incomplete, apparently exhaustive exception list.**

Draft sentence (01-draft.md:41): “The checks, native trials, typing trial and previews were rerun on the merge, and their outputs match the reviewed revision's except in the base commit, the content version, the archive size and the entries for the four upstream cards.”

Problem: The rerun claim is supported, but “except” overstates output equality. The packet expressly records additional differences: head/revision bindings, manifest and ledger hashes, preview blob-link bases and screenshot bytes, and budget/package/git-bytes totals. Neither “base commit” nor “archive size” covers all of these. In particular, previews are not byte-identical apart from a content-version value or the four upstream card entries. This is a factual summary issue, not a reopened card verdict.

Evidence: 04-scope.json:1491–1500, especially the detailed comparison at line 1494. 05-quiz-limits.json:18–33 separately binds the delivered runtime trees to the integration and distinguishes reviewed-snapshot trials from integration reruns.

Proposed replacement: “The checks, native trials, typing trial and previews were rerun on the merge. The integration record reports unchanged quiz outputs, with expected differences in revision/version/hash bindings, the four upstream cards' input records, preview links and screenshots, and size totals.” This avoids claiming a narrower exhaustive exception list than the evidence supplies. Confidence: high.

No other actionable numerical, naming, attribution or support discrepancy was found in the draft within this packet.

## Optional suggestions

- At 01-draft.md:39, replace “In three review rounds, two correctness rechecks and the first comprehensibility review” with “In three reviewer passes—two correctness rechecks and the first comprehensibility review—”. The three recorded procedure exceptions are reviewer/stage pairs, whereas the preceding review paragraph discusses revision rounds. The present wording can be read as additional rounds rather than an appositional enumeration. Evidence: 04-scope.json:1007–1065 (`procedureExceptions`); this is clarity, not a wrong count.
- At line 3, “The frozen KANJIDIC2 source index records all 27 at grade 9…” would express the grade evidence more precisely. 07-remaining-grade.json explicitly uses frozen index character records and obtains the grade definition from surrounding releases; its frozen release's DTD was not read. The current generic attribution is adequately supported and is not an actionable falsehood.

## Support checked

**Accounting and delivery:** 1,201 + 27 = 1,228; 1,195 N1 + 6 retained N2 = 1,201. The separate four pre-existing members and 妖 are stated consistently with 03-accounting.json. All 27 individual rows in 07 carry grade 9, and the supplied KANJIDIC2 definition supports “name-use”, without claiming that the characters are used exclusively in names. Both full commit IDs, both CI URLs/run IDs, 11,776 runtime hashes, version b48bbf36baca67d5, valid-signature claims, stop-cran author/committer labels, and five unauthenticated assets agree with 02-delivery.json. Index hashes are present for both packages. These are receipt assertions, not signature/download checks performed by me.

**Recognition-only explanation:** The four bullets preserve who was quizzed and who supplied the distractor: 竜 receives 綸's りん; 陶 receives 耀's よう; 聡 receives 菊's きく; 綜 receives ふ in 21 pairs. Named dictionaries, 128/128 observations and examples 不/父 match 05's recognitionOnlyScreens and collisionReadingProvenance. B226–228 and B237 precedents are supported there. 耶's hold, 17 family IDs and lack of an established usable support word agree with both 04 and 05; the draft does not declare its words/readings invalid.

**Articles, readings and rejected candidates:** All five titles/readings, example phrases and translations, 聡明's na-adjective description, 経綸's formal/literary mark and 1868 Charter Oath, 競輪/栄養 contrasts, and 錯雑's typing-repair purpose agree with the quoted article evidence and supportMappings. news2 is correctly assigned to 錯綜 and 聡明; the three untagged words and absence of priority-tagged 綸/耀 spellings agree with 04. Retained 明/栄/経/錯/雑 links and ten required two-way constituent pairs agree with the supplied mappings/article excerpts. The twelve-reading split is seven recognition examples plus five source-only readings, with the right examples and source-only caveat.

The 33 rejected candidates reconcile to the stated 15 spelling cases, two archaic plus one rare, two names, 綸子, and twelve other untagged candidates. “Less usual spellings” reasonably groups rare, outdated, obsolete, search-only, alternative and ateji spelling reasons rather than falsely assigning one JMdict flag to all fifteen. The named examples/reasons and 綸子's qualified allocation explanation are supported. Many are indeed retained as recognition notes/examples.

**Typing and review history:** The owner exception, issue #93 URL, preserved NEEDS FIX verdict, explicit noncompliance, and unsafe generated えいか reason for withdrawing 栄華 all match 04's ownerExceptions, typingRuleExceptions, withdrawnRepairWords and findings. The draft correctly distinguishes owner acceptance from a changed reviewer verdict; this assignment does not reopen that judgment. Both reciprocal Alternative grades, modern-form hint/聰明 Wrong and 栄耀's rejected alternatives match 05.

The three distinct reviewer models, full-versus-retained scope, R4 full review, correctness/consistency deltas R5/R7/R8, comprehensibility R8-versus-R4 comparison, final per-path verdicts and listed fixes agree with 04. The optional items, one inaccurate evidence description, two stale evidence sections and B188 clarification are accurately compressed from findings. The three post-report summaries and absence of additional verdicts agree with procedureExceptions. The reconciliation link's exact commit/path/blob is bound by 06. “Three optional suggestions” is supportable as three grouped categories; it need not mean that no other optional observations existed.

**Integration and quiz limits:** Apart from F1's overcompressed equality claim, the two signed direct upstream commits, four outside-scope cards, superseded unpublished first merge, preserved B239 blobs/strokes, regenerated manifest and rerooted records match 04/05. Upstream edits are explicitly not reviewed in B239.

The inherited 竜 7/128 figures in 1,196-/1,200-card N1 decks and eight two-card pools before/after agree with 05. 陶's 13/128 is properly attributed to preselection, not final replay. The 216 arms × 128 draws, 12,544 unavailable = 8,448 + 4,096, 66/90 small-pool arms, 32 larger-pool arms, and full/reverse 2,191, starter 119 and N1 1,200 sizes match the replay record. The separate signed-front-matter projection uses starter 118; the draft does not conflate that separate check with the replay's 119-card pool. Unavailable draws are not presented as passes.

All five word-reading questions have four options in the three stated normal arms; the undersized arm has the correctly enumerated 4/3/2/2/4 option counts. Exact, primary-kana KanaOnly, reciprocal Alternative and listed Wrong grades agree with 05. “Other answers tried” is read in its new-word context, not as a claim about the existing ちょっと control. The JVM/browser-versus-Android/font/handset limitation is accurate.

## Files and ranges read

All paths below are under <writer-files>\b239-checkpoint-review-1cab47c75f17\.

Read fully, in the assigned order, one view call at a time:
- inventory.json: 1–EOF.
- 01-draft.md: 1–47; subsequently reread 39–47.
- 02-delivery.json: 1–42.
- 03-accounting.json: 1–11.
- 04-scope.json: 1–300, 301–600, 601–900; requested 901–1200 was truncated at 1136, recovered with 1137–1350; then 1351–EOF (requested through 1503). Subsequently reread 1480–EOF. No truncated text was left unread.
- 05-quiz-limits.json: 1–300, 301–600, 601–900, 901–1200, 1201–1500, 1501–EOF (requested through 1753).
- 06-article-evidence.json: 1–150, 151–300, 301–440.
- 07-remaining-grade.json: 1–184.

## Limits

This is consistency/factual-support review of the checkpoint draft against only the supplied packet, not fresh dictionary, repository, delivery, CI, signature or runtime validation. Files 02–07 are writer-supplied receipts, aggregates and article excerpts; I checked their assertions against the draft and each other, not their underlying computations or remote state. No links were fetched, hashes recomputed, downloads attempted, commands/tests run, files edited or other agents consulted. No card verdict was reopened, and no content was published. Models/reviewer history and owner authorization are accepted here as packet records, not independently authenticated events.