B213 R3 linguistic correctness and scoped-coverage review: candidate a2432434a9ec28701dfc68d42aaeeb4090f4aedc, base e6cb20c8…, version 1189e6591a5728e9. Read-only and serial. I hit no access denials, made no writes or posts, and did not open any peer reports or writer rationale. Model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
New articles, each reviewed in full:
- kanji/暉: CLEAN / CLEAN
- kanji/暢: CLEAN / CLEAN
- kanji/曙: CLEAN / CLEAN
- kanji/朋: CLEAN / CLEAN
- kanji/朔: CLEAN / CLEAN
- words/夕暉: CLEAN / CLEAN
- words/流暢: CLEAN / CLEAN
- words/曙: CLEAN / CLEAN
- words/朋党: CLEAN / CLEAN (assessed from scratch)
- words/朔望: CLEAN / CLEAN

Retained articles (edits and direct interactions only):
- kanji/党 (new 朋党 row and JMdict 1517120 in its metadata): CLEAN / CLEAN
- kanji/友: CLEAN / CLEAN
- kanji/夕: CLEAN / CLEAN
- kanji/望: CLEAN / CLEAN
- kanji/流: CLEAN / CLEAN
- words/友: CLEAN / CLEAN
- words/暁: CLEAN / CLEAN

Actionable issues: none. I found no regressions from R2 to R3.

## words/朋党, assessed independently
- **JMdict 1517120** (from 05): 朋党 ほうとう, a noun meaning "faction; clique". It is untagged, so the choice needs an individual justification rather than a frequency claim. The sources below provide that justification.
- **Kanjipedia 0006361400:** heads 朋党 as ホウトウ; its sense involves alignment in beliefs or interests, its example concerns assembling the group, and it gives 徒党 as a synonym. [Editorial paraphrase of source evidence.]
- **Kotobank (Nikkoku Seisen) 朋党**:
  - Sense 1 is the general group or faction. Nikkoku cites the Taiheiki and Nakamura Mitsuo (1968–69); the latter illustrates forming factions with 結ぶ. [Editorial paraphrase of source evidence.]
  - Sense 2 concerns rival groupings of officials in imperial China. [Editorial paraphrase of source evidence.]
  - Sekai Daihyakka, Nipponica and Obunsha also cover the Chinese officials' factions.
- **What this means for the article:**
  - The meaning sentence, the imperial-China court sense, and the example 官僚たちは朋党を結んだ are well supported. 朋党を結ぶ is directly attested.
  - So are the "not two people becoming friends" contrast and the claim that the word is not limited to imperial courts (sense ① and the modern citation).
  - The reading split ほう＋とう, and the warning against ともとう, are correct.
  - The 派閥 (1471180), 派 and 政党 contrasts are accurate.
  - The typing hint 月二つで始まる二字 is accurate.
- **Interactions:**
  - The kanji/党 row correctly describes 党 as a shared-interest group, not necessarily a political party.
  - kanji/朋 now uses ホウ for practice via 朋党, and keeps とも as a recognition-only reading. This matches 04 (ホウ selected through 1517120; とも not selected, via words/友).
  - Kanjipedia's kun reading なかま is real (verified in R2), and the article correctly redirects the everyday word なかま to 仲間.
  - In the packet's type trials (08, 20), 朋党 and 派閥 share the title "faction; clique" and are graded Exact in both directions. Every other group word is graded Wrong. So same-title typing is not penalised.

## What changed in 17 (R2→R3), and how I checked it
- **words/夕暉:** the new 夕暉が山を照らす is explicitly a model, not a quotation. Nikkoku heads せっき but uses せきき in the Taiheiki evidence; Daijisen supports the sunlight sense. The reviewer found the new sentence natural and the R2 imprecision resolved. [Editorial paraphrase of source evidence.]
- **kanji/暉, 暢, 曙, 朔:** the long explanations inside the reading tables were moved into prose below each table. The content is unchanged and still correct:
  - the dot convention for 暉く and 暢びる;
  - 曙光 read しょ＋こう, used literally or figuratively;
  - 朔 as a rare spelling of ついたち (JMdict 2225040), with the 一日 ついたち/いちにち split.
