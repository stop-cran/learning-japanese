Snapshot: 59230ef08293e50b4af071d2c73f55407a789032

B234 R4 independent correctness + scoped-coverage review (base 16a739383572541779839c503c0ba6d8b900635e). Model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
1. kanji/諒.md — CLEAN / CLEAN
2. kanji/輔.md — CLEAN / CLEAN
3. kanji/迪.md — CLEAN / CLEAN
4. kanji/遥.md — CLEAN / CLEAN
5. words/諒とする.md — CLEAN / NEEDS FIX (low, F2)
6. words/啓迪.md — CLEAN / CLEAN
7. words/輔翼.md — CLEAN / CLEAN
8. words/遥か.md — CLEAN / CLEAN
9. words/遥拝.md — CLEAN / CLEAN
10. kanji/啓.md (retained) — CLEAN / CLEAN
11. kanji/拝.md (retained) — CLEAN / CLEAN
12. kanji/翼.md (retained) — CLEAN / CLEAN (optional S1)
Outside the twelve paths: 04-declarations deferredWindowRows 赳 — NEEDS FIX (F1).

## Actionable findings
F1 — Severity: low-medium (provenance accuracy; hold outcome unaffected). Passage: 04-declarations.json deferredWindowRows[赳].reason: "Digital Daijisen has no heading for it on Weblio." Impact: the recorded reason contradicts the packet's own evidence; anyone re-auditing the hold would find a false absence claim. Evidence: 06-publisher-evidence.json headedSections has a Weblio デジタル大辞泉 entry for 赳, heading "きゅう【×赳】", matched terms "［音］キュウ" and "赳赳" (sha 0a79be65…). The 赳赳 example is therefore also given in Daijisen's kanji item, not "only by 字通 and the character dictionaries" (defensible only if Daijisen's 漢字項目 counts as a character dictionary). Remedy: replace with e.g. "Digital Daijisen heads 赳 only as a kanji item (［音］キュウ, example 赳赳), with no word heading for 赳赳"; keep the hold, which rests correctly on the empty pinned JMdict family. Confidence: high.

F2 — Severity: low. Passage: words/諒とする.md, Meaning / Distinctive meaning. Impact: the prose never says the expression is formal or written (only the `formal` tag does). The other three kango cards explicitly say "a word to recognize when reading", so a learner could treat 諒とする as everyday speech. Evidence: JMdict 1553300 has no priority tags; the only cited contexts are Daijisen's 申し入れ example and an 1881 imperial rescript. Remedy: add one sentence, e.g. "諒とする is formal and mainly written, found in official statements, negotiations and letters; in conversation 了承する, 納得する or 分かる are used." Confidence: medium-high.

## Checks that passed (by topic)
- Quotations and translations, verified verbatim:
  - Daijisen 諒とする gloss and its example of accepting a proposal. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Nikkoku's 1881 rescript example of 諒とする; the card's note that か there is read が is accurate. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Daijisen 輔翼 example from Shimazaki Tōson's Yoake mae, about having no course but to assist the imperial court (checked live on Weblio; the card's kana のほか matches the page). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Kanjipedia 輔翼 天子を… and 鳥が羽でかばうように.
  - Kanjipedia 遥か examples: a house far beyond, an event of long ago, and a younger brother who is far taller (checked live). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Daijisen 遥拝 example of worshipping from afar while facing east. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Kanjipedia 啓発 example of an insight that enlightens younger people. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Translations are faithful, and the original examples are natural and correctly labelled as original.
- Readings and quiz allocation:
  - 諒 リョウ and 迪 テキ are selected. The other kun readings are correctly source-only: KANJIDIC2, Kanjipedia and 字通 list them, and no pinned JMdict word uses them.
  - 輔 and 遥 have no reading question for documented reasons: the collision provenance shows ほ/ぼ against 簿, よう against 陶 (Kanjipedia ヨウ), and とおい/ながい among the はるか choices, each in 128/128 draws. The card notes describe this accurately.
  - 輔's たす.ける is a recognition example only, which fits JMdict marking 輔ける as a rarely used kanji form.
