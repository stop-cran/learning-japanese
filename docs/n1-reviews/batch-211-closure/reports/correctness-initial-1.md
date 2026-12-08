B211 CORRECTNESS + SCOPED COVERAGE REVIEW (blind, read-only)

Snapshot: 6d680c5aa3b09bfaa8cc68d3f0d6c60819a0be74; base 6283e4e6e10b73a1b43cc6838196f0a40443dd3b; contentVersion d6f862867af45156; manifest 1ced7fedf90cfcc3b4ccc2ab0c1309d80f724e53e326075257cab81b25bdadab.

Scope
- Assigned facets: correctness (accuracy-agent rubric) and scoped coverage. Unassigned: format/contract, consistency, comprehension, quiz/Type mechanics, rendering, publication.
- Reads were complete and untruncated. Packet: snapshot.txt, common-01/02 (all ten new articles), reused-01 (all six retained cards), changed-01 (retained diff), primary-01 (5 primary families), families-01/02 (all 58 committed families), source-characterEntries-01, source-publisherObservations-01, scope-readingDispositions-01 (14 rows), frozen-01 (KANJIDIC2), stroke-evidence-01, dictionary-index-01, pin-01 and accuracy-agent-01.
- Mechanical supplement: a directory listing and native-type-report-01.
- One grep over catalog-kanji-01..35 and reverse-donor-families-01 for 煌, 昂がる, 昂い, 昌ん, 晃らか and 晃か: no matches.
- Not read: inventory.json, rubric-01, format-01, content-contracts, n1-contract, support-policy, comparison-*, catalog-words-*, the 26 reverse-screen family bodies (only the grep above), other mechanical files. I did no fresh web retrieval; publisher observations were used as carried author captures. There was no pixel or render inspection.
- No access was denied. Response model exposed to me: claude-opus-5.5.

Correctness verdicts
- kanji/旭.md: CLEAN. Matches KANJIDIC: 6 strokes, radical 日 72, キョク/あさひ. あさひ is correctly source-only; JMdict 1428500 has 旭 unflagged and the priority tags on 朝日.
- kanji/昂.md: CLEAN. KANJIDIC コウ/ゴウ and あ.がる/たか.い/たか.ぶる match. JMdict 1283210 (昂ぶる/昂る as non-head spellings of 高ぶる), 1284010 (昂揚 unflagged) and 1238380 (昂奮 "rarely used kanji form") are stated correctly. The okurigana split for 昂ぶる/昂る is right. 激昂 げっこう/げきこう (1608350) is right. The 卬/卯 shape notes and 仰/迎/抑 are right.
- kanji/昌.md: CLEAN. KANJIDIC ショウ/さかん, 8 strokes. 繁昌 is a non-head, unflagged spelling of 1481710 and is read じょう. The 唱/冒/易 shape notes are right.
- kanji/昴.md: CLEAN. KANJIDIC コウ/ボウ and すばる; コウ is source-only, and the Kanjipedia ボウ-only note matches the observation. JMdict 1567890 has すばる/すまる/ぼう, so excluding the bare-character question is justified.
- kanji/晃.md: CLEAN. KANJIDIC コウ/あきらか, 10 strokes. 1569020 has head 煌々, and 晃晃/晃々 are non-head spellings. ひかる is correctly kept as Kanjipedia recognition only.
- words/旭日.md: CLEAN. 1152790 is a noun read きょくじつ only, news2/nf37. The きょく+じつ split, the 朝日/旭 spelling note, and 旭日旗 2080840, 旭日章 1870420 and 旭日昇天 1152800 are accurate. The example 東の空に旭日が昇った is grammatical and literary-appropriate, and its translation is correct.
- words/意気軒昂.md: CLEAN. 1156440 has adj-na, taru and adv-to plus yojijukugo, which supports the な/たる/だ/と forms. The Daijisen ト・タル example and the 意気軒高 alternative spelling are carried accurately. 軒昂 is 1260350 (taru/adv-to). 意気消沈 is 1156460. The original example (…試合の前から意気軒昂だった) is natural and correctly translated.
- words/隆昌.md: CLEAN. 1853030 is a noun only, and Nikkoku 〘名詞〙 agrees. 隆盛 1552940 has adj-na, so the no-隆昌な warning is correct. The 家運の隆昌を願う example and 家運 1191770 are right. 会社の隆昌を祈ります is natural and correctly translated.
- words/昴宿.md: CLEAN. 2247870 is a noun with the gloss "Hairy Head" mansion, Pleiades. 昴星 2247880 is ぼうせい/すばるぼし. 昴 is the fourth White Tiger (west) mansion. 星はすばる is the Makura no Sōshi line. Both original examples are grammatical and correctly translated.
[Historical source-derived example omitted. The final card uses independently authored examples.]
- kanji/日.md: CLEAN. The added 旭日 きょくじつ under ジツ is correct.
- kanji/意.md: CLEAN. The イ allocation in 意気軒昂 is correct.
- kanji/気.md: CLEAN. The キ allocation (意気 い+き) is correct and does not conflict with the inherited いき kun row.
- kanji/軒.md: CLEAN. ケン is correct, and the new note that 軒 here means neither eaves nor the counter matches the Kotobank yojijukugo observation.
- kanji/隆.md: CLEAN. The リュウ row and the noun-only note for 隆昌 are correct.
- kanji/宿.md: CLEAN. シュク in 昴宿 is correct, and the note on 二十八宿 (にじゅうはっしゅく) is right.

Scoped coverage verdicts
CLEAN for all sixteen scopes. Each full new article and each changed passage, with its direct interactions, was reviewed against the primary families, the committed related families, KANJIDIC2 frozen metadata, stroke evidence and the headed publisher observations. All 14 reading rows were checked: 5 selected and 9 source-only, and each matches its article row and evidence.

Findings
None actionable in the correctness facet.

Optional
1. kanji/晃.md, Meaning and origin: the text says "Kanjipedia analyzes 晃 as 日 plus 光". The carried observation attributes the origin to Shin Jigen via Kanjipedia, and the other four new cards say "Shin Jigen, cited by Kanjipedia". Aligning the attribution would be more consistent. Low impact.
2. Outside my facet (Type/quiz): native-type-report shows 晃々 and 意気軒高 graded Wrong. Both are valid non-head spellings in the same JMdict entries, and the articles themselves teach them. The typing hints ("晃; no 々", "Use the spelling with 昂.") warn the learner. Whoever owns the Type facet should judge whether that is acceptable or whether these alternatives should be accepted. The terse "晃; no 々" could also be misread as "type a single 晃".

Limits
- The negative claims "the pinned JMdict has no 昂がる, 昂い, 昌-spelled さかん or 晃-spelled あきらか" rest on the absence of those forms from the 58 committed families (which appear to screen entries containing each kanji) and from the 26 reverse families. I could not open the full pin to confirm. These claims are low consequence.
- There was no fresh Kanjipedia or Kotobank retrieval, so formation accounts and dictionary examples rely on the carried observations.
- I did not certify frequency, rendering, quiz pools or app behavior, and did not inspect comparison articles or catalogs beyond the grep above.
- CLEAN means no actionable defect established in that scope, not exhaustive certification.