Snapshot: d1a4767a8cb91308aa8c3de32746fa8db4d2a09b
(tree 023f51366dc661db639fbbf793edb11a3e4b0118, base 314cc2cd46f49b45232bf99576754ff68a822d41; reviewer model: Claude Opus 5.5, claude-opus-5.5)

B238 R2: independent read-only review of correctness and scoped coverage

VERDICTS
- kanji/黎.md: correctness CLEAN; coverage CLEAN
- kanji/黛.md: correctness CLEAN; coverage CLEAN
- words/黎明.md: correctness CLEAN; coverage CLEAN
- words/翠黛.md: correctness CLEAN; coverage CLEAN
- kanji/明.md (diff only): correctness CLEAN; coverage CLEAN
- kanji/翠.md (diff only): correctness CLEAN; coverage CLEAN
I found no actionable defects at NEEDS FIX level. Relative link targets outside the packet are UNVERIFIED. See Limits.

CHECKS PASSED (live means I opened the public page myself; packet means I relied on 06-publisher-evidence)
- 黎明 quotations (live Kotobank and Kanjipedia):
  - Digital Daijisen sense 2 reads 「民主主義の黎明」 in full on Kotobank.
  - Kanjipedia sense 2 reads as its example a work that heralds the dawn of modern art, with the headword printed as a dash. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The Seisenban gives 菊池寛's 無名作家の日記 (1918) line 「僕達は本当に黎明が来たと云ふ気がする」 as the first example of sense ②. The text and date are exact, and the translation is faithful.
  - All three examples belong to sense 2, so the article's statement that the examples are of the second sense is correct.
  - The Seisenban's etymological notes are rendered faithfully: 黎 as a time or the right moment, and, by another view, black, the sky still being dark. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - り‐めい ＝れいめい is cited from 文明本節用集 (室町中). "Muromachi-period dictionary" is correct. Note that the Seisenban also adds りめい under both senses.
- 翠黛 (live Kotobank):
  - Digital Daijisen senses 1 and 2 match the article.
  - Seisenban ①: eyebrow ink or painted eyebrows; its first example is from 和漢朗詠集.
  - Seisenban ②: a figure for mountains hazy with green. Its first example is 新撰朗詠集 (12C前), a kanshi line by 慶滋為政 in which the clouds part on the face of the peak and the hazy green of the mountains is delicate, followed by the 秋山図 sentence likening the mountains to hazy green after a fresh rain, written with the older kana やうな (1920, 芥川龍之介). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Seisenban ③: willow leaves.
  - So "earliest example 新撰朗詠集, then 秋山図" is correct. The やうな quotation is exact.
  - "Early twelfth century" is an acceptable gloss of 12C前, which means the first half of the century.
  - The elided Aozora quotation (packet capture) matches 山は高房山の横点を重ねた、新雨を経たような翠黛ですが. The ellipsis removes only the brushwork clause, and the translation is faithful.
  - The article gives no date for 秋山図. This avoids the conflict between the Seisenban's 1920 and Aozora's record of the magazine Kaizō, January 1921. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- 黎 (live Kanjipedia):
  - Readings: on レイ・リ; kun くろい・もろもろ・おおい.
  - Senses: Kanjipedia gives ① dark (examples 黎黒 and 黎明), ② many (example 黎元) and ③ a time or the right moment. This matches the card's "dark … many … a time or the right moment". [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - 15 strokes; radical 202.
  - Digital Daijisen 黎: the senses, the examples 黎明 and 黎民, and the name reading たみ match (packet).
  - The 黎元 explanation (black-haired heads without caps; 一説 もろもろ) is faithful (packet).
  - 字通's 黎黒の意…農民 and 声符 match (packet).
- 黛 (live Kanjipedia):
  - Kun readings: まゆずみ・まゆ・かきまゆ.
  - ① まゆずみ (eyebrow ink) and painted eyebrows, with the examples 黛青 and 眉黛; ② green mountains and trees, with the example 翠黛. So "Kanjipedia's second sense … 翠黛" is correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - 16 strokes; radical 203.
  - Shinjigen: 形声。黑と、音符代(タイ).
  - 字通's 声符は代 and the 釈名 line 眉毛を減じて之れを去り…其の處に代ふる are faithfully rendered (packet). The article correctly hedges this as the old dictionary's explanation.
  - Digital Daijisen 黛: 翠黛, 青黛 and 粉黛 under eyebrow ink; 黛青 and 翠黛 under 黒ずんだ青色 (packet).
