Snapshot: packet b240-checkpoint-v2-review-d40365ae84a7 (receipt commit d40365ae84a7ec9a5471701597e21306ff92a965)
Model: GPT-6.1 Sol (gpt-6.1-sol)
Verdict: NEEDS FIX

## Reconciliation of your findings

1. **Contraction — resolved.** The 一勺 bullet now says “いち often shortens to いっ,” preserving the qualifier in the quoted article and the review disposition. Evidence: 01-draft.md:16; 06-article-evidence.json:125–132, quoting words/一勺.md:22; 04-scope.json:822–827.
2. **Bounded dictionary absence — resolved.** The revised sentence limits the absence to pages checked on Weblio/Kotobank and describes the B221 fallback as “recorded,” not a newly verified owner approval. That agrees with supportMappings and the dated Dictionary line. Evidence: 01-draft.md:16; 04-scope.json:107–132; 06-article-evidence.json:133–140.
3. **Eight article explanations — resolved.** The added excerpts now supply まもなく's reason, direction and non-interchangeability text (article lines 44–48) and 直's corresponding text (39–41). Together with the six existing extracts, they support the unchanged sentence about all eight articles. Evidence: 01-draft.md:24; 06-article-evidence.json:335–526, particularly 473–494 and 513–526. The supplied 06 diff matches these additions; no learner-text change is represented by that evidence expansion.

## New findings

**V2-F1 — “every other answer” incorrectly includes the tested exact spellings. Low severity, high confidence.**

- Draft sentence, 01-draft.md:47: “The typing exercise grades each new word's reading typed in kana as a kana-only answer, the grade for the right word typed in kana instead of kanji, and marks wrong every other answer tried for the two words, among them ただ今 and 唯今, which JMdict lists as other spellings of 只今, and 只今帰りました for 只今, and 一杓 and いっせき for 一勺.”
- Problem: The newly strengthened universal “every other answer tried for the two words” excludes only the kana readings. The packet also tests typing 只今 for 只今 and 一勺 for 一勺, both graded Exact, not Wrong. It therefore conflicts with both the supplied Type results and the draft's earlier exact-answer statement at line 24. This is a checkpoint wording regression, not a defect in the Type behavior.
- Evidence: 05-quiz-limits.json:1383–1394 contains head 只今, typed 只今, verdict Exact; 05:1506–1515 contains head 一勺, typed 一勺, verdict Exact. The following entries distinguish KanaOnly from Wrong. The examples of wrong answers named in the draft are themselves correctly reported.
- Proposed fix: “The typing exercise grades 只今 and 一勺 as exact answers to their own clues, and their kana readings as kana-only answers—the grade for the right word typed in kana instead of kanji. Every other answer tried for those two clues was marked wrong, including …” Alternatively retain the current sentence but replace the universal clause with “and marks wrong all tested answers other than those kana readings and the exact spellings 只今 and 一勺, among them …”.

No other new actionable finding in the changed sentences.

The other revisions are supported: the control/rate wording agrees with the initial and final screen records; withholding donor readings agrees with both cards' notes; the direct-consequence explanation agrees with the screen and 只今 article; the typing-alternative terminology and sixteen/55 ablation outcomes match the records; ろは's added gloss and shape explanation match the quoted card; the linter wording correctly limits the nine cards to checked controls; and the added scanner sentence accurately retains its failing strict-check status and 13+2 split.

The “half” count is also consistent: of the sixteen alternative spellings, eight explicitly have rare/irregular/search-only flags in the rejection list—只, 只管, 只ならぬ, 只々, 只乗り, 只働き, 只取り and 只飯. The new readings 只言 ただごと/ただこと and 只今帰りました ただいまかえりました, and the latter's translation, agree with 04's rejection reasons and 06's quotation of words/只今.md:22. The review-paragraph split does not change its factual claims. No changed sentence alters delivery identifiers or accounting.

## Optional suggestions

None newly required. The previous optional scanner disclosure is now applied accurately. Leaving the 119-card replay starter pool unchanged is correct; the separate signed-front-matter check's 118 is not a correction to that replay figure.

## Files and ranges read

Let F = <writer-files>.

Read fully in the requested order, one view call per response and at most 300 requested lines per call:
- F\b240-checkpoint-v2-draft.diff: 1–52 (request 1–300).
- F\b240-checkpoint-v2-06.diff: 1–40 (request 1–300).
- F\b240-checkpoint-v2-review-d40365ae84a7\inventory.json: 1–EOF (request 1–300).
- Same revised folder, 01-draft.md: 1–49 (request 1–300).
- 02-delivery.json: 1–42 (request 1–300).
- 03-accounting.json: 1–11 (request 1–300).
- 04-scope.json: 1–300, 301–600, 601–800, 801–1000, 1001–1250, 1251–1496.
- 05-quiz-limits.json: 1–300, 301–600, 601–900, 901–1200, 1201–1500, 1501–1800, 1801–2100, 2101–2292.
- 06-article-evidence.json: 1–200, 201–400, 401–596.
- 07-remaining-grade.json: 1–174.
- After those full reads, targeted reread of revised 05-quiz-limits.json:1365–1420.

## Limits

This was a read-only recheck of the revised checkpoint draft and reconciliation of my three prior findings, not a reopened B240 article review. I read only the specified diffs and revised packet files; no edits, Git, shell commands, web fetches, tests, agents or publication. I compared the revised wording with the supplied records and article excerpts, not live sources, original CI/package receipts or complete dictionary entries. Hashes, signatures, tree equality and execution outcomes remain supplied evidence, not recomputed or rerun by me. The unchanged evidence files were reread fully; inventory hash equality was observed as recorded, not independently calculated. Unchanged draft conclusions carry forward subject to the same packet-only limits. One narrowly worded Type-results sentence needs correction; the three original findings are all resolved.