Snapshot: packet b237-checkpoint-review-50f276175eaa (receipt commit 50f276175eaaf776e129ded61bed58fa0af656bc)
Model: GPT-6.1 Sol (gpt-6.1-sol)
Verdict: NEEDS FIX

## Findings

1. **Incorrect timing of upstream changes — low severity, high confidence.**
   - Draft sentence (01-draft.md:28): “After the reviews, 15 commits reached main: three owner commits to word cards and four merged pull requests, #88, #89, #91 and #92, …”
   - Problem: The packet explicitly says main moved **during** review. The later event was merging that newer main into the reviewed revision. The draft conflates upstream arrival with post-review integration.
   - Evidence: 04-scope.json:993–1002 explicitly dates the upstream movement “during the review”; 04-scope.json:1209–1311 records the fifteen upstream commits, four PRs and subsequent integration identity; 1438–1445 distinguishes the reviewed snapshot from the unreviewed integration merge.
   - Proposed fix: “During the reviews, 15 commits reached main: three owner commits to word cards and four merged pull requests, #88, #89, #91 and #92, … After the reviews, the writer merged that newer main into the reviewed revision.” Keep the existing unchanged-blob and mechanical-recheck qualifications.

2. **Observed comparator pairs overstated — low severity, high confidence as a packet-support finding.**
   - Draft sentence (01-draft.md:28): “No reviewer saw this pair; it is left, with the similar pairs of 私 and 僕 against こちら and こっち, to the final reconciliation.”
   - Problem: The packet demonstrates the newly drawable 麿→こっち pair, the reviewed 麿→こちら pair and published 私→こちら/こっち pairs. It includes 僕 in the requested future consistent decision, but does not establish that the analogous 僕 pairs were observed/drawable. The draft converts the reconciliation scope into an assertion of existing similar pairs.
   - Evidence: 04-scope.json:1444 (the full postReviewIntegration limit beginning “Upstream #91’s exclusions…”) explicitly separates those observed pairs from “a consistent decision for 私, 僕 and 麿 against こちら and こっち” deferred to reconciliation. Neither 05’s deliveredMerge nor 06 supplies 僕 pair observations.
   - Proposed fix: “No reviewer saw this pair. It is deferred to final reconciliation, which will consider a consistent policy for 私, 僕 and 麿 against こちら and こっち; the packet also records 麿 against こちら and published 私 against both words.” Alternatively, retain the original sentence but remove 僕 from the claim about recorded similar pairs and mention it separately as reconciliation scope.

## Optional suggestions

- The review paragraph correctly reports the two additional correctness task-completion summaries, but presents only that procedure caveat. Consider adding: “Four of the six substantive reports were written after context compaction; the linked reconciliation records those boundaries and the limits of supplied hashes and runtime evidence.” 04-scope.json:993–1002 records which reports, along with the distinction between the consistency reviewer’s reported R3 read-order deviation and the execution record showing the required order. Do not turn that disclosure into an established process breach. This is a transparency suggestion, not a new article-review finding.
- To avoid confusing accounting with deck sizes, optionally label the leading 1,189 as “delivered frozen additions placed at N1.” The later 1,189→1,194 figures are complete before/after N1 test decks, not a contradiction in the additions count.
- “Gates … were rerun” is supported and does not claim they all passed. Keep that wording; do not change it to an all-green assertion. The packet preserves lean-lint exit 1 and strict-metadata assertion exit 1 (04-scope.json:999 and 1446).

## Checks with no additional finding

**Accounting and delivery.** 1,195 delivered + 33 absent = 1,228 frozen additions; 1,189 N1 + 6 retained N2 = 1,195. Four pre-existing members and 妖 are separately counted, and all absent entries are grade 9 (03-accounting.json:1–11). The content/receipt commit IDs, both CI URLs, common contentVersion 26f07febc52b4a3e, 11,757 verified runtime hashes, valid stop-cran signatures and five unauthenticated package assets including an index agree with 02-delivery.json:1–42. The reconciliation link targets the content commit’s recorded blob and is also present at the receipt commit (06-article-evidence.json:407–419). These are supplied receipts, not live verification by me.

**Article descriptions and links.** The five descriptions agree with the extracted learner passages: 颯爽’s refreshing bearing, たる grammar and two examples; 馨香’s fragrance sense, everyday 香り and selected けいこう; 優駿’s racehorse sense/Japanese Derby example; 首魁’s ringleader sense and non-anatomical 首; 麿’s historical pronoun, suffix, alternate spelling and construction hint (06-article-evidence.json:7–132, plus 04-scope.json:1020–1024 for the remaining 馨香 quotation). The retained 優/爽/首/香 links and 麻/呂 alternate-spelling explanations match 06:335–405. Nine reciprocal pairs match 04:306–343 and 05’s count; 麻/呂’s explanatory links are not miscounted as literal constituent pairs of the 麿 spelling.

**Reading split and reasons.** Two selected readings, eight recognition-with-example readings and four source-only readings total fourteen; the twelve unselected readings are assigned to the correct kanji. The draft’s undotted learner forms さっと/かおる/すぐれる do not change their underlying dotted dictionary forms. 麿’s no-on-reading claim is supported by its empty onyomi array and sole まろ row (06:303–333), not merely by an empty quiz selection. The absent questions for 颯/馨/魁, the historical ふく/か collisions and the hypothetical 賄/魁 カイ pair match 04:995 and 06’s Notes. “Every trial run” is correctly bounded to the stated two-card pair, not the N1 deck. 馨香’s けいきょう assigns きょう to 香, as the source-only explanation says. See 04:32–193; 05:752–791; 06:133–333.

**Rejected support words.** The seven names and summarized reasons match rejectedSupportCandidates: 駿馬, 駿足, 魁, 花魁, 容貌魁偉, 馨しい and 颯と (04:1157–1207; 05:792–826). The 駿馬 comparison does not imply a universal ban on multiple readings. The 駿足/俊足 wording asserts a shared lexical entry, not unrestricted identity of every sense; 06:243–249 explicitly preserves the swift-horse spelling restriction. No additional candidate is implied to have been authored.

**Typing and word-reading correction.** 麿’s structural hint and 麻呂 Wrong grade agree with the typed-answer rows; まろ/マロ remain KanaOnly, not Exact. 馨香’s けいきょう Wrong grade is correctly presented under the exercise’s chosen けいこう reading, not as a claim that the alternate dictionary reading is invalid (05:619–751). The draft correctly corrects the closure’s overbroad undersized-pool wording: full deck in both orders and the word+猫/犬/山 arms give four options in all 64 draws; only 麿+カメラ/ホテル gives two, まろ and まろう; the other four new words still give four in that undersized arm (05:211–618). This is not a new app fix or changed grading behavior.

**Trial numbers and limits.** The 298 arms ×128 draws, 15,488 unavailable draws and split 11,392+4,096 agree with 05:28–57; those equal 121 wholly unavailable arms, not passes. Larger selected-reading pools range from 119 to 2,185, including the 120-card padded 駿 arm, and every listed selected arm forms 128/128 questions (05:58–137). The separate 64-draw N1-only/N1-and-easier check expressly defines available as four distinct options and reports zero attested wrong choices (05:164–210). 竜’s 11/128→9/128 at deck sizes 1,189→1,194 matches 05:138–163. None of the additions’ listed readings supplies リン. The JVM/native/font/handset boundary is retained.

**Reviews and integration, aside from Findings 1–2.** Three independent reviewer identities/models are recorded: claude-opus-5.5 correctness, gpt-6.1-sol consistency and gemini-4-neon comprehensibility (04:344–348). The packet supports three initial plus three delta reports, not six different reviewers. The draft does not claim otherwise. Its attribution of actionable findings, applied optional changes, three declined suggestions, final optional punctuation suggestion, live sound-shift recheck, no actionable consistency finding, final scoped verdicts and two extra correctness summaries agrees with 04:1010–1197 and the per-article verdict records. The packet also preserves unverified glyph identification; no claim in the draft certifies it.

The merge’s unchanged reviewed kanji/word/stroke blobs, eight upstream exclusion changes among seventeen non-B237 word edits, rerun mechanical checks and lack of repeated independent reviews are explicitly supported (04:1351–1451). 05:18–27 binds delivered content to that merge tree, states kanji/stroke equality and reports word-reading/typing output byte-identical on rerun. The draft appropriately distinguishes reviewed-revision reading checks from those delivered-tree bindings rather than pretending reviewers reviewed the newer-main interaction. The new 麿→こっち interaction and its reconciliation deferral are disclosed.

## Files and ranges read

Only the assigned packet folder was accessed. All seven files were read in the requested order, entirely, using one view call per response and requested chunks of at most 300 lines:

- inventory.json: 1–EOF.
- 01-draft.md: 1–32 (requested 1–300).
- 02-delivery.json: 1–42 (requested 1–300).
- 03-accounting.json: 1–11 (requested 1–300).
- 04-scope.json: 1–300, 301–600, 601–900, 901–1200 (tool output truncated), then 1162–1350 to recover/continue, and 1351–EOF (requested through 1452). Additional focused rereads: 990–1020 and 1430–1451. The truncated first output was not treated as complete; its continuation was read.
- 05-quiz-limits.json: 1–300, 301–600, 601–829.
- 06-article-evidence.json: 1–200, 201–421.

## Limits

This is a packet-grounded wording/consistency review only. I did not reopen card verdicts, inspect other reviews or files, recompute hashes, run Git/shell/tests, fetch web pages, verify live GitHub/CI/signatures/assets, edit the draft or use other agents. The evidence is writer-compiled; statements about runtime behavior and integration are supported here as reported finite trials and recorded bindings, not independently reproduced results. Finding 2 means the exact claimed 僕 observations are unsupported by this packet, not that those pairs are impossible. Earlier task history was not used as substitute evidence for this assignment.