- JMdict tags (opened in 05-relevant-families-01.xml):
  - 1575330 黎明: news2/nf36; two senses as glossed.
  - 1843430 黎明期: untagged.
  - 2769760 黎民 and 2769770 黎元: archaic.
  - 2736090 翠黛: no priority tag; sense 1 is an obsolete term; sense 2 is "hazy green (distant mountains)".
  - 1604210 眉墨/黛: 黛 is the second spelling; sense 3 is "(metaphorically) distant mountain range".
  - 1411540 黛青: untagged.
  - 2631380 青黛: sense 1 is obsolete.
  - 1555300 緑: 翠 is a rarely used kanji form.
  - All article claims about these tags are correct.
- Reading allocation: 黎 レイ through 黎明, the only tagged candidate. 黛 タイ through 翠黛 (both candidates are untagged; the 翠黛-over-黛青 rationale is sound). まゆずみ is recognition only, with quizKunyomi []. リ and くろ.い are source-only. This is coherent with 04-declarations and frozenRaw.
- Look-alikes: 秀 and 季 have 禾 at the top, and 移 has 禾 on the left; 袋 and 貸 have 代 at the top, and 黙 contains 黒. All correct. Quiz exclusions are sensible.
- Rejected support candidates: the reasons for 黎明期, 黎民, 黎元, 黛 (second spelling), 黛青 and 青黛 agree with the JMdict entries I opened. I did not open 黔黎, 萌黎, 黎族, 黎巴嫩, 黎明会 or the absence of 粉黛; for those I relied on the packet only.
- 明 and 翠 diffs: these add 黎明 and 翠黛 links, rows and entry IDs (1575330, 2736090). The glosses are consistent with the new articles. The relative links (../words/…, 黛.md) are well formed.

OPTIONAL SUGGESTIONS (none block acceptance)
1. 黎.md, "Meaning and origin" paragraph 3 (low; confidence medium). The sentence "an older sound-bearing component read リ or レイ, which is 禾 with a shortened right-hand part" slightly blurs Shinjigen. Live Kanjipedia reads: 形声。黍と、音符𥝢(リ、レイ)（[image 3483]は省略形）とから成る. The component is 𥝢 itself, the 古文 form of 利 (禾 plus a 勿-like part), and the image is its abbreviated shape inside 黎. Possible rewording: "…and the sound element 𥝢 (リ, レイ), which appears abbreviated in 黎". Related packet note: glyphImages.limits says the publishers show these characters only as images. That is wrong for Kanjipedia, which prints 𥝢 as text; only the abbreviated shape is an image.
2. 黛.md, coverage (low). Today a learner most often meets 黛 as a surname read まゆずみ (for example 黛敏郎 and 黛まどか). A one-line name note, parallel to 黎's たみ note, would help recognition.
3. 翠黛.md, "Distinctive meaning" (low). "The dictionaries' examples … come from written texts" understates the register. Consider saying it is a literary or poetic word. The 新撰朗詠集 example is itself a kanshi couplet.
4. 黎.md, 字通 sentence (trivial). 黎黒 means a dark, sunburnt complexion; that is the point of the link to farmers. "had the sense of dark" loses this nuance.

LIMITS AND MATERIAL READ
- I read in full, one call at a time and in order: shared-read-list.json, 01-snapshot.json, 02-articles-01/02/03.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01.xml and 06-publisher-evidence.json.
- Live public pages: Kotobank 翠黛 (all sections) and 黎明 (to the end of the Seisenban り‐めい entry); Kanjipedia kanji 黎 and 黛, and kotoba 黎明.
- Packet evidence only: Weblio Digital Daijisen pages, 字通 texts, the Aozora 秋山図 capture, Kanjipedia 黎い, 黛青 and 翠黛, and Digital Daijisen バイオテクノロジーの黎明期.
- Not opened: family-index.json, families-*.xml other than 05, preselection files, 07-strokes.json, word-donor-screen.json and the render PNGs. Stroke data and print shape are therefore not judged beyond the stroke counts confirmed on Kanjipedia and in KANJIDIC2.
- I could not check whether linked targets outside the packet exist, for example words/夜明け.md, 暁.md, 曙.md and 緑.md, or kanji/代.md, 眉.md and 墨.md. Note that 明.md lists 夜明け unlinked, so please confirm words/夜明け.md exists with the link checker.
- No edits, Git, commands or publication.