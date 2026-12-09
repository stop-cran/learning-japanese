B222 delta re-review (correctness + scoped coverage). Candidate a123edea489cca5eab052c24509e7952289e4a9b, parent 6b216f6467b5a6922f0a040dabd8bd0c36be4ef2. I made no edits and opened no other reports. Tool calls ran one at a time; none were denied.

OVERALL: correctness CLEAN on every reviewed path. There is no blocking or medium finding, one new low finding (N1) and one optional note.

RECONCILIATION
- F1 is RESOLVED. The ledger now declares Kotobank 明眸皓歯 › 四字熟語を知る辞典 (17-since-initial-review.diff, about lines 1006–1018). The declared terms include 杜甫, 江頭に哀しむ, 楊貴妃が亡くなった後 and 明眸皓歯 今いずくにかある. 23-heading-live-recheck lists it as "live ok". I verified this section's content myself in the r1 review, and it supports the article's "after her death" wording.
- O1 is RESOLVED. 碩学 example 2 now reads "Great scholars". That matches JMdict 1383720 (great scholar) and the Daijisen and Nikkoku senses.
- F2 stays resolved and has improved. 紺 and 紺碧 are now reciprocal typing_alternatives, and their meaning-quiz exclusion stays. 08-type-installed shows 紺碧→紺 and 紺→紺碧 both graded Alternative, while 青, 真っ青, 藍, 碧 and 碧空 are still Wrong.
- O2–O4 are unchanged and remain optional.

NEW FINDING
- N1 (low) — words/碧玉.md, frontmatter (lines 2–9 of the article in 02-articles-02.txt, i.e. file lines 3–10) and the Synonyms line (article line 26).
  - What happens: 08-type-installed shows that typing ジャスパー for 碧玉's "jasper" Type prompt is graded Wrong. The pool has no ジャスパー entry.
  - Why it matters: the article itself presents ジャスパー as the loanword for the same stone, and JMdict 2845940 confirms it. A learner who gives a correct Japanese word would be marked wrong. This is the same problem the r2 fix solved for 紺 and 紺碧.
  - Remedy, either:
    - add typing_alternatives: [ジャスパー], if the schema accepts a form that has no article; or
    - add one sentence saying that the Type prompt expects 碧玉 and that ジャスパー is the loanword.
  - Confidence: high that ジャスパー is graded Wrong. Medium on the impact, because I did not check whether the installed prompt shows the kango type cue that would rule out a loanword.

OPTIONAL
- 碧玉's meaning quiz always draws 紺碧 as an option (score 6, above the last slot). "deep blue; azure" and "jasper" do not overlap, so no fix is needed. The shared 碧 kanji only gives a slight visual hint.

PER-PATH VERDICTS (correctness / scoped coverage)
| Path | Correctness | Scoped coverage |
|---|---|---|
| words/碧玉.md | CLEAN | CLEAN (N1 low, typing for the loanword) |
| kanji/玉.md (changed ギョク row + Metadata entry 1509390) | CLEAN | CLEAN |
| kanji/碧.md (ヘキ row now 碧玉/碧空; ペキ sentence moved to Meaning; Common words link) | CLEAN | CLEAN |
| words/紺碧.md (typing_alternatives [紺]; ペキ explanation; Synonyms paragraph) | CLEAN | CLEAN |
| words/紺.md (typing_alternatives [紺碧]; Synonyms paragraph) | CLEAN | CLEAN |
| words/碩学.md (example 2) | CLEAN | CLEAN |
| words/明眸皓歯.md (unchanged text; declaration gap closed) | CLEAN | CLEAN |
| docs/n1-sources/batch-222-progress.json + batch-222-comparison-selection.json (ledger) | CLEAN | CLEAN |

Points checked within these paths:
- ヘキ→ペキ after ン is correctly described as a sound change, not a reading. 紺碧 is off the ヘキ row, as point 3 requires, and 碧玉 supplies ヘキ exactly.
- へき + ぎょく is correctly described as unchanged.
- The ledger moves 紺碧 into a soundChange mapping and adds the 碧/玉 reciprocal pairs for 碧玉.
- The ledger adds 5 comparison families with checked tuples, raising uniquePairCount from 38 to 45. Its limits text is accurate.

FRESHLY VERIFIED (by me)
- Kotobank 碧玉 (raw HTML, live):
  - Daijisen: opaque, colored massive quartz with impurities such as iron oxide; green, red, yellow-brown; used for 勾玉 and 管玉 since ancient times; ジャスパー.
  - Nikkoku: ① green or blue jewel, ② figurative blue of sky or water (early citations from Kanbun texts c. 900 and 1060), ③ mineral, with the attractive pieces used as semi-precious ornamental stone.
  - Britannica and Nipponica on the same page support excavated kofun-period jasper magatama and red Sado jasper.
  - The article's Meaning paragraph and both examples and translations are faithful paraphrases. "Older literary senses" fits ① and ②. The Distinctive-meaning claim that the name covers red and yellow-brown stones is supported.
- JMdict 1509390 (05-selected-families.xml): 碧玉 へきぎょく, noun, field mineralogy, gloss jasper, no priority tags. This matches the article and the ledger.
- r1 fresh checks still apply to unchanged content: the KANJIDIC2 readings, Kanjipedia 碧, Daijisen 紺碧の空 (which supports the 紺 and 紺碧 Synonyms sentences), and the 明眸皓歯 sections.

ACCEPTED AS RECORDED
- 00-readme.
- 17-since-initial-review.diff, read in full (1–649).
- 02-articles-02.txt lines 1–36 (碧玉, identical to the diff).
- 23-heading-live-recheck (20/20 headings live ok); I did not re-fetch the 字通 sections for 紺碧, 碩学 and 皓 or the Nikkoku section for 眸.
- gate-word_quiz: the 碧玉 section and its reverse pairs, including 碧玉 against the reading quiz for 玉 (たま), which is unambiguous.
- 08-type-installed.tsv, in full.
- 20-current-words hits: 0 failures for 紺碧 and 碧玉.

LIMITS
- I did not read 17b separately, because its change is contained in the r1→r3 diff. I also did not read the 23-citation-declarations.json file itself, the other 02 slices beyond the diff, 09/18 preselection, renders, links/strokes/validator/tests, or the issue comment.
- I did not run Android or handset checks.

Model: Claude Opus 5.5 (claude-opus-5.5).