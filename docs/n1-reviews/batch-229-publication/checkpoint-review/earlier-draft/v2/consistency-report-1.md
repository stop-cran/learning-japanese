Snapshot: packet b229-checkpoint-v2-review-a7701e71692e (receipt commit a7701e71692e257097d2fee91dd51a2ef97a19a3)

Verdict: NEEDS FIX

All three original findings are **resolved**. Two changed claims still need qualification or supporting excerpts.

### Original findings

| Finding | Status | Evidence |
|---|---|---|
| Omitted repeated-report procedure exception | Resolved | The revised procedure sentence includes parallel reads, changed read order and repetition in a task-completion summary, matching `04-scope.json`, `limits[8]`. |
| Botanical descriptions and typing hints unsupported by the packet | Resolved | `06-article-evidence.json`, `articleLines`, supplies the relevant published descriptions, titles, hints and 外→外苑 passages. |
| Reconciliation link target unverified | Resolved | `06-article-evidence.json`, `linkTargets[0]`, identifies the exact URL/path as a blob at the linked content commit and reports the same blob at the receipt commit. This is supplied verification, not a live check by me. |

Both prior optional suggestions were applied: the separate source-only explanation of `う.つ` agrees with `04.readingDispositions`, and the linter/validator distinction agrees with `04.limits[7]`.

### New findings

**Low — categorical reading-safety claim exceeds the recorded check.**

Passage: “four distinct options, **none of them another valid reading of the kanji**”

Evidence: `05-quiz-limits.json`, `poolBoundaryArms[*].attestedWrongChoices`, records zero **attested** wrong choices. Its `poolBoundaryLimits` explicitly disclaims an exhaustive option guarantee. Zero detected collisions supports the bounded trial result, not an unrestricted linguistic assertion.

Remedy: replace with “four distinct options, **with no attested alternative reading offered as a wrong answer in those trials**”.

**Low — “only in their notes” lacks supporting article excerpts.**

Passage: “those cards mention these readings **only in their notes**”

Evidence: `04-scope.json`, finding `collision-provenance`, says the published 舗/陶 cards already mention the readings and describes the reviewer’s Kanjipedia checks. It does not establish their exclusive location within those cards. `06.articleLines` contains no 舗 or 陶 excerpts.

Remedy: supply their published front matter, reading rows and relevant Notes passages, or use the supported wording “the published cards also mention these readings” without “only in their notes”.

### Optional evidence clarification

The 外 hashes differ: `04.articleVerdicts` gives `56f12b…5462f8`, while `06.articleLines` gives `e78df3…2189b1`. Explain whether these represent normalized runtime content versus raw file bytes. This does **not** establish a content regression, and the quoted 外 passages agree.

Otherwise, the changed glosses, recognition/source-only distinction, applied optional changes and procedure disclosure match the packet. Accounting, delivery SHAs/URLs, version, runtime-hash count and quiz arithmetic remain consistent: **1,151 + 6 = 1,157**, **1,228 − 1,157 = 71**, and **9,856 + 3,072 = 12,928**.

### Read coverage and limits

Read afresh, completely and in the required order:

- Packet `01-draft.md`, `02-delivery.json`, `03-accounting.json`: **1–EOF** each.
- `04-scope.json`: **1–160, 161–320, 321–480, 481–640, 641–688**.
- `05-quiz-limits.json`: **1–EOF**.
- `06-article-evidence.json`: **1–EOF**, through its closing brace, using range **1–160**.
- Sibling `b229-checkpoint-v2-draft.diff`: **1–EOF**.

This was a packet-consistency review, not independent verification of GitHub objects, publisher sources, executions or hashes. No edits, Git, commands, web requests, posting or other agents were used.

Model: **GPT-6.1 Sol (`gpt-6.1-sol`)**.