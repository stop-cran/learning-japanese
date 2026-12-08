B213 R4 recheck of the two source-label findings. R4 e29d14d523cbbde8f6595f49473e4020bd0ee887 is unchanged. Model: Claude Opus 5.5. My first R4 report stays as history.

DISPOSITION: both findings are withdrawn. You are right; my earlier finding came from an extraction artefact.

1. words/朋党: footer link kotobank 朋党-132354.
   - I fetched the raw HTML with an unauthenticated GET (PowerShell Invoke-WebRequest, User-Agent Mozilla/5.0) and parsed the DOM sections.
   - The h2 sections, in order: デジタル大辞泉, 精選版 日本国語大辞典, 改訂新版 世界大百科事典, 普及版 字通, ニッポニカ, 旺文社世界史事典, ブリタニカ小項目.
   - The Daijisen article (article.daijisen) has headword ほう‐とう【朋党】 and Shogakukan credit. Paraphrased:
     - sense 1: companions who share principles or interests, a band;
     - sense 2: political factions formed by court officials in China, typified by the Song new-law and old-law parties and the Ming Donglin party.
   - The card agrees with this. The reading ほうとう matches. The "faction; clique" sense matches Daijisen 1 and JMdict 1517120 sense 1. The court-factions example matches Daijisen 2.
   - The label "Digital Daijisen, Nihon Kokugo Daijiten and Sekai Daihyakka Jiten" is accurate. Point 4's Daijisen requirement is met.
   - No change needed.

2. words/流暢: footer link kotobank 流暢-658844.
   - In the raw HTML, the h2 sections are デジタル大辞泉, 精選版 日本国語大辞典 and 普及版 字通.
   - The Daijisen article has headword りゅう‐ちょう【流暢】 (noun/na-adjective) and Shogakukan credit. Paraphrased: speech coming out smoothly without hesitation, with a fluent-English usage example and the derived noun りゅうちょうさ.
   - The card agrees with this. The reading りゅうちょう matches, and the selected JMdict sense 1 (fluent, flowing) matches.
   - The label "Digital Daijisen and Nihon Kokugo Daijiten" is accurate.
   - No change needed.

ROUTE DIFFERENCE
- web_fetch's markdown conversion dropped the first article on both pages, so the output started at Nikkoku. In my first R4 pass I read the missing Daijisen article as absent.
- The Weblio check for 朋党 showed only Wikipedia. That was a Weblio coverage gap and says nothing about whether Daijisen has the entry.
- The raw page and the DOM agree with your reproduction.

OPTIONAL 派閥 TITLE: checked against installed rows; still optional.
- 08-type-installed.tsv, lines 44 and 56: typing 派閥 for the 朋党 card is graded Exact, and typing 朋党 for the 派閥 card is graded Exact.
- 20-isolated-support-trials.tsv, lines 25–26: both cards' Type prompts are exactly "faction; clique".
- Because grading is symmetric, it stays fair; only the two prompts can't be told apart.
- All other neighbours are graded Wrong for 朋党: 派, 党, 政党, 組, 集団, 団体, グループ, 友, 友達, 徒党, 朋友.
- The suggestion remains optional, not blocking.

FINAL VERDICTS (correctness / scoped coverage)
- Changed from my first R4 report:
  - words/朋党: CLEAN / CLEAN (was NEEDS FIX (low) / CLEAN).
  - words/流暢: CLEAN / CLEAN (was NEEDS FIX (low) / CLEAN).
- Unchanged, all CLEAN / CLEAN:
  - kanji/暉, 暢, 曙, 朋, 朔;
  - words/夕暉, 曙, 朔望;
  - retained kanji/党, 友, 夕, 望, 流;
  - retained words/友, 暁.
- No actionable items remain. Signed off.

READS THIS TURN (serial, none denied):
- Raw HTML of kotobank 朋党-132354.
- Raw HTML of kotobank 流暢-658844.
- A grep for 朋党 and 派閥 in packet files 08* and 20*.