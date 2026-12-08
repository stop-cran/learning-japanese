B213 R4 linguistic correctness and scoped-coverage review. Candidate e29d14d523cbbde8f6595f49473e4020bd0ee887, parent e6cb20c8, contentVersion 4b430f00826cd690. Model: Claude Opus 5.5 (claude-opus-5.5).

VERDICTS (correctness / scoped coverage)

New articles:
- kanji/暉: CLEAN / CLEAN
- kanji/暢: CLEAN / CLEAN
- kanji/曙: CLEAN / CLEAN
- kanji/朋: CLEAN / CLEAN
- kanji/朔: CLEAN / CLEAN
- words/夕暉: CLEAN / CLEAN
- words/曙: CLEAN / CLEAN. Its "1343530, sense 1" matches the single JMdict sense.
- words/朔望: CLEAN / CLEAN. The new Daijisen link is supported: kotobank 朔望-509736 has a デジタル大辞泉 section (first and fifteenth days of the lunar month; new and full moon), alongside Nikkoku and 字通. "senses 1–2" matches the two senses of 2177930.
- words/流暢: NEEDS FIX (low) / CLEAN. See item 2.
- words/朋党: NEEDS FIX (low) / CLEAN. See item 1. The content itself is correct.

Retained edits and their direct interactions (kanji/党, 友, 夕, 望, 流; words/友, 暁): CLEAN / CLEAN. They are unchanged since R3, and I found no regression.

ACTIONABLE ITEMS

1. words/朋党, Dictionary line (last line). Low severity; source label only.
   - The line names "Digital Daijisen, Nihon Kokugo Daijiten and Sekai Daihyakka Jiten" for the linked kotobank 朋党 page.
   - That page has no デジタル大辞泉 section. It has only:
     - 精選版 日本国語大辞典, senses ①–②;
     - 改訂新版 世界大百科事典;
     - 普及版 字通;
     - ニッポニカ;
     - 旺文社世界史事典.
   - Weblio 朋党 shows only Wikipedia, so Digital Daijisen appears to have no 朋党 headword at all.
   - Remedy: drop "Digital Daijisen" from the label. Optionally name the sections that are actually there (Nikkoku, Sekai Daihyakka, Nipponica, Obunsha).
   - Note that point 4's Daijisen requirement cannot be met for this word. Disclose that, or treat it as a documented exception.

2. words/流暢, Dictionary line (last line). Low severity; source label only.
   - The R4 relabel to "Digital Daijisen and Nihon Kokugo Daijiten" still points to kotobank 流暢-658844.
   - I fetched that page in full. It has only 精選版 日本国語大辞典 and 普及版 字通, with no Daijisen section.
   - Weblio's Digital Daijisen entry for りゅうちょう supports the noun/na-adjective describing fluent speech. The reviewer found a model use there. [Editorial paraphrase of source evidence.]
   - So the claim is true, but the linked page doesn't support it.
   - Remedy: add a separate Daijisen link (Weblio, as words/暁 already does), or revert the label to Nikkoku.

REQUESTED CHECKS

- 朋党 model sentences: both are fine.
  - 官僚たちは朋党を結んだ: 朋党を結ぶ is attested in Nikkoku sense ①, in the modern Nakamura Mitsuo citation.
  - 朝廷では、二つの朋党が対立していた, "At court, two factions were at odds": supported by Nikkoku sense ② (factions of officials in Chinese courts), Nipponica (officials at court accusing each other of forming 朋党 during factional strife), Sekai Daihyakka, and Obunsha (牛李 dispute, 新法 vs 旧法, 東林).
  - 朝廷 is the natural word for "court", and the translation is accurate.
  - Both are constructed model sentences. Neither is presented as a quotation, and neither copies a dictionary example. No invented quotation.
- Sense numbering and dictionary sections against the point-4 agreement (issue #60, comment 7058679348):
  - The JMdict IDs and sense numbers in all five new words are consistent with 05: 1343530, 1517120, 1552430 and 2112930 each have one sense, cited as "sense 1"; 2177930 has two, cited as "senses 1–2".
  - All five words now have two examples. The 朋党 gap is closed.
  - The Daijisen requirement is met for 夕暉, 曙 and 朔望. It is labelled but not linked for 流暢 (item 2), and the source doesn't exist for 朋党 (item 1).
  - Kanji links are present.
- 派閥 identical title (my optional R3 suggestion): still open and still optional.
  - 朋党 and 派閥 are both titled "faction; clique".
  - R4 removed the 朋党 typing_hint, so the Type prompt is likely the title alone. That makes the two cards indistinguishable from the prompt.
  - In R3 checks, each word was graded Exact for the other's prompt, so grading stays fair.
  - Suggestion: differentiate the title, e.g. "(historical) faction of officials; clique". This is not required.
  - Limit: I did not re-read the R4 08/20 Type outputs, so the latest rendered prompt is inferred from the diff, not observed.

RECONCILING MY EARLIER REPORTS

- The R3 夕暉 point is resolved.
- The 派 sentence in words/朋党 is unchanged and remains an optional stylistic remark.
- The 暁-as-an-answer-for-曙 point is adequately covered by the cross-mention between words/暁 and words/曙. Withdrawn.
- R2 carryovers are unchanged and remain optional.
- No regression in R3→R4 (file 22) beyond items 1–2.

READS ACTUALLY MADE (serial, none denied)

- Packet files, read in full: shared-read-list.json, 00, 01, 02-articles-01/02/03, 03, 04, 05, 17, 22.
- Issue #60 comment 7058679348, read via gh api.
- Kotobank: 朋党, 朔望-509736 and 流暢-658844.
- Weblio: 朋党 and 流暢.
- Carried from R3 or earlier, not re-fetched: kotobank 夕暉 and 曙 Daijisen and Nikkoku sections; the 暁 weblio link; the remaining headed-entry checks.

NOT READ: 06, 07, 08–16, 20, render captures and pixels; peer reports and the writer's rationale.