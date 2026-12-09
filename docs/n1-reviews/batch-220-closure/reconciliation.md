# B220 review reconciliation

B220 adds the kanji 玲, 琉, 琢 and 琳 and the words 白玲, 琉球, 琢磨 and 琳派. The retained cards 白, 球, 磨 and 派 each gain the new word in their on-reading row and its dictionary ID on the Metadata line. 瑚 stays held: every pinned dictionary family that contains it also needs 珊, which is outside the source list. The only reviewed snapshot is `917b2683e8e3d40f7eab352d2355cd5214b8abcf` (R2), whose sole parent is the public head `e198cf6f6601d66f92a2116a839fca03f93248ff`. R1 was a local draft and was not reviewed. The auxiliary metadata scan found that five new word links (琳派 on 派, 琉球 on 球, 料理 on 琉, 白玲 on 白 and 琢磨 on 磨) had JMdict IDs that were not on the first Metadata line; R2 moved them there before review. No file changed after review, and no integration merge was needed.

## Reviews and verdicts

Three blind reviewers from different model families worked one after another on the same R2 sample. Each receipt records a single verified family and at most one tool call per response:

- **Correctness:** Anthropic, `claude-opus-5.5`.
- **Consistency and quiz safety:** OpenAI, `gpt-6.1-sol`.
- **Comprehensibility:** Google, `gemini-4-neon`.

Each returned CLEAN on its facet and CLEAN on scoped coverage for all 12 paths. The correctness reviewer's first R2 turn issued two overlapping tool calls in one response. That turn is preserved as a nonqualifying attempt, **not counted as approval**; the same reviewer's serial rerun is the qualifying report.

## Optional suggestions, not applied

No reviewer reported a defect. Six optional suggestions were weighed against the cards and left unchanged:

- **派 Notes:** Mention that ハ is also read ぱ after ん. Both the correctness and comprehensibility reviewers suggested this. The ハ row already shows 琳派 りんぱ, and the 琳派 article explains ぱ there and は in 光琳派 (こうりんは).
- **琳派 Meaning:** Broaden the line beyond painting. The line follows the JMdict gloss, and the reviewer called it not an error.
- **白玲 Distinctive meaning:** Name the A級 winner and the playoff rule for the challenger. The card's wording matches Daijisen's 白玲戦 entry; the extra detail is not needed to read the word.
- **琳 Meaning and origin:** Gloss 琳琅 (りんろう). It appears only as Kanjipedia's example, in the sentence that already gives both senses of 琳.
- **琉球 Distinctive meaning:** Give the reading of 琉球藩. It follows from 琉球 plus 藩 (はん); 中山 is glossed because a learner would likely misread it.
- **Evidence labels:** The consistency reviewer asked that the exact-tag N1 pool be kept distinct from the cumulative 2,114-card option pool, and preselection trials from installed receipts. This closure keeps those labels.

## Scope and evidence

The shared sample was all eight new articles plus the changed passages and direct interactions on 白, 球, 磨 and 派. The 95 complete dictionary families support four new word identities and six frozen reading dispositions. Four on readings are practiced: レイ, リュウ, タク and リン. No kun reading is practiced. 琉's ル and 琢's みが.く are kept for recognition only. Their rare spellings 琉璃 and 琢く are labelled as such, beside the usual 瑠璃 and 磨く. All eight mapped kanji–word pairs link both ways. A reviewer's link to evidence does not imply the reviewer personally read every external source.

**Quiz safety.** The installed checks covered 18 kanji and 27 word meaning-exclusion pairs. The curated distractors are 令, 冷 and 伶 for 玲; 流, 硫 and 理 for 琉; 豚, 逐 and 塚 for 琢; and 林, 森 and 琴 for 琳. The selector trials ran against Android core `fb79ecd8` on 2,114 kanji and 5,877 words; none of their meaning-exclusion or reading checks failed. Each Type stage ran 42 inputs, and removing the new declarations changed none of the 42 results.

The word reading selector offers りんは as a wrong option for 琳派 in 128 of 128 trials in every tested pool. This is correct: JMdict entry 2736060 and the Daijisen heading give りんぱ for 琳派, while こうりんは belongs to the different word 光琳派, a contrast the 琳派 article teaches. A two-card 九＋句 pool offers く as a wrong option in 128 of 128 trials, as on the public parent; B220 neither introduced nor fixed it.

**Reviewer evidence limits.** The correctness reviewer carried forward, from its nonqualifying turn, read-only Git checks of link targets and some source checks. It did not fetch the Kanjipedia pages or reach the Daijisen and Nikkoku sections of the 琉球 page; nor did the consistency reviewer isolate those sections. The comprehensibility reviewer fetched no external page. The receipts record screenshot requests, not confirmed pixel exposure: 12 from comprehensibility (four contact sheets and all eight far-edge table captures), four from consistency and none from correctness.

**Validation and delivery limits.** The canonical validator reported zero errors, and the suite passed 528 tests. Historical lint reported 7 errors and 12 warnings. All seven errors reject the phonetic key on 玲, 琢 and 琳 and the phonetic-compound tag on all four new kanji, which the current authoring rules support. The separate historical quiz-safety check reported zero errors and 17 warnings. The eight translated examples are tied to cited publisher contexts; no example reproduces a whole Japanese sentence from its publisher page. None of the 12 articles uses a rare glyph. Retained 派 and 白 are stored with CRLF line endings; their manifest hashes match after the documented LF normalization.

The authoring ledger verified 2,302 required pairs, including all 810 frozen pairs. The four **locally built** packages hold 11,517 files and 39,341,292 compressed bytes, and the local archive verified 11,516 runtime hashes with no legacy warnings. The 24 browser captures of the 12 articles are not handset, font or scheduling checks, and no Android import receipt was produced for B220. Public signatures, CI, the served ZIP and downloads belong to the subsequent publication receipts.
