Snapshot: 54674d5942860b09df944a2ac82d366fa4cd5b12
Model: Claude Opus 5.5 (claude-opus-5.5)

B234 r5 delta recheck: correctness and scoped coverage. Base 16a739383572541779839c503c0ba6d8b900635e; prior reviewed revision r4 59230ef08293e50b4af071d2c73f55407a789032.

**Summary:** All 12 paths are CLEAN on both correctness and coverage. F2 is resolved. F1 is partially resolved: the Daijisen error is gone, but the new ledger wording misattributes 赳赳 to Kanjipedia's Shinjigen account (N1, low; ledger only, no learner card affected). I accept both declines (S2 and S4).

== Reconciliation of R4 items ==
- **F1 (赳 hold reason): PARTIALLY RESOLVED.**
  - Now correct: Daijisen's kanji item きゅう【×赳】 with ［音］キュウ and the example 赳赳; no Weblio word heading for 赳赳 (404); the 字通 entry; the hold still rests on the empty pinned JMdict family.
  - Still wrong: "in Kanjipedia's Shinjigen account of 赳". See N1.
- **F2 (諒とする register): RESOLVED.** The new paragraph is accurate:
  - JMdict 1553300 has no priority tag; 了承 and 承知 carry ichi1/news1.
  - The two dictionary examples are Daijisen's その申し入れを― and the 1881 rescript.
  - It is not presented as a dictionary label.
  - It correctly speaks only of the "dictionary examples", so the original company/union sentence is not miscounted.
  - It gives the learner the alternatives they need: 了承する and 承知する.
