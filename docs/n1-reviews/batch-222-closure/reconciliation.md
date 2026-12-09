# B222 review reconciliation

B222 adds the kanji 皓, 眸, 碧 and 碩 and the words 明眸皓歯, 碧玉, 碩学 and 紺碧. The retained kanji 学, 明, 歯, 玉 and 紺 each link the new word in a reading row and add its JMdict ID to their Metadata. The retained word 紺 and the new word 紺碧 accept each other as Type alternatives. 皐 from the same source window is deferred: its only priority-tagged family is 五月晴れ, whose news2 tag belongs to the 五月 spelling, and its other pinned families give an unflagged alternative spelling, an obsolete or kana-usual 皐月, a kana-usual 皐月鱒 and an archaic 九皐.

Three candidates were reviewed, each a signed commit whose sole parent is the public head `6b216f6467b5a6922f0a040dabd8bd0c36be4ef2`:

- R1 `b95991ebb5e6188a12f9226590e836140415ae68`;
- R2 `cba46d0a081e878d5732e2d0d3a103980b758774`, which added 碧玉, the reciprocal 紺 and 紺碧 typing alternatives, seven Kotobank heading declarations and a stronger 碩学 translation;
- R3 `a123edea489cca5eab052c24509e7952289e4a9b`, which moved the 紺碧 sentence off 碧's ヘキ reading row into its Meaning section.

No file changed after the R3 reviews, and no integration merge was needed.

## Reviews and verdicts

Three blind reviewers, each from a different model family, worked one after another:

- **Correctness:** Anthropic, `claude-opus-5.5`. Initial report on R1, delta report on R3, full-read report on R3.
- **Consistency and quiz safety:** OpenAI, `gpt-6.1-sol`. Initial report on R1, delta reports on R2 and R3, full-read report on R3.
- **Comprehensibility:** Google, `gemini-4-neon`. Initial report on R3.

On R3, all 14 paths are CLEAN for correctness, consistency and quiz safety, comprehensibility and scoped coverage. No owner exception was needed.

- **碧's ヘキ supplier (consistency F1, resolved):** The consistency reviewer's R1 report marked 碧 NEEDS FIX. The only word linked on its ヘキ row was 紺碧 こんぺき, where 碧 is read ペキ after ン, and neither article explained the change. Issue 60 comment 7058679348, point 3, keeps sound-changed words off reading rows.
  - R2 added 碧玉 へきぎょく (JMdict 1509390), which supplies ヘキ unchanged, as the declared ヘキ word, with links both ways to 碧 and 玉. It explained ヘキ→ペキ in 紺碧.
  - The consistency delta report on R2 kept a low residual (F1-R): 紺碧 was still mentioned on the ヘキ row. R3 moved that sentence to 碧's Meaning section, and the row now lists only 碧玉 and 碧空.
  - The consistency delta report on R3 marked F1-R resolved, the correctness delta report found no regression, and both full-read reports confirmed the resolution.
- **紺 and 紺碧 in Type (consistency F2 and correctness F2, resolved):** The Type prompts for 紺, “navy blue; deep blue”, and 紺碧, “deep blue; azure”, show overlapping titles and the same noun and colour cues, so each correct spelling was graded Wrong for the other.
  - R2 added reciprocal typing alternatives and explained them in both articles, keeping the meaning-quiz exclusion.
  - The installed Type trial now grades both directions Alternative, while 青, 真っ青, 藍, 碧 and 碧空 stay Wrong.
  - The consistency delta report on R2 and the correctness delta report on R3 mark this resolved, and both full-read reports confirmed it.
- **明眸皓歯 and Yang Guifei (correctness F1, resolved):** The origin note says Du Fu's line recalls Yang Guifei after her death. It rested on Kotobank's 四字熟語を知る辞典 section, which R1 had not declared. R2 declared the section with its terms, the 2026-12-09 heading recheck found it live, and the article text did not change.
- **碩学 example (correctness O1, resolved):** “Leading scholars” was weaker than the headword sense. R2 changed it to “Great scholars”, which the correctness reviewer checked against JMdict 1383720 and the Daijisen and Nikkoku senses.

## Optional suggestions, not applied

Six optional suggestions were weighed against the cards and left unchanged:

- **きよい on 皓:** Kanjipedia also gives the kun reading きよい. KANJIDIC2 does not list it, and the card does not claim to list every reading.
- **Exclusions in Notes:** Legacy quiz safety warns 34 times that an exclusion is not mentioned in Notes (皓 14, 眸 2, 碧 4, 碩 14). The exclusions are visible in each card's metadata.
- **Literary exclusions:** 明眸皓歯 excludes 洵美 and 斐然, and 碩学 excludes 鴻鵠 and 画伯. The reviewer judged these harmless literary neighbours.
- **ジャスパー:** Typing the loanword ジャスパー for 碧玉's “jasper” prompt is graded Wrong. No ジャスパー card exists, and a typing alternative must name an existing word card. The article names ジャスパー as the loanword in its Synonyms section. If a ジャスパー card is added later, its interaction with 碧玉 should be reviewed then.
- **紺碧 as an option for 碧玉:** 碧玉's meaning quiz always includes 紺碧. “Jasper” and “deep blue; azure” do not overlap, so the reviewer saw no need for a change.
- **Abstract 碩学 example:** Both examples use the person sense. The abstract sense “profound learning” is covered in prose with 博学, JMdict's glosses are both person senses, and no attested abstract-sense sentence was at hand.

