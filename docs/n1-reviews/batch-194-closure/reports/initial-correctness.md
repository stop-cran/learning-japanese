B194 blind correctness + scoped-coverage review (candidate fdd0d793…, base e0a101ce…). Serial, read-only.

READ: snapshot.txt, common-01..03, reused-01..03, changed-01..02, each in full with view. NOT inspected: the XML/frozen data, JMdict/KANJIDIC2 entries, Kanjipedia/Daijisen pages, comparison articles, other packet documents, or the git checkout. So I checked internal consistency and my own Japanese knowledge only. Every entry-ID, Kanjipedia-sense and "source-only" claim is unverified by me (stroke, radical and reading facts below come from memory). Mechanical evidence is not native speaker certification.

VERDICT — correctness: no blocking defect found. Coverage: complete for the shared sample. Confidence: moderate (limited to the sample text).

SCOPED COVERAGE
- 21 new articles confirmed: 10 kanji (購赦赴距践軌軸轄辱迅) + 11 words (侮辱 実践 恩赦 管轄 購入 赴く 赴任 距離 車軸 軌道 迅速).
- 13 reused confirmed: 任 侮 入 実 恩 管 踏 車 速 道 離 踏む 隔てる.
- Each reused kanji has the new word added to Common words, plus a JMdict "Additional word pair" line where missing. 侮 only has its 侮辱 link added; it already cites JMdict 1498260.
- The 離 Metadata was collapsed to one line (an edit shown in the diff) with no content loss.
- 踏む and 隔てる have back-references for 践む and 距てる, and they match the new 践 and 距 cards.
- Every new card links to its word cards. Every word card links back to its kanji.

CORRECTNESS (checked, no defect)
- Example sentences and readings are correct and the translations fit: 購入 (インターネットできっぷをこうにゅう), 実践 (じっせん), 恩赦, 管轄, 赴いた (おもむいた), 赴任, 距離 (にキロ), 車軸, 軌道 (satellite orbit; 軌道に乗った), 迅速に/な, 侮辱と受け取った.
- Grammar notes are sound: を/と/に/の/な usage; 恩赦を受ける subject; 管轄外.
- Kanji structure notes agree with my knowledge: 唇 = 辰+口; 振 = 扌+辰; 割 = 害+刂; 輩 = 非+車; 巡/辺/込 radical 辶.
- Stroke counts and radicals match my recollection: 購17/貝154, 赦11/赤155, 赴9/走156, 距12/足157, 践13/足157, 軌9/車159, 軸12/車159, 轄17/車159, 辱10/辰161, 迅6/辵162.
- Frontmatter kun lists vs quizKunyomi are consistent. Source-only readings (赦す, 距たる/けづめ, 践む, 轄くさび, 辱める) are deliberately kept out of the quiz.
- Okurigana is handled correctly (赴 writes おもむ; 辱 はずかし; 距 へだ), and the 距てる vs 距たる transitivity distinction is stated correctly.
- Disambiguation is sound: 許す vs 赦す permission, 速い/早い, 買う, 恥ずかしい, and 掛け軸 as a different object from the axle.
- No wrong homophone, reading or sense found.

Quiz-safety
- quiz_exclusions cover the obvious near-synonyms for every new card, e.g. 購:買, 赦:許免放, 距:遠隔離間, 践:踏履行, 迅:速疾早急, 辱:恥侮, 轄:管監統治.
- Distractors are visually similar but semantically distinct; the sample does not make clear why.
- One mild point: 軌 and 軸 are mutual visual lookalikes. 軸 is in 軌's distractors, but 軌 is not in 軸's (軸 uses 車 田 東). That is acceptable because the meanings differ. I would not change it.

MINOR, non-blocking
1. 距.md Notes: "different verb from intransitive 距たる below" — nothing is "below"; the 距たる explanation is in the Readings table above. Suggest "above". Severity low, confidence high.
2. 距.md Readings: "usually learn the spelling 隔たる" is plain text with no link or card. It is fine for a source-only row, but the learner has no destination for it. Optional.
3. 車軸.md: "the initial sound in the second part is already voiced" is cryptic. ジク is already voiced and there is no rendaku. Optional rewording, e.g. "no rendaku: ジク stays ジク".
4. 距.md Common words gives the entry as "[距てる]… へだてる (rare spelling of 隔てる)", linking to the 隔てる article. This is coherent; I only confirm the target exists in reused-03.
5. Targets referenced in the new cards that were NOT in my sample and whose existence I did not verify: 恥ずかしい, 実行, 練習, 線路, 管理, 支配, 買う, 買い物, 間隔, 許す, 速い, 早い, 向かう, 就任 words; kanji 冓/講/構/溝, 巨/拒/跡, 浅/銭/残, 軒/軟, 割/害/輩, 唇/振/長/時/店, 巡/辺/込. If the link checker passes these are fine.
6. Metadata trailing "No newline at end of file" appears in many diffs. This is the pre-existing convention in those files (some files already lacked it). Cosmetic only.

LIMITS: I cannot confirm JMdict entry numbers or senses, Kanjipedia URLs and their descriptions (e.g. 轄 pin/axle, 距 spur-before-distance, 辱 shell-tool origin), grade-8/JLPT tagging, or whether 践 and 赦 readings fall outside the standard-use table. Those were taken as stated in the packet.