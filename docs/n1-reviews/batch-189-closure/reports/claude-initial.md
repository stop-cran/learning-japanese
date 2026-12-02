**Snapshot:** 672c445d6ca5cef8ba9adb2582fa33a734436013, the supplied packet. I saw no uncommitted changes.

**Scope:** Facets reviewed are correctness and scoped coverage. Comprehensibility, consistency and quiz safety are not assigned or reviewed.
- Reviewed: the 10 new kanji cards, the 16 new word articles, and the reused/changed articles (11 changed, including 態) as diffs only.
- Evidence: the packet's JMdict extracts (primary-1, families-1..8), external.txt, sources-sources, quiz-readingDispositions, quiz-curatedProjection and quiz-supportMappings. I also read gate-reading_exposure-1 for 態, 芳, 薪 and the other new cards, plus the reused-gate-*.txt files and reused-distractor-changes.txt.
- Reviewer: a single reviewer, Claude Sonnet 5.5 (claude-sonnet-5.5).

**Verdicts** (correctness / scoped coverage; comprehensibility is not assigned)

| Article | Correctness | Coverage |
|---|---|---|
| Kanji 舶, 艇, 艦, 芳, 菌, 薫 | CLEAN | CLEAN |
| Kanji 茎 | CLEAN | CLEAN; ケイ and キョウ are source-only and disclosed |
| Kanji 薪 | CLEAN | CLEAN; see Optional 1 |
| Kanji 藍 | CLEAN | CLEAN; ラン is source-only |
| Kanji 藤 | CLEAN | CLEAN; トウ is source-only, with 葛藤 flagged as outside the set |
| Words 船舶, 艦艇, 艦隊, 細菌, 菌類, 芳香, 茎, 薪, 薪炭, 薫風, 藍, 藤, 香る, 舶来 | CLEAN | CLEAN |
| Word 競艇 | CLEAN | CLEAN; see Optional 3 |
| Word 芳しい | UNVERIFIED | CLEAN |
| Reused/changed articles | CLEAN | CLEAN |

Notes behind the CLEAN verdicts:
- **Word entries match JMdict.** The senses and readings I checked match their entries, including 薪 まき (1365010, sense 1) versus たきぎ (sense 2, restricted).
- **薫り/薫る.** The note matches JMdict: 薫り is a rarely used kanji form of 香り (1589820), while 薫る is a spelling of 香る (1589830).
- **Reading mechanics.** せんぱく, くんぷう and かんば+しい are described correctly.
- **Reused changes.** The 態 distractor swap to [月, 北, 小] shows no correctness problem. The other reused changes only add links and JMdict metadata.

**Findings**

1. **Minor, correctness, UNVERIFIED** — words/芳しい.md, example 1.
   - **Claim:** "花の芳しい香りがした。 (はなのかんばしいかおりがした。)" uses かんばしい for fragrance.
   - **Evidence:** JMdict 1578885 sense 1, "sweet-smelling; fragrant; aromatic", supports the sense. かぐわしい (2073750, "usually written using kana alone") is the separate reading for the same spellings. The article's own "Distinctive meaning" paragraph warns the readings are not interchangeable. Example 1 gives no register or frequency qualification.
   - **Why it matters:** the rubric's natural-examples rule asks for attested or clearly qualified rare expressions. A learner may take かんばしい as the normal reading for scent.
   - **Remedy:** attest the sentence, or label the fragrance use of かんばしい as literary or uncommon and name かぐわしい as the usual reading for scent. Alternatively, replace the example with a second evaluative one.
   - **Confidence:** medium. I could not fetch Daijisen or Kotobank (the fetch was denied).

**Optional**
1. **薪 reading allocation.** The packet's own Kanjipedia record (sources-sources, 薪) lists シン and たきぎ in the standard-use table, with まき "outside the table". The quiz drills only まき, and たきぎ is source-only. This is supported by JMdict (まき is news1 nf21 and "usu. まき") and is disclosed in the card's readings row. One line in kanji/薪.md saying the standard table lists たきぎ would help learners expecting table readings.
2. **舶来.** The article doesn't say 舶来 may sound dated against 輸入品 or 外国製. JMdict has no register tag, so this is unverified polish.
3. **競艇.** "ボートレース is another way to refer to boat racing" is vague. The packet has no ボートレース entry; its related entry is only ボート (1123440). It could be read as covering rowing regattas.
4. **船舶.** "船 (ふね), also written 舟" omits the JMdict 1602800 note that 舟 is often small and hand-propelled.
5. **薫風.** The English translation's romanization "kunpuu" is nonstandard.
6. **Source-only readings.** On-readings the cards do not practise (茎 ケイ, 藍 ラン, 藤 トウ) have no quizzed word. They are disclosed, not defects.

**Limits**
- **Not fetched.** I fetched no external pages: the Kotobank request was denied, and I did not fetch Kanjipedia or the Jōyō table. The Kanjipedia formation claims (舶/白, 艇/廷, 艦/監, 芳/方, 菌/囷, 薪/新, 藍/監, 藤/滕, 薫/熏) are hedged in the cards and I did not re-check them.
- **Not opened.** I did not open the other gate, label, meaning, proof or sources-* files, quiz-accounting or the quiz-audit files, or inventory.json. Consistency, quiz safety and comprehensibility remain unreviewed.
- **No line numbers.** The viewer showed no line numbers, so I cite sections and quoted passages instead.
- **No native or device verification.**