- **kanji/朋:** practice moved from とも to ホウ, the 朋党 row and common-words entry were added, and the metadata now cites 朋党 1517120 instead of 朋友. All of this is supported as described above.
- **kanji/夕:** the せっ explanation moved into the intro, and the table row was shortened. Correct.
- **kanji/望, 流:** the inline links moved from the table into new common-words entries. The glosses "here 望 is the full moon" (Kanjipedia 朔望) and "the words, not water, flow" (Kanjipedia 暢 ③, よどみなく) are correct.
- **kanji/友:** a common-words line was added: 友 とも, "also the reading of 朋 in the Analects". It matches Sanseido's 朋（とも）有り遠方より来る.
- **kanji/党:** the 朋党 row and its metadata were added. Correct.

## Other new articles
These are unchanged since R2 and I re-read them in full:
- **words/流暢:** JMdict 1552430 (ichi1, adj-na and noun). The 流ちょう variant is accurate. The ぺらぺら and さわやか contrasts are supported by 1011580 and 1399520.
- **words/曙:** JMdict 1343530 (news1/nf05). Daijisen supports the timing relative to 朝ぼらけ, the figurative use and the synonym 暁. The reviewer found the Pillow Book wording and translation correct. [Editorial paraphrase of source evidence.]
- **words/朔望:** JMdict 2177930 senses 1 and 2. The ~29.5-day new-moon-to-new-moon cycle and the "day 15 is roughly the full moon" claim match the NAOJ page.

## Optional refinements (non-blocking)
1. **words/朋党 title:** it is identical to 派閥's ("faction; clique"). Grading tolerates this (Exact both ways). A register cue would help learners choose between them, for example "faction; clique (literary/historical)" or a `literary` tag. 朋党 sense ① overlaps 派閥 in meaning, so the distinction is register, not sense.
2. **words/朋党 派 sentence:** "its meaning in an expression about a school of painting need not involve a clique" reads awkwardly. A suggested rewrite: "in a name such as 印象派, 'Impressionist school,' 派 names a school, with no clique implied."
3. **words/暁:** it explains that the two words overlap, but not that 暁 is accepted on 曙's Type prompt. content-format.md says to "explain in both articles why the alternative is accepted". One clause would satisfy this.
4. **Carried over from R2, still optional:**
   - The "speaks slowly…" nuance in words/流暢 is interpretive.
   - The 朔望 title order puts the phases first, but JMdict sense 1 is the calendar dates.
   - The 都 distractor note in kanji/曙 is weak.
   - kanji/朔 has no `phonetic:` field.

The R2 夕暉 Taiheiki-context remark is now resolved.

## Reads actually made this round
- **Packet:** shared-read-list.json, then all nine listed files in full: 00, 01, 02-articles-01, 02-articles-02, 02-articles-03, 03, 04, 05 and 17.
- **Targeted greps:** 派閥 counts across the packet; the 派閥 lines in 08-type-installed.tsv and 20-isolated-support-trials.tsv; and 20 in full.
- **Worktree:** a grep of words/{派閥,派,政党,朋党} front matter. The worktree HEAD (4488c517…) is not the candidate, so I verified with `git show a2432434:words/派閥.md` and `git grep 朋党` at the candidate.
- **Web:** kotobank 朋党 and Kanjipedia kotoba 朋党.

Carried from R2 rather than re-read: the KANJIDIC2 lines, the Kanjipedia kanji pages, kotobank 夕暉 and 曙, Sanseido, NAOJ, and the family-packet JMdict entries.

## Limits
I did not inspect:
- the render captures (11) or any pixels;
- the 07 stroke files;
- the 09–16 results, apart from the two lines above;
- kotobank 朋友 and 流暢, or weblio 暁.

I did not check whether the MCQ selectors avoid offering 派閥 as a distractor for 朋党.