- JMdict claims all match the family XML:
  - 諒解 and 諒承 are rare forms; 諒察 also has 亮察 and 了察.
  - 輔佐, 輔助 and 輔導 are rare forms; 輔弼 also has 補弼; 輔翼 also has 補翼.
  - 啓発 has news1 and 啓迪 has no priority tag; 訓迪 is a rare term.
  - 遥か is usually kana and lists 遙か (out-dated).
  - 遥々 is usually kana.
  - JMdict, Daijisen and 字通 all head the word as 遥拝; the Rekishi Minzoku Yōgo Jiten heads it as 遙拝.
- Etymology and sound elements:
  - Shinjigen 音符京, 音符甫, 音符由 and 音符䍃 are confirmed.
  - 字通 calls all four 形声 and names 京, 甫 and 由 as sound elements (声符); this is confirmed.
  - Nikkoku: 輔 = 頬骨, 車 = 歯ぐき; Daijisen cites the 春秋左氏伝. Both confirmed.
- Stroke counts match KANJIDIC2 and 字通: 15, 14, 8, 12, and 遙 = 14.
- Look-alikes and distractors are sound and none overlaps the target meaning.
- Daijisen absence for 迪 and 啓迪 is confirmed, with a bounded limit.
- 輔's すけ and the name readings たすく/たすけ are confirmed.
- Retained cards: the diffs only add reciprocal common-word links and JMdict IDs, all correct. All eight required reciprocal pairs are present.
- 宮城遥拝 is not mentioned, so there is no claim to check.

## Optional suggestions (not defects)
- S1, 翼: 輔翼's "How the kanji combine" presents 翼 only as "wing", with "help" as a metaphor. 翼 has its own help sense (たすける, as in 翼賛 and 扶翼), which the 翼 card's たすける row already records. Half a sentence linking the two would help.
- S2, 遥拝: an optional historical note on 宮城遥拝 (bowing toward the Imperial Palace, a practice imposed in wartime) would help learners who meet it in historical texts. It needs a cited source if added.
- S3, 遥か: could mention that JMdict marks it common (ichi1/news2), which sets it apart from the rare words in this batch.
- S4, 輔: 大輔 also has JMdict reading たゆう. The card could also say that 輔's たすける kun question is withheld because 輔ける is a rarely used spelling; the notes only explain the on-reading collision.

## Unverified residuals (low stakes; plausible, not captured in the packet)
- Nikkoku's "earliest example" claims: 諒とする (1881 rescript) and 啓迪 (a letter of about 1348, plus its 書経 citation). Only the quoted example text and 字通's example about enlightening later people are captured. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Shinjigen's "weighing what the other means" explanation for 諒.
- 字通 まことに/さとる for 諒 under 訓義. Captured 字訓 are まこと・あきらか・たすける, and 名義抄 has アキラカニ.
- 字通's "wood added to a cart" view for 輔.
- Daijisen's 逍遥 example 郊外を逍遥する.
- Kanjipedia's "arrive" sense for 迪.

## Material read and limits
Read in order, in full: shared-read-list.json; 01-snapshot.json; 02-articles-01 to 04; 03-retained.diff; 04-declarations.json; 05-relevant-families-01 to 03.xml; 06-publisher-evidence.json (read in full with forceReadLargeFiles because it is 32 KB). Live checks: weblio.jp/content/輔翼 (Daijisen) and kanjipedia.jp/kotoba/0006958100 (遥か). Everything else relied on the publisher-evidence extracts, not live entries.

Not read: family-index.json, families-*.xml, preselection-*, 07-strokes.json, word-donor-screen.json, Git, the primary checkout and other reports. No edits, commands or publication.