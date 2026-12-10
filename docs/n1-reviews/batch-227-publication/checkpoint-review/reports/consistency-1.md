B227 checkpoint round-2 facts/consistency wording review

Publication-wording verdict: CLEAN. No actionable findings or required replacements. This is review of the proposed summary only, not authorization to post.
Actual model: GPT-6.1 Sol (gpt-6.1-sol).
Reviewed draft SHA-256, as supplied by inventory.json: eb4050ac98c4e86377e10c4e533ec8de0360b6d473f77bcafb0bcb5e07183aa0. I did not recompute the hash.

Round-1 optional-note reconciliation
1. APPLIED: “not offered as quiz answers” is now “for recognition only; they are not quiz targets.” This accurately narrows the claim to the three cards' curated reading targets, without promising that those strings never appear elsewhere as distractors.
2. LIMIT RETAINED, not an open wording defect: links, public commits, CI, signatures, ZIPs and downloads were not independently checked by me. The delivery paragraph still attributes verification/download assertions to the delivery receipts; its commit IDs, CI URLs, version and counts match 02. No wording suggests I independently performed those checks.

Changed-sentence checks
• Added とりがひしょうする correctly reads 鳥が飛翔する. The suru explanation remains consistent with 04's suru-verb-frame disposition.
• “The other six frozen readings, all kun” is exact: 緋 あけ/あか; 翔 かけ.る/と.ぶ; 翠 かわせみ/みどり. All six dispositions are selected:false/sourceOnly:true, versus three selected on readings. Recognition-only is supported; it does not mean the spellings/readings are invalid or permanently excluded from future curricula.
• “The revised cue changed only the prompt shown to the learner, not how answers are graded” faithfully conveys 04's scarlet-spelling-cue finding. The bounded evidence is unchanged grades across the 24 probes and the six 緋色 hint changes R1→R2; the sentence does not need to imply a new grading algorithm. The within-R2 removal control has 12 changed hints and no changed grades, a different comparison. Neither establishes global synonym acceptance.
• The expanded Quiz-limits paragraph is numerically consistent with 04 and 05:
  – 750 × 128 = 96,000 total attempted draws.
  – 236 unavailable one-/two-card arms × 128 = 30,208 draws.
  – 12 unavailable larger-pool kun-request arms × 128 = 1,536 draws.
  – 30,208 + 1,536 = 31,744 unavailable; 05 reports no unavailable draws from other arms.
  – 260 small-pool arms minus 236 unavailable small-pool arms = 24 small-pool arms that did form questions. The draft correctly does NOT claim all small pools fail.
  – The larger-pool kun subtotal excludes the small-pool kun requests already included in 30,208, so there is no double counting.
  – All 12 listed selected-reading larger-pool arms formed 128/128 questions: each of ひ/しょう/すい in full and reversed full (2,139 cards), starter+target (119), and N1-only (1,148). Thus “119 to 2,139 cards” accurately describes the tested pool sizes, not an exhaustive sweep of every intervening size.
  – The separate 64-draw result for each selected reading in N1-only and N1-and-easier is explicitly supported by 04's pool-check limit. The four-distinct-option detail agrees with the R2 pool-boundary exhibit I directly read in the prior recheck; I did not reread that separate file this round. The draft correctly separates this check from the 128-draw replay rather than transferring four-option certification to the sparse arms.
• The retained 竜 リン/りゅう 15/128 comparison remains correctly attributed to N1-only parent/candidate arms. No addition supplies リン; no claim converts the inherited collision or unavailable requests into passes.

Unchanged-content regression check
Accounting still reconciles: 1,143 + 6 = 1,149 and 1,228 − 1,149 = 79. Name-use remainder and separately counted pre-existing members/妖 match 03. Word examples, emerald/jade distinction, whole-word かわせみ, six reciprocal links, spelling cues, scoped three-reviewer claims and native-device exclusions remain consistent with 04. Delivery/reconciliation links retain the intended repository, content/receipt commit targets and CI run URLs. No new completion, linguistic-certification, arbitrary-pool or handset claim was introduced.

Optional notes
• Katakana/hiragana: no correction needed. ヒ/ショウ/スイ and リン are conventional on-reading notation; 05 uses normalized keys ひ/しょう/すい, and りゅう is the replay key. These are script presentations of the same readings, not different answers. Writing リュウ instead of りゅう would be cosmetic and would diverge from the literal replay-key presentation.
• “In the larger pools” is naturally scoped by the immediately preceding “broader replay.” If desired, “In the tested larger pools” would make the bounded interpretation even more explicit, but the current wording is not an actionable overclaim.

Exact fresh-read extent and limits
Read every file completely in the requested order, one direct in-place view call per response: inventory.json; 01-draft.md; 02-delivery.json; 03-accounting.json; 04-scope.json; 05-replay-unavailable.json. No tool output truncation or permission denial. Inventory describes the five content files as 13, 42, 11, 665 and 139 lines respectively; all were returned in full. Did not read the optional diff. The stated 02–04 byte identity to round 1 is supplied provenance, not a byte comparison I executed; I freshly read them anyway.

No commands, Git, edits, external fetches, posting or other reports used. 05's aggregation is supplied writer evidence with public source URLs/hashes, not a replay/aggregation performed by me. Other reviewers' scope is assessed from 04, not newly inspected original reports. This review issues no new article verdict or delivery certification.