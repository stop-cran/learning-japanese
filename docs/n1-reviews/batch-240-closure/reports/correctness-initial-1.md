Snapshot: 48fe19a6a4036a0a7004b32925c8070e9ae2eec9

B240 R1 independent read-only correctness and scoped-coverage review (tree e640978bf6028db44cd2a8a622742298b2c26800, base bd649f2008fc9d48be8883d065ffb434cf2656df). Model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
1. kanji/勺.md: NEEDS FIX (low) / CLEAN
2. kanji/只.md: CLEAN (one low UNVERIFIED clause, F4) / CLEAN
3. words/只今.md: CLEAN / CLEAN
4. words/一勺.md: NEEDS FIX (low) / CLEAN
5. kanji/一.md: CLEAN / CLEAN
6. kanji/今.md: CLEAN / CLEAN
7. words/ただ.md: CLEAN / CLEAN (see optional S1)
8. words/今.md: CLEAN / CLEAN
9. words/現在.md: CLEAN / CLEAN
10. words/さっき.md: CLEAN / CLEAN
11. words/先程.md: CLEAN / CLEAN
12. words/すぐに.md: CLEAN / CLEAN
13. words/早速.md: CLEAN / CLEAN
14. words/まもなく.md: CLEAN / CLEAN
15. words/直.md: CLEAN / CLEAN

No blocking or medium findings.

## Actionable findings

F1. Severity: low. Path: kanji/勺.md, Meaning and origin: "Kanjipedia's Shinjigen account calls 勺 a pictograph of a ladle scooping something up". Impact: misattribution. The captured Shinjigen note says only that 勺 has the shape of a ladle; the scooping detail comes from Nipponica, whose captured note describes scooping something up with a small ladle. Evidence: 06 characterEntries.勺 (formationNote, source 角川新字源 改訂新版) and 06 headedSections Nipponica. Publisher capture only; I did not open the live pages. Remedy: write "a pictograph of a ladle", or attribute the scooping image to Nipponica, which the next sentence already cites. Confidence: medium. formationExtra is truncated after its mention of 杓 (シヤク), so the rest of the Shinjigen text was not visible. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

F2. Severity: low. Path: words/一勺.md, Distinctive meaning: "The Seisenban Nihon Kokugo Daijiten also gives 一勺 an older sense, one scoop of a ladle". Impact: the source does not support "older". In the capture, the scoop sense is the only one the Seisenban glosses and cites, and it comes before the bare cross-references ( 容量の単位 ) ⇒しゃく（勺）① and ( 地積の単位 ) ⇒しゃく（勺）②. One of its two citations is Mori Ōgai's 雁 (1911–13), so the sense is not shown to be older or obsolete. Evidence: 06 headedSections 一勺 (kotobank 一勺-2007273), publisher capture only. Remedy: use "another sense" or "a further sense". Confidence: medium. I inferred sense order from the order of the captured terms.

