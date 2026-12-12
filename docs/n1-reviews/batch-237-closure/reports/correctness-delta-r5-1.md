Snapshot: b3e156ff425b4ffb8d23397e0407db3a94e5ef93
Model: Claude Opus 5.5 (claude-opus-5.5)

B237 r5 delta recheck: correctness and scoped coverage (read-only; base 86a3ef21, prior reviewed r3 2cd5ba63)

1. Reconciling the R3 items
- F1 (馨香's two readings vs the 駿馬 rejection): RESOLVED.
  - The new 駿馬 reason (ledger :851 hunk) makes 優駿's qualification the deciding ground: news2 and one reading (jmdict-entries.xml 1955060). It says outright that two readings are not a rule on their own, and names 馨香 as the case with no tagged alternative. That removes the inconsistency.
  - 馨香 Meaning now says "this card's reading and typing exercises use けいこう". The 馨香 mapping records the harness behaviour.
  - The JMdict 1873170 pin confirms けいこう/けいきょう, untagged, with senses fragrance and honor.
  - I accept that remedy (a) needs an app change and is out of batch scope.
  - Limit: the harness claims (けいきょう never offered as a wrong choice; Type grades kana けいきょう Wrong) come from the writer's analysis in revision-sources.json writerF1Analysis. I did not see the stdout.tsv or the type-boundary file myself.
- S1 (shorten the trial-run Notes on 颯, 馨, 魁): "no change" ACCEPTED. It was optional, the paragraphs match the published withheld-question notes on 邑/錘/鞠, and they give the learner real information: why there is no reading question and where the reading is practised.
- S2 (metalinguistic second example on 馨香): RESOLVED. The example was removed and its content moved into Meaning. "The example is…" and the removal of "The second example is original." are consistent with this. The single remaining quotation and its attribution are unchanged from R3, where I verified them against Kotobank 488325.
- S3 (reading of 駿州): RESOLVED, and the correction is right.
  - 駿州 (すんしゅう) is "another name for Suruga".
  - 駿府 (すんぷ) is "the seat of its provincial government, now Shizuoka City". I verified this live on Weblio's Digital Daijisen entry for 駿府: 駿河(するが)国府の所在地。現在の静岡市。
  - r3's "for the province of Suruga" was indeed loose for 駿府.
  - 駿州: I rely on the supplied capture clause (駿河(するが)の異称) and 06 supplementaryWordHeadings; not checked live.
- S4 (name KANJIDIC2 in the source-only rows): RESOLVED on 駿 すぐ.れる and 魁 かしら. The KANJIDIC2 cache values in revision-sources.json agree: 駿 kun すぐ.れる; 魁 kun さきがけ, かしら.
- S5 (exclusion directions): "no change" ACCEPTED. The quoted docs/content-format.md rule ("A declaration on either card excludes that direct pair both against the target and among chosen distractors"; symmetric, not transitive) answers my question. I did not open content-format.md myself; I rely on the quotation.
- UNVERIFIED Shinjigen sound shifts: RESOLVED. Checked live:
  - Kanjipedia 0002601100 (颯) shows that 颯 is a phonetic compound of 風 with the sound element 立, read リフ and shifting to サフ; source 角川新字源 改訂新版. The article's "リフ changing to サフ" is faithful. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Kanjipedia 0000823200 (魁) shows that 魁 is a phonetic compound of 斗 with the sound element 鬼, read クヰ and shifting to クワイ; same source. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Same pages: 颯 on サツ・ソウ, kun はやて, 14 strokes; 魁 kun かしら・さきがけ・おおきい, 14 strokes. All consistent with the cards.
- Glyph images: still UNVERIFIED. I did not open the image files. The 06 glyphImages limits note says the identifications are the writer's visual reading.
- まろ eyebrow sense: the JMdict 1525740 pin in 05-relevant-families-02 has sense 2, "(person having) thin or shaved eyebrows". That supports the gloss as a JMdict sense. Any claim beyond the JMdict gloss remains as unverified as it was at R3.
- App behaviour: still UNVERIFIED on a device (harness only).

2. Regression check of every changed passage (08-article-delta.diff = article hunks of r3-r5.diff; ledger hunks read in r3-r5.diff)
- kanji/颯.md Meaning: the added clause "颯然 (さつぜん), which Kanjipedia equates with 颯颯" is supported.
  - Supplied capture: Kanjipedia 0002601600 says that 颯然 is the same as 颯颯 (サッサツ). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Live: the Kanjipedia 颯 page lists 颯颯 and 颯然 together under sense ①.
  - Digital Daijisen also lists "颯颯・颯然" (06 headedSections, Weblio 颯).
  - Accurate. Minor wording issue only; see optional O1.
- kanji/颯.md Metadata: adds the Kanjipedia 颯然 link. OK.
- kanji/馨.md Meaning: 芳馨 (ほうけい) is glossed by 字通 as 芳香 (ほうこう), "fragrance". Verified live on Kotobank 芳馨-2864160: 【芳馨】ほうけい 芳香。, 普及版 字通.
  - Pinned JMdict 1517760 confirms 芳香 ほうこう (news2/spec2) and the gloss includes "fragrance".
  - Dropping the second (じつう) reading is correct, since the first mention now carries it.
  - Metadata adds the Kotobank link and 1517760. OK.
- kanji/駿.md スン and すぐ.れる rows and Metadata: see S3 and S4. No regression.
- kanji/魁.md かしら row: see S4. No regression.
- words/颯爽.md: the reading ゆうそうでこころよい is correct per pinned 1539850 勇壮 ゆうそう and 1199970 快い こころよい.
- words/馨香.md: see F1 and S2. The Meaning sentence remains grammatical, and the single example plus its attribution are intact.
- words/麿.md: the typing_hint "One kanji joining 麻 and 呂" and the matching body sentence are accurate.
  - The Seisenban statement that the character 麿 is said to have been made by combining 麻呂, and Kanjipedia's description of it as a kokuji that merges 麻呂 into one character, support "joining". [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The hint no longer prints the answer, and it follows the published part-description pattern (森, 柳, 柾).
  - The body text and front matter agree.
- Ledger:
  - The 馨香 reason and untaggedJustification are identical to each other and consistent with the article.
  - The 駿馬 reason is consistent with 06 rejectedSupportCandidates.
  - The 駿 スン and すぐ.れる and 魁 かしら reasons mirror the articles verbatim.
  - The three supplementary bindings (駿州, 駿府, 芳馨) carry hashes that match the shortClauses captures.
  - "five native receipts" is an internal bookkeeping fix that I cannot cross-check.
- No new unsupported claims found. The 9 scopes that 09-revision-bindings.json lists as byte-identical (kanji/麿, words/優駿, words/首魁, 優, 呂, 爽, 首, 香, 麻) keep their R3 verdicts. 03-retained.diff is unchanged in substance.

3. Verdicts (correctness / scoped coverage)
- kanji/颯.md: CLEAN / CLEAN
- kanji/馨.md: CLEAN / CLEAN
- kanji/駿.md: CLEAN / CLEAN
- kanji/魁.md: CLEAN / CLEAN
- kanji/麿.md: CLEAN / CLEAN (glyph-image identification UNVERIFIED, as at R3)
- words/颯爽.md: CLEAN / CLEAN
- words/馨香.md: CLEAN / CLEAN
- words/優駿.md: CLEAN / CLEAN
- words/首魁.md: CLEAN / CLEAN
- words/麿.md: CLEAN / CLEAN
- kanji/優.md, kanji/呂.md, kanji/爽.md, kanji/首.md, kanji/香.md, kanji/麻.md (changed passages only): CLEAN / CLEAN

4. New actionable findings
None.

5. Optional suggestions
- O1 (kanji/颯.md, Meaning paragraph, line 24): the inserted clause produces "two senses: … as in 颯颯 …, and 颯然 …, which Kanjipedia equates with 颯颯, and a brisk, energetic manner…". With three "and"s, a reader can take 颯然 for a separate sense.
  - Suggested wording: "…as in 颯颯 (さっさつ), "rustling, soughing," and 颯然 (さつぜん), which Kanjipedia treats as the same word; and a brisk, energetic manner, as in…". Alternatively, move the Kanjipedia equation into a parenthesis.
  - Wording only; the facts are correct. Confidence: medium that a learner might stumble on it.
- O2 (carried over from R3, still optional): 優駿 "Japanese Derby" vs JMdict's "Japan Derby" ordering. No change needed.

6. Material read and limits
- Packet, read in full, one view per call: F\b237-b3e156ff425b-blind\
  - shared-read-list.json
  - 01-snapshot.json
  - 02-articles-01…07
  - 03-retained.diff
  - 04-declarations.json
  - 05-relevant-families-01/02/03.xml
  - 06-publisher-evidence.json (whole file)
  - 08-article-delta.diff
  - 09-revision-bindings.json
- Delta evidence, read in full: F\b237-b3e156ff425b-delta-evidence\
  - revision-sources.json
  - jmdict-entries.xml
  - r3-r5.diff (ledger plus articles)
- Live pages I checked myself:
  - Kanjipedia 颯 (https://www.kanjipedia.jp/kanji/0002601100)
  - Kanjipedia 魁 (https://www.kanjipedia.jp/kanji/0000823200)
  - Kotobank 字通 芳馨 (https://kotobank.jp/word/芳馨-2864160)
  - Weblio Digital Daijisen 駿府 (https://www.weblio.jp/content/駿府)
- Supplied evidence relied on, not opened live:
  - Weblio 駿州 and Kanjipedia 颯然 (capture clauses in revision-sources.json)
  - Digital Daijisen "颯颯・颯然" (06 headedSections)
  - the KANJIDIC2 cache values
  - the docs/content-format.md quotation
  - the harness results (reading quiz and Type grading) and F\b237-r5-revision-comparison.json, which I did not open
  - the "five native receipts" count
- Not inspected: no rendered images, no glyph image files, no app on a device.
- No Git, commands, edits, other agents or other reviewers' reports.