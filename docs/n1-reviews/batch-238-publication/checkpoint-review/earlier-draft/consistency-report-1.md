Snapshot: packet b238-checkpoint-review-24325acf8d1a (receipt commit 24325acf8d1a172d751cf01cf99166c4e964e5bc)
Model: GPT-6.1 Sol (gpt-6.1-sol)
Verdict: NEEDS FIX

## Findings

1. **Unsupported signer/verifier attribution.** Draft sentence (01-draft.md:29): “The delivery receipts record GitHub's verification of the `stop-cran` signatures and unauthenticated download of all five package assets, including the index.” The packet establishes author and committer `stop-cran`, signature status `valid`, and unauthenticated package downloads; it does not identify the signing principal or expressly identify GitHub as the signature verifier. Author/committer identity is not itself signature identity. Evidence: 02-delivery.json:2–20 and 22–40, especially author/committer/signature fields at 4–6 and 24–26. Proposed fix: “The delivery receipts record valid signatures for both commits, whose author and committer are `stop-cran`, and unauthenticated download of all five package assets, including the index.” Alternatively supply explicit GitHub verification and signer evidence before retaining the stronger attribution. Confidence: high about the packet's evidentiary boundary; no allegation that the underlying signatures are invalid.

2. **Ambiguous overstatement of what the 翠黛 article already says.** Draft sentence (01-draft.md:37): “…repeating on the 黛 card that JMdict marks the eyebrow-ink sense of 翠黛 and 青黛 obsolete, which the 翠黛 article already says.” This can state that the 翠黛 article already explains the obsolete status of both words. The quoted article passage establishes only 翠黛's own first sense, and the recorded disposition expressly uses that narrower rationale. Evidence: 06-article-evidence.json:64–67 (article line 25); 04-scope.json:455–459 (`seitai-obsolete-note` decision). The rejection records independently support 青黛's obsolete first sense, but do not establish that this is already said in the 翠黛 article. Proposed fix: “…adding on the 黛 card that JMdict marks the eyebrow-ink senses of 翠黛 and 青黛 obsolete. The 翠黛 article already explains its own obsolete sense, and the 黛 paragraph follows Digital Daijisen's senses; the reviewer accepted leaving it unchanged.” Confidence: high.

3. **Remaining-kanji classification is not established within this packet.** Draft sentence (01-draft.md:3): “1,197 of 1,228 frozen additions now have cards; 31 name-use kanji remain.” The arithmetic and absence count are supported, but the accounting labels the remaining entries only as all grade 9. No packet file defines grade 9 as name-use or lists those 31 entries with that classification. Evidence: 03-accounting.json:4–10; 04-scope.json:426 (“31 frozen additions remain…did not revisit them”). Proposed fix: “…31 frozen additions remain,” or “…31 grade-9 additions remain.” If “name-use” is desired, add the missing classification evidence. Confidence: high that the explicit classification is absent; this is not a claim that the classification is false.

## Other statements checked

The delivered/frozen/remaining arithmetic is consistent: 1,197 + 31 = 1,228 and 1,191 + 6 = 1,197; four pre-existing source members and 妖 are separate. Content/receipt commit IDs, both CI URLs/run IDs, 11,763 runtime hashes, version 59ed5d0ffecb62da and five downloadable assets match 02–03. The reconciliation URL matches the bound blob target in 06. These are supplied receipt assertions, not independent remote checks by me.

Both word descriptions, readings, the democracy example, priority news2 on 黎明 spelling and reading, 翠黛's selected mountain sense and obsolete first sense, the anthology/story names and readings, and absence of priority tags for 黛 forms match 04 and 06. Retained 明/翠 links and all four required reciprocal pairs agree with the mappings and quoted retained passages. The twelve rejected candidates are counted correctly: 黎明期, 黎民, 黎元, 黔黎, 萌黎, 黎族, 黎巴嫩, 黎明会, 黛, 黛青, 青黛 and 粉黛. Their stated reasons agree with both repeated rejection records. The retention sentence is accurate but non-exhaustive: 黎明期 also remains a note in words/黎明.md and 黛青 a comparison in words/翠黛.md. No independent claim of secondary spelling being incorrect or rare is made.

