B222 r3 full-read report: correctness and scoped coverage for candidate a123edea489cca5eab052c24509e7952289e4a9b (parent 6b216f6, tree 3c43480). This was a read-only review. Tool calls ran one at a time; I used no agents and hit no permission denials. I did not open any other reviewer's report or any writer rationale outside the packet.

**Verdict:** the full read confirms the earlier delta report. Correctness is clean on all 14 paths and on the ledger. N1 stays low, and the full read found no new findings.

FULL READ (serial, every line returned)
I read shared-read-list.json (12 names) and then each listed file in full:
- 00-readme.txt
- 01-snapshot.json
- 02-articles-01.txt (皓, 眸, 碧, 碩, 明眸皓歯)
- 02-articles-02.txt lines 1–257, to end of file (碧玉, 碩学, 紺碧, 学, 明, 歯)
- 02-articles-03.txt (玉, kanji/紺, words/紺)
- 03-retained.diff
- 04-declarations.json in ranges 1–200, 201–450, 451–750 and 750–end; the closing brace was returned
- 05-selected-families.xml
- 17-since-initial-review.diff (1–230, 231–470, 471–649)
- 17b-since-prior-candidate.diff
- 23-citation-declarations.json
- 23-heading-live-recheck.txt

Earlier in this stage I also read 08-type-installed.tsv in full, plus selected rows of gate-word_quiz.txt and 20-current-words.tsv.

RECONCILIATION (after the full read)
- **F1: RESOLVED (confirmed).** 04-declarations.json publisherHeadings now includes 明眸皓歯 › 四字熟語を知る辞典, with matched terms 杜甫, 江頭に哀しむ, 楊貴妃が亡くなった後 and 明眸皓歯 今いずくにかある. The live recheck reports this heading as ok. 23-citation-declarations reports 8 paths, 20 cited sections, missing [] and unknown []. My own count of the Kotobank sections named on the eight articles agrees: 2+3+2+2+3+2+3+3 = 20. The 明眸皓歯 article text is unchanged, and my fresh r1 reading of that section still supports "after her death".
- **O1: RESOLVED (confirmed).** 02-articles-02 words/碩学.md example 2 reads "Great scholars…". This matches JMdict 1383720 in 05, glossed great scholar; profound scholar.
- **F2:** stays resolved, unchanged.
- **O2–O4:** unchanged and still optional.

**N1 (low): confirmed, with one refinement.** In words/碧玉.md, typing ジャスパー for the "jasper" Type prompt is graded Wrong (08-type-installed: 碧玉/ジャスパー → Wrong). The article's Synonyms paragraph (02-articles-02.txt line 27) itself calls ジャスパー "the loanword for the same stone".
- The ledger's limits section already records that ジャスパー has no article (17-since-initial-review.diff, ledger limits). So the writer knows about it, but no learner-facing text or typing alternative mitigates it.
- 17-since-initial-review.diff (ledger reason for words/紺.md) says these cards show only the noun and category cues, not the kango type. That makes ジャスパー a plausible learner answer.
- Remedy, either one:
  - one Synonyms sentence saying the Type prompt asks for 碧玉 and that ジャスパー is the loanword; or
  - typing_alternatives: [ジャスパー], if the validator accepts a form that has no article.
- Confidence: high on the grading; medium on how much it matters to learners.

**Optional note:** 碧玉's meaning quiz always draws 紺碧 as an option. Their meanings do not overlap, so no fix is needed. Unchanged.

NO NEW FINDINGS FROM THE FULL READ
Points the full read confirmed:
- **Declaration arithmetic.** The kanjiQuizAudit pair count (36) and wordQuizAudit pair count (45) both match the per-word exclusion lists.
- **Reciprocal pairs.** requiredReciprocalPairs (10) matches the links in the articles: 碧/玉↔碧玉, 碧/紺↔紺碧, 明/歯/眸/皓↔明眸皓歯 and 碩/学↔碩学.
- **Readings.** The readings block selects 碧 ヘキ from 1509390. The 紺碧 support row carries soundChange.
- **碧玉 support row.** Its senseFlags is empty. JMdict marks 1509390 with field=mineralogy, which is a field, not a misc flag, so this is consistent. The ledger limit calling it "specialist vocabulary" is apt.
- **03-retained.diff.** For 学, 明, 歯, 玉 and kanji/紺, the only changes are row links and Metadata entry IDs. kanji/紺's Metadata paragraph was joined onto one line with identical text.
- **words/紺.md.** The diff matches the 02 text.
- **17b.** It only moves the 紺碧 sound-change sentence from 碧's ヘキ row into the Meaning paragraph, and updates the matching ledger reason and limits line.
- **01-snapshot.** It lists all 14 paths with bindings, and the changed paths include the expected docs, strokes and manifest.

PER-PATH VERDICTS (correctness / scoped coverage)
| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/皓.md | CLEAN | CLEAN (unchanged since r1; re-read in full) |
| kanji/眸.md | CLEAN | CLEAN (unchanged since r1; re-read in full) |
| kanji/碧.md | CLEAN | CLEAN |
| kanji/碩.md | CLEAN | CLEAN (unchanged; re-read) |
| words/明眸皓歯.md | CLEAN | CLEAN |
| words/碧玉.md | CLEAN | CLEAN (N1 low: ジャスパー typing) |
| words/碩学.md | CLEAN | CLEAN |
| words/紺碧.md | CLEAN | CLEAN |
| kanji/学.md (change + direct interactions) | CLEAN | CLEAN |
| kanji/明.md | CLEAN | CLEAN |
| kanji/歯.md | CLEAN | CLEAN |
| kanji/玉.md | CLEAN | CLEAN |
| kanji/紺.md | CLEAN | CLEAN |
| words/紺.md | CLEAN | CLEAN |
| Ledger (docs/n1-sources/batch-222-progress.json + comparison-selection.json) | CLEAN | CLEAN |

FRESHLY VERIFIED BY ME
- **Kanjipedia 碧** (live fetch in this stage): sense ① is the beautiful blue stone, with the example 碧玉; sense ② is blue, green or blue-green, with the examples 碧空 and 紺碧. Readings: ヘキ, plus the kun readings あお and みどり. The 新字源 analysis says 石 plus 玉 (王 abbreviated), with the phonetic 白, ハク→ヘキ. This exactly supports kanji/碧.md's Meaning paragraph and its reading and source notes.
- **Kotobank 碧玉-129181** (live fetch in the delta stage): Daijisen and Nikkoku ①–③, plus Nipponica and Britannica. They support:
  - opaque quartz with iron-oxide impurities;
  - green, red and yellowish-brown colors;
  - 勾玉 use since ancient times, with kofun-period finds;
  - the older literary senses;
  - semi-precious ornamental stone.
- **Carried over from my r1 fresh checks:** KANJIDIC2 and Kanjipedia for 皓, 眸 and 碩, and the Kotobank sections for 明眸皓歯, 碩学 and 紺碧.

ACCEPTED AS RECORDED
- The JMdict packets in 05 and 04.
- Hashes, bindings and manifest in 01.
- The 20/20 live heading recheck in 23, including the Jitsū sections for 紺碧, 碩学 and 皓 and Nikkoku for 眸, which I did not re-fetch in this stage.
- 23-citation-declarations.
- The results in 08, gate-word_quiz and 20.

LIMITS
- I did not read the files outside the shared list: 06/07 family packets, 09, 10–16, 18, 19, 21, 22, or the renders.
- I did not read the issue 60 comment itself; I relied on the ledger's quotation of point 3.
- No Android or handset acceptance was performed.

Model: Claude Opus 5.5 (claude-opus-5.5).