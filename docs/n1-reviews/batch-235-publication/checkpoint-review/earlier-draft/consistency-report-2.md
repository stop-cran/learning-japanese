Snapshot: packet b235-checkpoint-review-2384dd1714d6 (receipt commit 2384dd1714d6221edc68c7feff196fd7792efbf9)
Verdict: NEEDS FIX

## Findings

**F1 — Low severity: unsupported usage-frequency claim.**

Exact draft sentence (`01-draft.md:5`): “**遼遠** (りょうえん, ‘far distant; remote’) is mainly a word to recognize, most often in the phrase 前途遼遠 (ぜんとりょうえん), ‘the road ahead is long’; in conversation, 遠い or はるか is the everyday choice.” (Quotation marks normalized here only.)

Evidence: `06-article-evidence.json:14–27` quotes the article's meaning and register guidance: 前途遼遠 is a dictionary example and a phrase to recognize, introduced as “for example,” not the most frequent context. `04-scope.json:129–152` supports the dictionary/example-based selection rationale but supplies no comparative usage-frequency evidence. The packet therefore supports the example, reading, gloss and register guidance, but not “most often.”

Remedy: replace “most often in the phrase” with “for example in the phrase.” No article change or new research is needed. Confidence: high; this is an evidentiary overstatement, not a finding that the frequency claim is necessarily false.

## Remaining factual checks

No other actionable discrepancy found against the supplied packet.

- Accounting reconciles: 1,185 + 43 = 1,228 and 1,179 + 6 = 1,185. The four pre-existing source members and 妖 are separately identified; the absent entries are recorded as grade 9.
- Both commit IDs, both CI URLs, content version `a38218bd26af2e92` and 11,727 verified runtime hashes match `02-delivery.json`. Its two delivery records support valid stop-cran signatures and unauthenticated downloads of five assets, described in the draft as the index plus four packages. The draft's reconciliation link matches the bound blob in `06-article-evidence.json:351–360`. The delivery evidence also supplies release URLs; the draft does not contain a mismatching release URL or claim native acceptance.
- The five word descriptions, canonical readings, 郁郁たる form, ずくてつ and つむがた alternatives, retained-card links, and rejected 紡錘/つむ collision rationale are supported, apart from F1's frequency wording.
- The three selected kanji prompts and the five unquizzed frozen readings reconcile: four recognition examples plus source-only 邑 むら. The empty 邑/錘 reading selections and attested おう/つい wrong-option rationale match the article extracts and scope record. The draft correctly distinguishes their meaning quizzes and their supporting words' reading exercises.
- The ten required reciprocal pairs, 郁郁 typing hint and dictionary-valid 郁々 spelling are consistent with the supplied scope/article evidence. The draft does not claim that 郁々 is invalid Japanese or that the hint was observed on a native screen.
- The review narrative agrees with the packet's findings/dispositions, three-facet delta verdicts, two archived correctness task-completion summaries and no-integration statement. The retained-card review scope is appropriately limited. Declined optional suggestions are not represented as unresolved actionable findings.
- Quiz figures reconcile: 19,840 = 16,256 + 3,584 = (127 + 28) × 128. The 422 arms, 128 draws per arm, 竜 results of 8/128 and 9/128 in 1,179/1,184-card decks, and larger-pool sizes of 119–2,175 match `05-quiz-limits.json`. Its twelve selected-reading larger-pool arms each formed 128 questions. All six separate pool-boundary arms report 64/64 available with zero attested wrong choices, and its limit defines available questions as having four distinct keys/options. None of the additions' listed readings supplies リン.
- The draft explicitly labels unavailable draws as unavailable rather than passes and limits JVM/browser evidence rather than claiming native Android, font or handset acceptance.

## Optional suggestions

None. Adding release links would be editorial rather than a factual correction; the existing delivery links are consistent with the packet.

## Exact read coverage

All paths below are relative to `<writer-files>\b235-checkpoint-review-2384dd1714d6` and were read completely in the requested order:

- `inventory.json`: 1–EOF (requested 1–300).
- `01-draft.md`: 1–15 (requested 1–300).
- `02-delivery.json`: 1–42 (requested 1–300).
- `03-accounting.json`: 1–11 (requested 1–300).
- `04-scope.json`: 1–300, 301–600, 601–900, 901–1026.
- `05-quiz-limits.json`: 1–263.
- `06-article-evidence.json`: 1–300, 301–364.

## Limits

This is a packet-grounded consistency/factual-support review of the comment draft, not a new article review. I used only sequential direct reads of the specified packet files. I did not independently verify public URLs, CI conclusions, signatures, downloads, hashes, source dictionaries or original review transcripts, and did not execute Git, commands, tests or app code. Delivery and execution claims are supplied evidence, not actions performed by me. Earlier B235 article verdicts are unchanged.