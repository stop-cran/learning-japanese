B213 linguistic correctness and scoped-coverage review. Snapshot e8ef61db9e5d027599904ebd242a1c5fa5e79aa9 (parent e6cb20c8…), content a98acda10f2e0e45. Read-only and independent. I made no writes, copies, posts or approvals, and hit no access denials. Model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
New articles:
- kanji/暉: CLEAN / CLEAN
- kanji/暢: CLEAN / CLEAN
- kanji/曙: CLEAN / CLEAN
- kanji/朋: CLEAN / CLEAN
- kanji/朔: CLEAN / CLEAN
- words/夕暉: CLEAN / CLEAN
- words/流暢: CLEAN / CLEAN
- words/曙: CLEAN / CLEAN
- words/朔望: CLEAN / CLEAN

Retained articles (judged on the changed passages and their direct interactions):
- kanji/友 (朋 link): CLEAN / CLEAN
- kanji/夕 (セキ row, 夕暉): CLEAN / CLEAN
- kanji/望 (朔望 row): CLEAN / CLEAN
- kanji/流 (流暢 row): CLEAN / CLEAN
- words/友 (朋 paragraph and typing_hint): CLEAN / CLEAN
- words/暁 (曙 paragraph): CLEAN / CLEAN

Actionable issues: none.

## Key evidence checked
- **KANJIDIC2** (pinned docs\n1-sources\kanjidic2-selected.xml):
  - 暉 is かが.やく (line 35697) and 暢 is のび.る (line 35890). Both articles correctly warn that the dot is not the kana ending.
  - Stroke counts are correct: 暉 13, 暢 14, 曙 17, 朋 8, 朔 10. The grade and radical data match.
- **Kanjipedia (Shin Jigen origins):**
  - 暉: 形声, 日 plus 軍 (sound). Meanings ひかり and かがやく. 夕暉 is listed under it.
  - 暢: 形声, 申 (のびる) plus 昜. Meaning ③ is よどみなく通る, with 流暢 as the example.
  - 曙: 形声, 日 plus 署. The old form has 18 strokes. Meaning: あけぼの. Example: 曙光.
  - 朋: 象形, a pair of strung shells, extended to "companion". Readings: とも, なかま.
  - 朔: 形声, 月 plus 屰. Meanings: ついたち, and 北 (朔風).
  - 朔望 (Kanjipedia): the two traditional dates and the corresponding lunar phases. [Editorial paraphrase of source evidence.]
  - Every origin and meaning claim in the articles matches these entries.
- **JMdict (05 and the family packets):**
  - 曙 1343530 is news1/nf05, meaning dawn, daybreak, beginning.
  - In 友/朋 1539980, 朋 is an untagged form. Its use is justified by the Analects passage.
  - 流暢 1552430 is ichi1, both adj-na and noun.
  - 夕暉 2112930 is せっき, tagged "rare term", meaning rays of the setting sun.
  - 朔望 2177930 has two senses: the 1st and 15th lunar days, and syzygy.
  - In 一日 2225040, 朔 and 朔日 are tagged rarely-used forms, which confirms the article's "rare" claim. 朔 2224850 is さく.
  - Other supporting entries check out: 朔風 1928050, 曙光 1828810, のんき/暢気 1600560, 伸びる 1358870, 輝く 1224020, 朋友 1517140, 友達 1540170, 夕日 1542750 and 朔望月 2177940.
  - ぺらぺら 1011580 and 爽やか 1399520 (sense 2: fluent, eloquent) support the comparison prose.
- **Kotobank 夕暉:** Daijisen gives the light sense under せっき; Nikkoku has both the Taiheiki evidence and a cross-reference for せきき. This supports the article. [Editorial paraphrase of source evidence.]
- **Kotobank 曙 (Daijisen):** the entry distinguishes early dawn from the figurative opening of a period and lists 暁 as a synonym. [Editorial paraphrase of source evidence.]
- **Sanseido kotowaza column:** 朋（とも）有り遠方より来る, from 論語 学而, means people who share the same studies or the same school. This supports both 朋 claims.
- **NAOJ:** the synodic month averages about 29.53 days. In the old calendar, the day containing 朔 was day 1 and day 15 was roughly the full moon, and the solar calendar is out of step with the phases. This supports the 朔 and 朔望 calendar statements.

## Optional ideas (non-blocking)
1. **words/夕暉:** optional: identify the Taiheiki context as a literary Chinese couplet. [Editorial paraphrase of source evidence.]
2. **words/流暢:** the line "speaks slowly but sentences come easily, 流暢 can still fit" is interpretive. It is consistent with よどみなく, so it's fine; you could soften it with a "can".
3. **words/曙 `typing_alternatives: [暁]`:** this meets content-format.md's near-synonym-collision rule (Daijisen lists 暁 as a synonym of 曙) and the article explains it. It is a design consideration only.
4. **words/朔望 title order:** the title leads with "new and full moon", but JMdict sense 1 is the calendar dates. Both senses are covered, so this is fine either way.
5. **kanji/曙:** the 都 look-alike note ("different right edge") is weak but true.
6. **kanji/朔:** it is tagged phonetic-compound but has no `phonetic:` field, because 屰 is not a card. The prose already names the sound side, so this is optional.
7. **kanji/友:** the diff dropped "literary" from the とも row, but the Notes still call bare とも literary. This is consistent, so no change is needed.

## Reads actually made
- **Packet:** 00-readme, 01-snapshot.json, 02-articles-01/02/03, 03-retained.diff, 04-declarations.json and 05-selected-families.xml, all read in full. Also a glob of the packet directory.
- **Pinned KANJIDIC2:** grep, plus a view of lines 35889–35896.
- **Family packets:** greps for 2225040, 2224850, 2225030, 1011580, 1224020, 1358870, 1399520, 1517140, 1540170, 1542750, 1600560, 1828810, 1928050 and 2177940.
- **Authoring contract:** grep for typing_alternatives under docs, and a read of docs\content-format.md lines 250–276. The grep listed lines from prior-batch review reports. I did not open those reports, and none touch B213.
- **Web:** kotobank 夕暉 and 曙; the Sanseido kotowaza44 column; Kanjipedia 暉, 暢, 曙, 朋, 朔 and 朔望; NAOJ topics2010.

Everything else I relied on is an observation carried over from these reads.

## Limits (not inspected)
- Render captures (11 and the render directory), the 08–16 gate/test files, and the stroke files (07).
- Kanjipedia kotoba pages for 暉く, 暢びる, 曙光 and 朔(ついたち).
- Kotobank 流暢 and 朋友, and weblio 暁.
- I did not open the writer's rationale or any prior or peer reports.