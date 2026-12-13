Snapshot: 3854bd0e0c965b4deebee32a37d5f38088763315
Model: Claude Opus 5.5 (claude-opus-5.5)

B240 r2 delta recheck: correctness and scoped coverage. Read-only. Prior reviewed revision r1 48fe19a6a4036a0a7004b32925c8070e9ae2eec9; base bd649f2008fc9d48be8883d065ffb434cf2656df; tree 6945edc10d52b8ea955a509f273fa306c70a9bb4.

RESULT: there are no new actionable findings. All r1 items are reconciled, and all 15 paths are CLEAN for correctness and CLEAN for scoped coverage.

== Reconciliation of r1 items ==
F1 (kanji/勺.md, Shinjigen attribution): RESOLVED. I opened the live Kanjipedia 勺 page (https://www.kanjipedia.jp/kanji/0002999300). Its なりたち paragraph, from 角川新字源 改訂新版, calls 勺 a pictograph of a ladle with something scooped into it, and the original form of 杓 and of a variant shown as an image (both シヤク). This is identical to the r2 formationText in 06. The new wording, "a pictograph of a ladle with something scooped into it", is a faithful rendering, so the attribution to Shinjigen is now correct. I withdraw my r1 premise that the Shinjigen text gave only the ladle shape. That premise came from the truncated anchor capture. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
F2 (words/一勺.md, "older sense"): RESOLVED. The new text says the Seisenban "lists another sense of 一勺 first". This is consistent with three things: the order of the captured Seisenban terms (the scoop gloss comes before ( 容量の単位 ) ⇒しゃく（勺）① and ( 地積の単位 )⇒しゃく（勺）②); the note in 06's generatedReadingAudit and nativeWordProbe, which gives いっせき as "sense 1"; and the author's quotation of ①. The capture does not show the circled numeral itself, so the "first" relies on the supplied evidence plus the order. "dated about 1359–68" now matches 1359‐68頃.
F4 (kanji/只.md, "particle added at the end of a phrase"): RESOLVED (verified). On the live Kanjipedia 只 page (https://www.kanjipedia.jp/kanji/0002714400) the なりたち calls 只 a meaning compound of 口 and 八 (words trailing off), a particle added at the end of a phrase, also borrowed for ただ. The card's "It was a particle added at the end of a phrase and was borrowed for ただ" is accurate. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
S1 (words/ただ.md, spellings): RESOLVED. The sentence now names 只, 唯, 徒 and 但 as rare kanji forms of the same entry, matching JMdict 1538900 (all four have ke_inf "rarely used kanji form"). The second sentence matches s_inf "esp. 只 if written with kanji" on the free-of-charge sense and "esp. 但 if written with kanji" on the conjunction sense, and it keeps the "not an absolute spelling boundary" hedge.
S2 (一坪 parallel in 一勺 example 2): OPTIONAL, declined. The decline is acceptable. 「一勺は坪の百分の一です」 is natural, and its arithmetic is right (3.3 m² / 100 ≈ 0.033 m²).
S3 (kanji/只.md, ろは): RESOLVED. "colloquially called ろは" follows Daijisen's note that the word is called ろは colloquially. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
S4 (直ちに excluded by its tag): OPTIONAL, kept. I accept the rationale: 直ちに's shown prompt includes the reasoning tag, which 只今 lacks a sense for. The 只今 card states this accurately: "直ちに's prompt includes a "reasoning" tag, which points to its sense of a direct consequence".
S5 (kanji/勺.md, 夕): RESOLVED. "JMdict marks that spelling as outdated" matches 1324100's 夕 ke_inf "word containing out-dated kanji or kanji usage".

== Check of every changed r1→r2 passage (08-article-delta.diff) ==
1. 勺 origin sentence: correct (see F1). The 夕 sentence: correct (see S5).
2. 只 gloss "只管 (ひたすら, "single-mindedly", a rare spelling read as a whole word)": correct. JMdict 1010530 has keb 只管 with "rarely used kanji form", reb ひたすら (whole-word reading, no シ), and gloss "single-mindedly". The live Kanjipedia 只 page also lists the word with the whole-word reading ひたすら, marked as a special reading. Kanjipedia's sense ① cites 只今 and 只管 as examples, so naming both as examples of the limiting sense matches the source. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
3. 只 シ row: correct. 只管打坐 しかんたざ is in JMdict 2135780 and Daijisen (曹洞宗) and in Kanjipedia (曹洞宗の語). The row also gives "the archaic 只今 しこん, "now," which 字通 gives with a line from a poem by Li Bai". JMdict 1880250 is a separate entry, misc archaic. 字通 heads 只今 read しこん, glossed as ただいま and the present, with a line by 李白 (06 capture). The gloss "now" follows 字通. JMdict's gloss is "just now", but the clause is attributed to 字通, so the row is accurate. Moving 只管 out of the シ row is correct, because it is read ひたすら and not with シ. The 04 declaration (entryIds 2135780 and 1880250, and the evidenceLimit text) matches the card. The Metadata still lists 1010530, which is appropriate because the Meaning section uses it. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
4. 只 ろは: correct (see S3).
5. ただ spelling sentence: correct (see S1).
6. 一勺 いち/いっ statement, "Before k, s, t and p sounds, いち often shortens to いっ, with a small っ, as here and in 一斗 (いっと); compare 一合 (いちごう)": correct. It agrees with the retained 一.md note ("Before k, s, t, p sounds, イチ often contracts to イッ"). いっしゃく (s), いっと (t) and いちごう (g, no contraction) all fit the rule, and "often" leaves room for exceptions such as いちじ.
7. 一勺 title readings: correct. The supplied b240-r2-title-evidence.json, which I did not re-fetch, shows Yamakawa 日本史小辞典 heading 空華集 read くうげしゅう, a collection of kanshi and prose by 義堂周信 with a postscript dated 1368, consistent with the Seisenban's date of about 1359–68. It also shows Digital Daijisen on Weblio heading 雁 read がん, a novel by Mori Ōgai published 1911–1913. The gloss "wild goose" is correct for 雁 (がん). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
8. The claim that 一杓 is read いっしゃく in the 雁 citation: correct. The Seisenban capture quotes a sentence from 雁 (1911‐13, 森鴎外) in which 一杓 carries the ruby イッシャク, and the heading is いっ‐しゃく【一勺・一杓】. Note that this ruby is as captured in 06 (supplied evidence); I did not open the live Kotobank 一勺 page. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
9. 一勺 "one scoop of a ladle or dipper": correct for しゃくし、ひしゃくなどの一すくい. "which can also be read いっせき" matches the gloss's trailing いっせき. The Dictionary line adds the two title sources, and their URLs match the evidence file.
10. 只今 regrouped bullets: correct.
- now: 今 and 現在 fit JMdict 1538960 sense 2 and Daijisen's 今この時。現在.
- just now: さっき and 先程 fit sense 3 ("just now; a moment ago") and Daijisen's ごく近い過去.
- right away: すぐに and 早速 fit sense 4 ("at once; right away") and Daijisen's ごく近い未来。すぐ。じき, with the example 只今お持ちします.
- soon: まもなく and 直 fit sense 4 ("shortly; soon") and the same Daijisen sense, whose じき is 直's reading.
The added readings いま, げんざい, さきほど, さっそく, じき, ただちに and いまに are correct. The non-acceptance paragraph is factually unchanged and accurate. もうすぐ's title is "soon; almost" and 今に's is "before long; even now" (06 typingAlternativeScreen). The "does not make the words interchangeable" sentence remains, so the regrouping implies no more interchangeability than r1 did.

== Verdicts (correctness / scoped coverage) ==
Changed scopes (rechecked):
- kanji/勺.md: CLEAN / CLEAN. Was NEEDS FIX (low) at r1 because of F1, now resolved.
- kanji/只.md: CLEAN / CLEAN. The r1 UNVERIFIED clause (F4) is now verified.
- words/只今.md: CLEAN / CLEAN.
- words/一勺.md: CLEAN / CLEAN. Was NEEDS FIX (low) at r1 because of F2, now resolved.
- words/ただ.md: CLEAN / CLEAN.
Unchanged scopes (byte-identical to r1 per 09-revision-bindings.json; I re-read them in 02-articles and 03-retained.diff; r1 verdicts carried forward):
- kanji/一.md, kanji/今.md, words/さっき.md, words/すぐに.md, words/まもなく.md, words/今.md, words/先程.md, words/早速.md, words/現在.md, words/直.md: each CLEAN / CLEAN.

== New actionable findings ==
None.

== Optional suggestions (non-blocking) ==
O1 (words/只今.md, bullets). The four group labels "right away" and "soon" correspond to a single dictionary sense: JMdict 1538960 sense 4 and Daijisen sense 3, ごく近い未来. The Meaning paragraph names three times ("now", "just now" or "right away"). A learner could read the four bullets as four senses. If wanted, add "(one dictionary sense, the very near future)" after the last two labels, or merge them as "right away; soon". Confidence that it matters: low.
O2 (kanji/只.md, シ row). Optionally note JMdict's own gloss of 1880250, "just now", next to 字通's 現在, so that the "now" gloss and the JMdict entry cited in the ledger visibly align. The current wording is accurate as attributed.

== Material read and limits ==
Packet F\b240-3854bd0e0c96-blind, one direct view per call, read in full and in order:
- shared-read-list.json
- 01-snapshot.json
- 02-articles-01.txt to 02-articles-05.txt (all 15 articles)
- 03-retained.diff
- 04-declarations.json
- 05-relevant-families-01.xml and 05-relevant-families-02.xml
- 06-publisher-evidence.json: lines 1–400, 400–800 and 800–end (about 1,260 lines)
- 08-article-delta.diff
- 09-revision-bindings.json
- F\b240-r2-title-evidence.json, read in full
Live pages I opened myself: Kanjipedia 勺 (0002999300) and Kanjipedia 只 (0002714400).
Live pages I did not open: Kotobank 一勺, 空華集 and 只今; Weblio 雁 and 只今. For these I relied on the supplied captures in 06 and the title-evidence file: the Seisenban ruby 一杓(イッシャク), the 一勺 sense order, the 空華集 and 雁 readings, and 字通's しこん gloss.
Not checked: rendered images, preselection, stroke, donor or full-family files; the l1 lint disposition; and the claimed byte-identity of the Type stdout. Unchanged scopes are carried forward from my r1 review plus a re-read of their r2 text.
No edits, Git, commands, other agents or other reports.