## Checked and found correct (evidence noted)
- Arithmetic and naturalness of the 一勺 examples. 1 合 ≈ 180.4 ml, so 1 勺 ≈ 18.0 ml. 1 坪 ≈ 3.306 m², so 1/100 ≈ 0.033 m². Ten 勺 make 1 合. The Seisenban's hundredth of a 升 agrees (1 升 = 10 合 = 100 勺), and 10 升 make 1 斗 ≈ 18 L, matching JMdict 1444530. Both sentences are natural and grammatical; see optional S2. The いち to いっ contraction before し, as in 一斗 いっと, is correct and consistent with the 一 card's note about k, s, t and p.
- 只今, opened JMdict 1538960 (05-01). Sense 1 is the greeting (interjection, abbreviation, xref ただいま帰りました). Sense 2 is "now; at present; at the moment". Sense 3 is "just now; a moment ago". Sense 4 is "at once; right away; in a minute; shortly; soon". Every sense carries "usually kana". The spellings are ただ今 and 唯今, the latter marked rarely used. The card's claims, title order and spelling note all match.
- Digital Daijisen 只今 (06 capture). The four examples match, as do its note that the greeting abbreviates a longer phrase announcing one's return and the three time senses: this very moment or the present; the very recent past; and the very near future (soon, before long). The 現在 card's gloss "this very moment; the present" and the 直 card's "すぐ and じき" are faithful. The card's point that context distinguishes the three times matches the examples. The greeting is said by the person arriving: correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Seisenban 只今: it calls the word an emphatic form of いま, so "emphatic いま" is correct. 字通 heads 只今 read しこん, glossed as ただいま and the present, with a line by 李白. JMdict 1880250 has しこん marked archaic, glossed "just now". "Archaic word for 'now'" is supported by 字通. Kanjipedia 只 sense 1 gives the examples 只今 and 只管. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Typing alternatives. The prompts named on 今, 現在, さっき, 先程, すぐに, 早速, まもなく and 直 each fit 1538960 senses 2, 3 or 4, or Daijisen senses 1 to 3. The まもなく paragraph's "JMdict also glosses 'shortly; soon'" is verbatim from sense 4. The さっき prompt "a moment ago" is verbatim from sense 3. The exclusion reasons are accurate against the titles and tags in 06 typingAlternativeScreen: もうすぐ is titled "soon; almost", 今に is titled "before long; even now", and 直ちに carries the "reasoning" tag. I did not open the 直ちに article, so I could not verify that the tag really corresponds to a "direct consequence" sense; see S4. Each paragraph says "This does not make the two words interchangeable", and none implies more interchangeability than the sources support.
- 勺. JMdict 1324100 has しゃく, and せき restricted to 勺. 夕 is listed as an outdated kanji form. Senses are approx. 18 ml and 0.033 m². KANJIDIC2 has 3 strokes, radical 20 勹, glosses "ladle; one tenth of a go; dip" and no kun reading. Daijisen (capture) gives くむ and the sense of a tiny amount, the 2010 move from the Jōyō list to the kanji for personal names, and the mountaineering use: a tenth of one 合 of the route, a hundredth of the whole climb. The card's "hundredth of the whole climb" is the source's own wording. Nipponica says the value of about 18 ml was fixed in the Edo period. The Seisenban gives せき and the spellings 勺 and 夕. 字通 gives くむ and ひしゃく. The shape notes are correct: 勺 is on the right of 的, 約, 酌 and 釣, and 句 has 口 inside 勹. The exclusions 斗, 升, 酌, 尺 and 坪 are justified. Dropping the reading question is consistent with the せき collision evidence. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 只. KANJIDIC2 has 5 strokes, radical 30 口, シ, ただ, glosses "only; free; in addition". Daijisen heads ただ twice, with 只 among the spellings of each, and has sense 3, free of charge, and the ろは note. The Kanjipedia senses and the Shinjigen account (a meaning compound of 口 and 八, words trailing off, borrowed for ただ) are as captured. 字通 reads the 口 as a vessel for prayers rather than the mouth, and the 八 as a divine presence appearing. Checked in JMdict (05-01): 只者 1597000 is "usu. as 〜ではない". 只中 1431420 and 真っ只中 1604090 are as glossed. 只管打坐 2135780 is a Buddhism term, and the 曹洞宗 label comes from Daijisen and Kanjipedia. 只管 1010530 is a rarely used form of ひたすら. 1538900 lists 但 and 徒 as rarely used forms of ただ, so the 但 and 徒 note is accurate. The card's 只者 sentence is Daijisen's example, つらがまえ is correct, and the translation is fine. The shape notes on 兄, 員 and 貝 are correct. The exclusions 唯, 単, 独 and 専 are justified. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 一 and 今 kanji rows and list items: correct reading attribution (一 supplies イチ, shortened to いっ, in 一勺; 今 supplies いま in 只今). ただ: the added 只 link is accurate.
- rejectedSupportCandidates: all 32 counted. I opened 只者, 只中, 真っ只中, 只管打坐, 只管, 1538900, 1880250 and 2100660 (05-01), and 勺水 2841407 (rare term), 只事 1844900, 只の人 1891410, 只人 2681680, 只酒 2747290 and 只ならぬ 1565330 (irregular kanji usage, usually kana) in families-01..03. All reasons match. The rest rely on the publisher's notes. No rejected candidate looks like a better word card than 只今 (ichi1) or 一勺.
- absentDictionaryHeadings: the card's bounded wording ("on Weblio … on Kotobank, checked 2026-12-13") matches the records and their limits note.

## Unverified
F4 (kanji/只.md): "It was a particle added at the end of a phrase". The capture's formationExtra shows only that the character is borrowed for ただ, and the part about a phrase-final particle is not visible. I believe Shinjigen does say this, but I did not verify it. Please confirm against the live Kanjipedia page. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

## Optional suggestions
- S1 (words/ただ.md): the spelling sentence names only 只 and 唯. JMdict 1538900 also lists 徒 and 但 as rarely used forms, and its conjunction sense, which this card teaches, says "esp. 但 if written with kanji". The 只 card now refers to the 但 spelling, so adding 徒 and 但 would keep the two cards consistent. This is optional because the sentence is incomplete, not false.
- S2 (words/一勺.md, example 2): 一勺は坪の百分の一です could read 一勺は一坪の百分の一です, to parallel 一合の十分の一 in example 1. Both are acceptable.
- S3 (kanji/只.md): "jokingly called ろは" could follow Daijisen's 俗に more closely as "colloquially called ろは". The heading already says it is slang.
- S4 (words/只今.md, typing paragraph): 直ちに is excluded only because of its shown "reasoning" tag, while 早速 ("at once; without delay") is accepted. The rule is applied consistently, but a learner typing 只今 for 直ちに will be marked wrong, and a tag is a subtle cue to rely on. Consider whether that is intended.
- S5 (kanji/勺.md): you could note that JMdict marks the 夕 spelling as outdated.

## Material read and limits
Read completely, one file per call and in order: shared-read-list.json, 01-snapshot.json, 02-articles-01..05.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01.xml, 05-relevant-families-02.xml and 06-publisher-evidence.json (lines 1–1198, in three ranges). I also ran one grep over families-*.xml in the same packet directory for six entry IDs. I did not open family-index.json, the preselection files, 07-strokes.json, word-donor-screen.json or any rendered images, so I made no print-shape judgment. I did not inspect any live public source. All Kanjipedia, Digital Daijisen, Seisenban, 字通 and Nipponica claims were checked only against the publisher's captured evidence (06). The JMdict claims were checked against the entries opened in 05 and families-*. I did not check the native quiz behaviour or the collision counts myself; I took them from the publisher's 06 notes. No Git, edits, commands or other agents were used.