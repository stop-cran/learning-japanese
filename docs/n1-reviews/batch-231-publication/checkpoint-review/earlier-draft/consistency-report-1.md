Snapshot: packet b231-checkpoint-review-a0c8715f2582 (receipt commit a0c8715f25829925eb9702c7cdcc8012ca562092)
Verdict: NEEDS FIX

Two factual-support gaps remain in the checkpoint draft. Neither changes the earlier article verdicts.

## Findings

1. **Medium — post-review edits, manifest repair and rerun history are unsupported by this packet.** Exact draft sentences (01-draft.md:13): “After the rechecks, the owner edited words/交差点.md and words/次.md.” “The second edit left `manifest.json` stale, so its CI run failed; the author pushed a manifest-only fix (d29ebdae) and merged that main into the reviewed revision.” “The merge changed no reviewed kanji card, word article or stroke file, so the reviews were not repeated; the gates, tests, link checks and quiz witnesses were rerun on it.” Evidence: 04-scope.json:1201–1334 records the reviewed 66dbf380 merge, review limits and finding dispositions, but no subsequent owner-edit chronology, d29ebdae fix, failed run, later merge or rerun record. 02-delivery.json:1–42 identifies the two delivered commits, CI URLs and delivery receipts, without establishing those intermediate events. 06-article-evidence.json:1–453 binds article excerpts and the reconciliation link, but does not supply that history or unchanged stroke-tree evidence. These claims may be true; they are not established by 02–06. **Remedy:** add packet evidence for the relevant commits/diffs, failed CI, merge identity, unchanged reviewed articles/strokes and rerun outcomes, then recheck those claims; otherwise omit these three sentences. Confidence: high in the support gap, not a judgment that the history is false.

2. **Low — prior B230 withdrawal is not established.** Exact draft sentence (01-draft.md:13): “The consistency review again found that the old hand-off linter rejects the optional `phonetic` field and `phonetic-compound` tag on the five new cards, and withdrew the finding, as in B230, because the current content format documents both.” Evidence: 04-scope.json:1201–1334, finding `v1-phonetic-lint`, supports withdrawal of B231 V1 and identical diagnostics on published B230 controls. It does not record a reviewer withdrawing a finding during B230. Published-control failures and a previous review disposition are different facts. **Remedy:** delete “as in B230”, or supply evidence of that earlier withdrawal. The rest of the sentence is supported. Confidence: high.

## Other checks

The supplied evidence supports the accounting (1,167 = 1,161 + 6; 1,228 − 1,167 = 61), five-kanji/eight-word scope, six selected readings and eight unquizzed frozen readings split into six recognition examples and two source-only readings. It supports the whole-word 山葵 distinction, withheld 萌/蒼 prompts, withdrawn standalone 萩 word and small-pool 榛 collision, typing-hint descriptions, thirteen required reciprocal interactions, article revisions and recorded reviewer dispositions.

The content/receipt commit and CI URLs match 02-delivery.json; the reconciliation URL matches 06-article-evidence.json. Both delivery entries record 11,674 runtime hashes and contentVersion `13f4bc508687df96`, valid signatures and unauthenticated package downloads. No conflicting release identity appears in the packet; the draft contains no direct release URL requiring correction.

The quiz figures agree with 05-quiz-limits.json: 684 arms × 128 draws; 28,800 unavailable = 26,752 + 2,048; inherited 竜 collision counts 14/128 and 11/128 at pool sizes 1,161 and 1,166; larger selected-reading pools of 119–2,157 cards; and twelve 64-draw pool-boundary arms, all available with zero recorded attested wrong choices. The draft correctly treats unavailable draws as unavailable, not passes, and explicitly withholds native Android, font and handset acceptance. It does not claim that the inherited collision was fixed.

## Optional suggestions

“Eight dictionary names” (01-draft.md:13) could be “eight occurrences of three dictionary names”: the evidence counts 字通 five times, 説文解字 twice and 名義抄 once. The existing parenthesis makes the intended meaning recoverable, so this is a clarity suggestion, not an additional factual finding.

## Exact reading coverage

All files were read completely and in the required order, using only direct views inside this packet:
- inventory.json: 1–EOF.
- 01-draft.md: 1–15.
- 02-delivery.json: 1–42.
- 03-accounting.json: 1–11.
- 04-scope.json: 1–300, 301–600, 601–900, 901–1200, 1201–1334.
- 05-quiz-limits.json: 1–300, 301–600, 601–742.
- 06-article-evidence.json: 1–300, 301–453.

## Limits

This is a factual-support and consistency review of the draft against the supplied packet, not a new article review or independent delivery audit. No external links, original receipts/reports, Git history, CI runs or release assets were retrieved; no commands, tests, edits, additional agents or device checks were performed. Packet hashes, execution results and historical summaries are supplied evidence, not independently recomputed facts. The two findings identify missing support, not disproved events.