The reading split matches 04: レイ and タイ selected, both kun question lists empty, まゆずみ recognition-only, リ and くろ.い source-only. The named sources and the checked-JMdict limits are preserved. Writing くろい in prose rather than dictionary stem notation くろ.い is not a factual error.

The numeric quiz claims agree with 05: 426 arms × 128 draws; 18,816 unavailable = 17,792 small-pool + 1,024 non-selected kun draws. The latter are eight arms; the former 139 unavailable small-pool arms, not all 163 small-pool arms. The draft does not incorrectly imply that all small pools fail. The 17 selected larger-pool arms split 13 黎 and four 黛; nine named padded リ-holder pools each have 120 cards, and larger-pool sizes span 119–2,187. All selected-arm draws form questions with zero recorded attested wrong options. The separate four boundary arms each have 64 available four-distinct-option draws. Name reading れ remains outside the protected map.

竜's N1 collision counts 9/128 and 7/128, deck sizes 1,194 and 1,196, eight two-card pairs, and their two-option questions agree with 05. 霊's 5/128 and 7/128 figures and the limited statement that the first recorded colliding example in each deck offers ろう are correct. The draft does not generalize that all five/seven collisions are necessarily ろう; 05 expressly records only the first colliding example. Neither new card supplies the colliding keys.

The word-reading claims correctly separate full/forward/reverse/four-card arms (64 draws, four options) from the deliberately undersized camera/hotel arm: 黎明 one option, 翠黛 four. Exact/KanaOnly/Wrong grades agree with the supplied typed-answer rows, including historical りめい and same-reading but different-word 衰退. The final native/handset/font caveat agrees with 04–06.

The review paragraph matches the recorded three facets/models, six scoped article verdicts, R2-full/R4-delta procedure, resolved/withdrawn suggestions and writer-only supplementary records. The sentence about no actionable defect is compatible with optional suggestions and previously UNVERIFIED link evidence; it does not turn those into defect findings. The correctness compaction disclosure is consistent with the packet's limits. I did not reopen or independently adjudicate those prior card reviews.

## Optional suggestions

- Say “In each of the larger-pool arms, the applicable selected reading formed a question…” rather than “the two selected readings formed a question…of each of their 17 arms” to remove a momentary ambiguity about both readings being tested in every arm.
- The opening review sentence could explicitly say “the four new articles in full and retained 明/翠 only for changed passages and direct interactions.” Current wording is broadly accurate, but the packet's exact scope is clearer.
- If completeness of the retention summary matters, add the 黎明期 note in 黎明 and the 黛青 comparison in 翠黛. Their omission is not a contradiction.

## Files and ranges read

Only files within <writer-files>\b238-checkpoint-review-24325acf8d1a\ were read, fully and in the requested order, one view call per response:

inventory.json: 1–EOF (requested 1–300);
01-draft.md: 1–43 (requested 1–300);
02-delivery.json: 1–42 (requested 1–300);
03-accounting.json: 1–11 (requested 1–300);
04-scope.json: 1–300 and 301–578;
05-quiz-limits.json: 1–300, 301–600, 601–900 and 901–989;
06-article-evidence.json: 1–220.

## Limits

This is a consistency/factual-support review of the checkpoint draft against the seven-file packet, not a new article review or independent verification of the packet's assertions. No edits, Git, shell commands, tests, web fetches, images, outside files or other agents were used. I did not recompute hashes, inspect actual commits/CI/releases/signature verification, replay quiz draws, or read original reviewer reports. Citations refer to packet file line positions; quoted article line numbers are identified separately. Unsupported-attribution/classification findings request narrower wording or supporting evidence, not reversal of the card verdicts.