## Scope and evidence

**Shared sample.** The shared sample was:

- all eight new articles;
- the changed reading rows, Metadata lines, typing alternative and direct interactions on 学, 明, 歯, 玉, 紺 and the word 紺.

**Dictionary support.** 42 pinned JMdict families cover the five window kanji: 22 for 碧, eight for 皓, six for 眸, three for 碩 and four for 皐, with 明眸皓歯 shared by 皓 and 眸. Thirty more entries were checked as comparisons. They support four new word identities and ten reading dispositions.

**Readings.** Four on readings are practised: コウ, ボウ, ヘキ and セキ. しろい and ひかる on 皓, ム and ひとみ on 眸, ヒャク on 碧 and おおきい on 碩 are explained as source readings only.

**紺碧's sound change.** 紺碧 is linked from 碧's Meaning and Common words sections and from 紺's コン row, not from 碧's ヘキ row.

**Links.** All ten mapped kanji–word pairs link both ways.

**Evidence handling.** A reviewer's link to evidence does not imply the reviewer personally read every external source. Kotobank's raw responses differ between fetches, so the dictionary pages were checked by heading and source terms, not byte identity. All 20 declared headings were rechecked live on 2026-12-09.

**Quiz safety.** The installed checks covered 36 kanji and 45 word meaning-exclusion pairs. The curated distractors are:

- 浩, 酷 and 皇 for 皓;
- 睦, 牧 and 冒 for 眸;
- 碑, 伯 and 拍 for 碧;
- 頑, 項 and 碑 for 碩.

Selector trials ran against Android core `fb79ecd8` on 2,121 kanji and 5,885 words. None of their meaning-exclusion or reading checks failed. Each Type stage ran 54 inputs. Removing the new targets' declarations changed one result: 紺 typed for 紺碧 goes from Alternative back to Wrong. No hint changed. The reverse direction, 紺碧 typed for 紺, comes from the retained word 紺 and is Alternative in both stages.

Small-pool trials on the current tree ran 97 kanji arms with no hit. The 18 word arms had one hit, inherited from the public parent: a two-card 九 plus 句 pool offers く as a wrong option in 128 of 128 trials. The 爾 plus 泥 trial was not rerun. 爾, 泥, 九 and 句 are byte-identical to the public parent, so both inherited residuals are unchanged; B222 neither introduced nor fixed them.

The reverse kanji screen, over 2,117 retained kanji, generated no reverse-reading check for 皓, 眸, 碧 or 碩 and found no new ordinary or name-only reading collision. The whole-word screen scanned 219,335 JMdict entries against 5,881 retained words and found no retained word that one of the four new readings could newly answer.

**Reviewer evidence limits.** The R3 delta reviewers first read only what the change required. Each then re-read, one call at a time, the shared-read list and all twelve files it names, and the view counter credits every line of those thirteen files to both. Those full-read reports found nothing new, and they are the source of the final correctness and consistency verdicts.

The receipts record screenshot requests, not confirmed pixel exposure:

- comprehensibility: 13 requests;
- consistency: five in the initial review, four on R2 and two on R3;
- correctness: none.

The comprehensibility reviewer fetched no external page. The correctness reviewer freshly fetched Kotobank's 碧玉 page on R3 and Kanjipedia's 碧 page in its full read, and the consistency reviewer fetched Kotobank's 碧玉 page on R2.

**Validation and delivery limits.** The canonical validator reported zero errors, and the suite passed 528 tests.

Historical lint reported 19 errors and 19 warnings:

- Eight errors object to the phonetic key and the phonetic-compound tag on the four new kanji. The current authoring rules support both.
- Eleven errors are retained metadata readings of 明 (eight) and 歯 (three) with no Readings row. Those tables are declared selective, and the public parent already had these gaps.
- The 19 warnings are on retained cards: 学, 明, 歯 and 玉 are outside the N1 source index and have no practised-reading keys, and seven retained words lack a Dictionary line or its JMdict ID.

The metadata scan lists 26 whole-run gaps, all on retained lines of 学, 明 and 歯 that the parent already had; the parent had 29, and three on 紺 were cleared. The historical quiz-safety check reported zero errors and 34 warnings.

The examples are not quotations, and dictionary pages support readings, senses and register, not frequency; none of the four new words carries a JMdict common-word tag. The only rare glyph in the 14 articles is U+2E8D in the retained 学, which the parent already had.

The authoring ledger verified 2,320 required pairs, including all 810 frozen pairs. The four **locally built** packages hold 11,539 files and 39,374,290 compressed bytes. The local archive verified 11,538 runtime hashes with no legacy warnings.

The 28 browser captures of the 14 articles are not handset, font or scheduling checks, and no Android import receipt was produced for B222. Public signatures, CI, the served ZIP and downloads belong to the later publication receipts.

B221 cites six Kotobank sections on its kanji pages (瑞, 瑳, 瑶 and 瑶台) without a heading declaration in its record. That is a separate maintenance item; B222 did not reverify them.

After publication, 1,131 of the 1,228 frozen additions will have cards (1,125 N1 and six preserved N2 placements) and 97 name-use rows will remain; the other four of the 1,232 source rows were pre-existing members. B221's reconciliation put the 1,127 then delivered against 1,232 frozen source members; the denominator was 1,228. This batch does not complete issue 60.
