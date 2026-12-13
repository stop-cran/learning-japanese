Snapshot: packet b240-checkpoint-review-d40365ae84a7 (receipt commit d40365ae84a7ec9a5471701597e21306ff92a965)
Model: GPT-6.1 Sol (gpt-6.1-sol)
Verdict: NEEDS FIX

## Findings

1. **The word-summary bullet drops the contraction qualifier.**
   - Draft sentence (01-draft.md:16): “It shows 勺's シャク with the existing card 一, whose いち shortens to いっ before k, s, t and p sounds.”
   - Problem: This presents contraction as unconditional in those environments, whereas the article and the review disposition deliberately say “often.” It also conflicts with the draft's own later description of the corrected wording at line 32. This is a wording regression in the checkpoint, not a reopened article verdict. Confidence: high; severity: low.
   - Evidence: 06-article-evidence.json:125–132, quoting words/一勺.md:22; 04-scope.json:822–827, the ichi-contraction disposition. Both preserve “often” and the 一合 contrast.
   - Proposed fix: “It shows 勺's シャク with the existing card 一; before k, s, t and p sounds, いち often shortens to いっ, as in 一勺.”

2. **The dictionary-absence statement exceeds the bounded search.**
   - Draft sentence (01-draft.md:16): “Digital Daijisen has no heading for 一勺, so the article cites the Seisenban Nihon Kokugo Daijiten with a dated note, under the dictionary fallback the owner approved at batch 221.”
   - Problem: The packet establishes absence only on the checked pages, not absence from the dictionary everywhere. The article itself preserves that boundary. Confidence: high; severity: low.
   - Evidence: 04-scope.json:107–132 (supportMappings and untaggedJustification) says “in the checked pages”; 06-article-evidence.json:133–140 quotes words/一勺.md:34, specifying Weblio for 一勺/一杓 and Kotobank for 一勺, checked 2026-12-13.
   - Proposed fix: “No Digital Daijisen heading for 一勺 was found on the checked Weblio and Kotobank pages, so the article cites the Seisenban Nihon Kokugo Daijiten with a dated note, under the dictionary fallback recorded for batch 221.” The packet records the B221 fallback but does not reproduce the original owner-approval message; “recorded” is the most directly supported attribution here.

3. **Two of the eight article-explanation claims are not fully evidenced by this packet.**
   - Draft sentence (01-draft.md:24): “Each of the eight articles gives the reason and says that the two words are not interchangeable.”
   - Problem: The extracts support this explicitly for six cards, but the まもなく extract stops after the opening acceptance line, and the 直 extract includes its reason but not the non-interchangeability sentence. The screen and grades establish the declarations and behavior, not the presence of the missing explanatory prose in those two articles. This is an evidence-completeness finding only, not a claim that either article lacks the text. Confidence: high; severity: low.
   - Evidence: 06-article-evidence.json:461–502 quotes only words/まもなく.md:44 and words/直.md:39 beyond their title/declaration fields. Compare the fuller explanations quoted for the other six at 06:335–459. The screen in 04:1146–1240 and the Type data in 05 establish semantics/acceptance but do not supply those omitted article sentences.
   - Proposed fix: Extend the packet excerpts for まもなく through its reason, direction and non-interchangeability sentences, and for 直 through its direction and non-interchangeability sentences. Then the draft sentence can remain. Alternatively narrow the draft to the demonstrated shared explanation: “The 只今 article explains the eight acceptances and says that this does not make the words interchangeable.” That is directly quoted at 06:58–80.

## Optional suggestions

- The final limitations paragraph could also disclose the metadata scanner's remaining strict-assertion result: fifteen whole-run matches, thirteen inherited and two naming 字通 as a source (04-scope.json:768–778). The present draft does not claim that every gate passed, so this is optional transparency, not a fourth factual error.
- If space permits, state that the 119-card starter trial pool and the separate signed-front-matter check's 118-card Starter pool are different reported pools. The draft's 119 is correct for the 304-arm replay; it must not be changed to 118 merely to match the separate check (05:35–52 versus 05:801–849).

## Cross-check results

Except for the bounded wording/evidence issues above, I found the draft consistent with the supplied packet:

- Accounting: 1,203 delivered + 25 absent = 1,228 frozen additions; 1,197 N1 + six retained N2 = 1,203. All twenty-five individual remaining records have grade 9, and the supplied KANJIDIC2 definition supports “name-use (jinmeiyō).” Four pre-existing members and 妖 are separately accounted for (03 in full; 07 in full).
- Delivery: both commit IDs, both CI URLs/run IDs, version 695d362adbef3ffd, 11,782 verified runtime hashes, valid-signature claims, stop-cran author/committer and five unauthenticated assets with an index hash agree with 02. The reconciliation link targets the content commit and is bound as the same blob at the receipt commit in 06:561–570. These are supplied receipts, not live verification by me.
- Recognition-only rationale: B204's hold, 舜/茄/諄/赳's unchanged blocking grounds, the fifteen 勺/セキ pairs and the 只/暫 pair, and the initial N1 rates 16/8 versus 7/4 match 04's selectionReason and 05's initial screen. The named source attributions and the 但/徒 note agree with the ledger/card extracts. No empty or unavailable selection is represented as a successful question.
- Word summaries, examples/readings/translations, ichi1 on 只今's spelling and reading, usually-kana labels, no priority-tagged 勺 spelling, four reciprocal pairs, the ただ spelling note, three-reading allocation, source-only シ words and the separate くむ note otherwise match 04–06.
- Rejected candidates: 32 = three containing 勺 + 29 containing 只. The latter partition is sixteen alternative spellings + five proverb forms + one quotation + three untagged note/example words + 只管打坐 + 只今帰りました + two archaic words. The examples and rejection reasons match the list. “Two archaic words” includes the separately identified 只今 read しこん, not the newly authored ただいま card.
- Typing: all eight accepting cards and four near-synonym groupings, reverse non-acceptance, and the three deliberate exceptions/reasons match the screen, quoted learner text and grades. Exact, Alternative, KanaOnly and Wrong are not conflated. The ablation has 71 cases per stage: sixteen changed grades (eight written alternatives and eight kana-only matches), with the other 55 unchanged.
- Review history: the three facets/models, initial scoped full pass and two delta passes, final CLEAN cells, post-first-review fixes and facet attribution, four applied/five declined optional suggestions, originally unverified 只 clause, nine task-completion summaries with two classified restatements, set-aside capture, and three reports written after completed context compaction match 04. The first capture's defect is in its binding/span, not a different final report. I did not reopen card verdicts.
- Final replay: 304 arms × 128 draws; 12,544 unavailable = 9,472 + 2,048 + 1,024; 9,472 = 74 × 128, out of 134 small-pool arms. The four larger proposed pools and sizes are correctly named. The 7/4 N1 rates, eight 竜 and fourteen 錯 constructed pairs, signed-card empty-declaration check, word questions' four-option results and undersized 只今 three-option result all agree with 05.
- Rare glyph/lint: none of the four new articles has a scanned rare code point; retained 今's U+201A2 is already at base. The dated linter rejection on the two new cards and nine controls and current-validator zero match 04. The native/font/handset limitation is correctly preserved.

## Files and ranges read

All paths were under exactly:
<writer-files>\b240-checkpoint-review-d40365ae84a7\

Read in the requested file order, one view call per response:
- inventory.json: 1–EOF (requested 1–300).
- 01-draft.md: 1–47 (requested 1–300).
- 02-delivery.json: 1–42 (requested 1–300).
- 03-accounting.json: 1–11 (requested 1–300).
- 04-scope.json: 1–300, 301–600, 601–877, 878–1100, 1101–1300, 1301–1496. The 601–900 request was tool-truncated with an explicit continuation at 878; I continued there rather than treating the truncated response as a complete read.
- 05-quiz-limits.json: 1–300, 301–600, 601–900, 901–1200, 1201–1500, 1501–1800, 1801–2100, 2101–2292.
- 06-article-evidence.json: 1–200, 201–400, 401–572.
- 07-remaining-grade.json: 1–174.
- One subsequent targeted reread within the same allowed packet: 06-article-evidence.json:460–515.

## Limits

This is a checkpoint-draft consistency/factual-support review only. I read only the eight allowed packet files, performed no edits, Git, shell commands, web fetches, tests or delegation, and did not publish anything. I checked the statements against supplied records; I did not independently verify hashes, assets, signatures, CI results, live links, source captures, owner approval, original reviewer transcripts, the full dictionary, native Android behavior or fonts. The article excerpts are selected evidence, not full articles, and the quiz summaries are the writer's finite JVM evidence. Existing B240 card-review verdicts were not reopened. No factual correction beyond the three findings is requested.