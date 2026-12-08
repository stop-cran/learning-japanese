B213 R5 linguistic correctness and scoped-coverage review. Candidate 35939670e542be09ef1f70ef953f29a36ad849b2, parent e6cb20c8, contentVersion 0261da39861537f1. Model: Claude Opus 5.5 (claude-opus-5.5). My R4 report, including the source-label withdrawal, is the baseline.

The R4→R5 delta (file 23) touches only words/夕暉 and words/朔望. Files 17 and 22 are consistent with it, and I found no regressions elsewhere.

VERDICTS (correctness / scoped coverage)

All ten new articles are CLEAN / CLEAN:
- kanji/暉, 暢, 曙, 朋, 朔
- words/夕暉, 流暢, 曙, 朋党, 朔望

All seven retained edits and their direct interactions are CLEAN / CLEAN:
- kanji/党, 友, 夕, 望, 流
- words/友, 暁

No actionable findings.

NEW EXAMPLE ON words/夕暉 (Meaning, second bullet)
- Sentence: 友を見送ったあと、川面の夕暉だけが目に残った。
- Readings: correct. 友 is とも, 川面 is かわも (かわづら also exists), 夕暉 is the headword せっき, and 目に残った is めにのこった.
- Grammar and register: natural. It is a literary narrative sentence, which suits a word that JMdict 2112930 marks rare. 夕暉 is the target, used for the evening light reflected on the river. Daijisen and Nikkoku define the headword as the light of the setting sun.
- English: accurate. 目に残る means an image lingers in one's eyes or memory. "All I could picture" is a slightly free rendering of だけが目に残った (literally, only the light lingered in my eyes). Optional alternative: "only the evening light on the river stayed with me."
- Literary source boundary:
  - The 字通 entry for 夕暉, fresh in kotobank 夕暉-547948, cites Wei Yingwu's 贈別河南李功曹.
  - In the full poem (Wikisource text, 全唐詩 vol. 189), a morning farewell to a friend is followed by a line saying the hills and rivers are still in evening light.
  - The card's sentence shares the farewell-and-evening-light theme. It is not a quotation, close translation or paraphrase of that line: the river surface, the seeing-off and "only ... remained in my eyes" are new.
  - The card's statement that both examples are original sentences, not quotations, is therefore accurate.
  - The Taiheiki/せきき citation is still correctly attributed to Nikkoku and kept separate from the model sentences.
- The everyday 夕日 sentence moved to Synonyms and is correctly labelled as everyday speech. Both Meaning examples now use 夕暉 itself.

NEW EXAMPLE ON words/朔望 (Meaning, first bullet)
- Sentence: 江戸城では、朔望に大名が将軍に拝謁した。
- Readings: correct. 江戸城 is えどじょう, 朔望 is さくぼう, 大名 is だいみょう, 将軍 is しょうぐん, 拝謁 is はいえつ.
- Register: formal and historical, which fits.
- Sense: 朔望 is used in the calendar sense, JMdict 2177930 sense 1 (first and fifteenth of the lunar month). The second example, 朔望の周期, covers the lunar-cycle meaning, so the two examples together cover both senses ("senses 1–2").
- Edo Castle source, fresh: the Tokyo Metropolitan Library page on 御披露留 (Kyōhō 13, Meiwa 2, Bunka 10).
  - It says that on New Year, the five seasonal festivals, 朔望 and similar occasions, daimyo and hatamoto had audiences with the shogun.
  - The 奏者番 announced their names and gifts.
  - It glosses 朔望 as the 1st and 15th of the lunar calendar, and the record runs from the New Year greeting to the 28 December year-end greeting.
- The sentence claims nothing exclusive or exhaustive. It does not say only daimyo, or only those dates, so omitting the hatamoto, the festivals and any other monthly dates is fine.
- "Lords" for 大名 and "first and fifteenth days of the lunar month" are accurate. The lunar-month boundary matches the page's 陰暦 gloss and the card's Distinctive meaning paragraph.
- The page doesn't name Edo Castle in words, but audiences before the shogun and first entry to the castle (登城) make the setting clear. The link label "audience records from Edo Castle" is a fair paraphrase of a year of 奏者番 audience announcements.

OTHER CHECKS
- Point 4 (issue #60) for all five new words: two examples, each using the target word itself. Kanji links, JMdict entry and senses and the Daijisen entry are present.
  - The Daijisen sections were verified in the raw page HTML in R4 for 朋党 and 流暢, and earlier or fresh for 夕暉, 曙 and 朔望.
  - Correction to my own R4 report: I counted example bullets there. In R4 one 夕暉 example actually used 夕日, and one 朔望 example used 朔 and 望 separately. R5 fixes both.
- Footers: unchanged since my R4 recheck; that evidence is carried.
- 派閥 and 朋党 still share the title "faction; clique". Grading is symmetric (both graded Exact), per the R4 08/20 evidence I carried. The suggestion to differentiate the titles remains optional.
- R2/R3 optional remarks carry over unchanged, all non-blocking.

READS
- Fresh this round, serial, none denied:
  - The packet's shared-read-list.json and all eleven files it names, read in full: 00, 01, 02-01/02/03, 03, 04, 05, 17, 22, 23.
  - The Tokyo Metropolitan Library 044/03 page.
  - Raw HTML of kotobank 夕暉-547948 (Daijisen, Nikkoku and 字通 sections).
  - One web search for the Wei Yingwu poem text (Wikisource result).
- Carried, not re-fetched: the R4 raw HTML for kotobank 朋党 and 流暢, kotobank 朔望 and 曙, and the Type rows in 08/20.
- Not read: 06–16, 20, render captures (no pixels inspected), Kanjipedia pages this round, writer rationale, peer reports.