- **S1 (翼's help sense): RESOLVED (applied).**
  - The packet clauses and my live check of Kanjipedia 翼 support it: Kanjipedia's second sense of 翼 is to help, with 翼賛 and 扶翼 as examples, and its Shinjigen なりたち says the character is borrowed for the sense to help. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Weblio clause: Digital Daijisen's fourth sense of 翼 is to lend strength and help, with 翼賛, 翼成 and 扶翼 as examples. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - JMdict 1691010 扶翼 is glossed help, aid.
- **S2 (宮城遥拝 note): decline ACCEPTED.** It was optional, and leaving out an uncited historical claim is right.
- **S3 (遥か common mark): RESOLVED (applied).** 1546930 carries ichi1, news2 and nf39 on 遥か and はるか, and &uk; on both senses.
- **S4 (大輔 たゆう / no たすける question): decline ACCEPTED.**
  - The フ row only needs たいふ to show フ.
  - The card has no reading question at all, which the Notes explain.
  - The たす.ける row already states the rare-spelling status.
- **Unverified residuals: all seven now ACCEPTED** on the hashed short clauses:
  - 国会開設の勅諭‐明治一四年(1881) for 朕か心を諒とせん.
  - 天柱集(1348頃) and 書経‐太甲 for 啓迪.
  - Shinjigen: weighing what the other person means, which came to mean truth. The clause follows the statement of the character's components, so it is in the なりたち, which makes the Shinjigen attribution correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - 字通 [訓義] まことに and さとる for 諒.
  - 字通 車輪の輻を補強する木…とする説. The card's "records a view that 輔 first named a piece of wood added to a cart to strengthen it" is faithful. 説 is rendered as "a view", and "first named" is a fair gloss of an original-sense claim.
  - Daijisen 逍遥 example of strolling in the outskirts of a town. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Kanjipedia 迪 ③ふむ。すすむ。いたる。
  - Limit: these are short clauses, not full pages, except where I checked live (below).

== Regression check of every changed passage ==
**諒.md**
- Readings りょうかい, りょうさつ and りょうじょ are correct (JMdict 1553310, 1614990 and 2832537).
- 肯 ("affirm; consent") belongs with 諾. Excluding it is sound, and its Notes listing is consistent with the front matter.

**輔.md**
- "補 has 衣 (written 衤) on the left instead of 車, with the same 甫 on the right" is correct.
- The ritsuryō gloss "the government of ancient Japan based on Chinese-style law codes" is consistent with JMdict:
  - 1551190: codes of the Nara and Heian eras based on Chinese models.
  - 1738990: centralized governance, 7th–10th century.
  - "Ancient" matches the Japanese periodization 古代. Acceptable.
- 丞, 匡 and 陪 each carry "assist" in their titles, so they are legitimate exclusions. Front matter, Notes and 04-declarations agree.

**迪.md**
- 率 ("rate; lead; frank") overlaps "guide" through "lead", so the exclusion is reasonable.
- The Notes wording "guiding, leading and teaching" matches.

**諒とする.md**
- The F2 paragraph is above.
- Exclusions 応ずる, 承る, 嘉納, 許諾 and 分かる all overlap accepting or understanding; JMdict's own gloss for 諒とする includes "to understand".

**啓迪.md**
- 案内 ("guidance"), 教授 and 教育 overlap "guidance" and education.

**輔翼.md**
- The S1 sentence is above.
- The exclusions overlap "helping and protecting; aid":
  - 守る covers the "protecting" half of the title.
  - 天佑 is "divine aid"; おかげ is "help; thanks to".
  - 手伝い, 手伝う, 世話, 支える and 応援 match the 補佐 precedent list.

**遥か.md**
- The S3 sentence is above.
- とっくに ("long ago; already") overlaps "long ago". That is a correct exclusion, matching とっくに's own list (ずっと, 昔).

**遥拝.md**
- お参り and 祭る overlap worship, matching the 崇拝 precedent.

**Ledger 赳 reason:** see N1.

**Counts and identity:** The pair counts in r4-r5.diff (40 and 32) match 04-declarations, and 09-revision-bindings agrees that 遥, 啓, 拝 and 翼 are unchanged. The added exclusions only shrink the distractor pools; no title, reading selection, typing hint or Type grade changed.

**Conclusion:** No new unsupported claims on any card.

== Verdicts (correctness / scoped coverage) ==
| Path | Correctness | Coverage |
|---|---|---|
| kanji/諒.md | CLEAN | CLEAN |
| kanji/輔.md | CLEAN | CLEAN |
| kanji/迪.md | CLEAN | CLEAN |
| kanji/遥.md | CLEAN | CLEAN (unchanged since r4) |
| words/諒とする.md | CLEAN | CLEAN (was NEEDS FIX at r4; fixed by F2) |
| words/啓迪.md | CLEAN | CLEAN |
| words/輔翼.md | CLEAN | CLEAN |
| words/遥か.md | CLEAN | CLEAN |
| words/遥拝.md | CLEAN | CLEAN |
| kanji/啓.md | CLEAN | CLEAN (unchanged) |
| kanji/拝.md | CLEAN | CLEAN (unchanged) |
| kanji/翼.md | CLEAN | CLEAN (unchanged) |

== New actionable findings ==
**N1: Low severity.**
- **Location:** docs/n1-sources/batch-234-progress.json, deferredWindowRows[赳].reason (r4-r5.diff hunk @@ -596 … deferredWindowRows; the same text appears in 04-declarations and in revision-sources claims and deferred赳).
- **Claim:** "赳赳 … is given … in Kanjipedia's Shinjigen account of 赳".
- **Evidence:**
  - On Kanjipedia's 赳 page (live check of /kanji/0001398900), 赳赳 appears only in the 意味 section: the senses brave, fierce, strong and valiant, with 赳赳 as the example. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The section attributed to 『角川新字源 改訂新版』 is the なりたち, which reads only 形声。走と、音符丩(キウ)とから成る。
  - The packet's short clause, which joins the 赳赳 example to the source line naming the revised Kadokawa Shinjigen, runs across the boundary between the two sections. That is probably where the misreading came from. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **Impact:** A provenance misattribution in the ledger only. No learner-facing card is affected, and the hold rests on the empty JMdict family, which stays valid.
- **Remedy:** Write "in Kanjipedia's entry for 赳" (or "Kanjipedia's meaning section for 赳") instead of "Kanjipedia's Shinjigen account of 赳". Change revision-sources the same way if it is kept.
- **Confidence:** High.

== Optional suggestions ==
- **O1 (out of scope, unchanged retained text):** kanji/翼.md says "Historical formation is not established here." Kanjipedia's Shinjigen なりたち for 翼 (live) calls it a sound-and-meaning compound of 羽 with the sound element 異, borrowed for the sense to help. A later pass could cite it, and doing so would also strengthen the たすける row. This is not a B234 defect. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

== Material read ==
**Blind packet:** F\b234-54674d594286-blind\, every file read in full, in list order:
- shared-read-list.json
- 01-snapshot.json
- 02-articles-01 to 05.txt
- 03-retained.diff
- 04-declarations.json
- 05-relevant-families-01, 02 and 03.xml
- 06-publisher-evidence.json (full)
- 08-article-delta.diff
- 09-revision-bindings.json

**Delta evidence:** F\b234-54674d594286-delta-evidence\, read in full:
- revision-sources.json
- jmdict-entries.xml
- r4-r5.diff

**Live pages checked (2026-12-12):**
- kanjipedia.jp/kanji/0006999600 (翼)
- kanjipedia.jp/kanji/0001398900 (赳)

**Limits:**
- Residuals were accepted on publisher short clauses and hashes, not full captures.
- Not re-fetched live: Weblio 翼, Weblio 赳赳 (the 404), Kotobank 諒とする, 啓迪 and 輔, or Weblio 逍遥.
- 07-strokes.json, the family-index, the preselection trials and word-donor-screen were not re-read. They are unchanged in scope, and no reading selection changed.
- No Git, commands, edits or other reports.