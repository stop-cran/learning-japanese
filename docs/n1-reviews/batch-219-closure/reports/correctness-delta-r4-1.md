B219 confirmation of signed correction f744f8514800e43615198a60ba6d4e2976a204ba (contentVersion 7b711a15b095b92c; only parent 4705540a). Assigned facet: Japanese correctness, plus scoped coverage. I made every read serially, one tool call per response.

| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/燎.md | CLEAN | CLEAN |
| kanji/燦.md | CLEAN | CLEAN |
| kanji/爾.md | CLEAN | CLEAN |
| kanji/玖.md | CLEAN | CLEAN |
| words/燎原の火.md | CLEAN | CLEAN |
| words/燦然.md | CLEAN | CLEAN |
| words/爾来.md | CLEAN | CLEAN |
| words/九.md | CLEAN | CLEAN |
| kanji/九.md | CLEAN | CLEAN |
| kanji/原.md | CLEAN | CLEAN |
| kanji/来.md | CLEAN | CLEAN |
| kanji/火.md | CLEAN | CLEAN |
| kanji/然.md | CLEAN | CLEAN |
| words/以後.md | CLEAN | CLEAN |
| words/以降.md | CLEAN | CLEAN |

**New prose in 以後, 以降 and 爾来 (25-since-r3i.diff)**
The prose is accurate and suitably qualified. Accepting 爾来 is limited to the overlapping "since then / from then on" sense and works in one direction only.
- **以後:** The new prose describes 爾来 as a formal adverb used after an event already mentioned. It also notes that 以後 can look forward from the present, as in 以後、気をつけます, while 爾来 counts from an earlier event. This contrast is correct.
- **以降:** The new prose says 爾来 is close to それ以降, which is right. It notes that 以降 attaches directly to a time point, including a future one (来週以降の予定), while 爾来 stands alone as an adverb. This is also correct.
- **爾来:** The note limits the acceptance to the "since then" sense, states that the reverse does not hold, and says "This does not make the three words interchangeable." All three statements are accurate.
- **Dictionary support:** JMdict 1316910 (adverb; "since then", "after that") and the recorded Daijisen heading じ‐らい (副; 以来) support accepting 爾来 for the "from then on / since" prompts.
- **Regressions:** none.
  - The new 以後 and 以降 paragraphs leave the existing boundary-inclusion and examples text unchanged.
  - The links to 爾来 resolve, and both articles already exclude 爾来 from quizzes, consistent with its exclusion list in file 04.
  - The front matter adds only `typing_alternatives: [爾来]`.
  - The 25-since-r3i diff changes nothing else in the 15 paths; only the progress ledger and the manifest hashes move.
- **Accepted as recorded:** the grades in 23-reverse-type-context.json. The 以後 and 以降 prompts now grade 爾来 as Alternative. The 爾来 prompt still grades 以来, 以後 and 以降 as Wrong.

**Carried-forward findings**
- **F1** (伊 and 之 overlap with 爾 in reverse meaning quizzes): still resolved. 爾's exclusions and its note on 伊 and 之 are unchanged. My fresh Kanjipedia checks of 伊 and 之 from the previous run still apply.
- **F2** (sense numbers on the Dictionary lines): still resolved. All three word articles cite their entry as sense 1, and each entry in file 05 has only that one sense.
- **F3** (optional; 庭燎 can also be read テイリョウ): still optional and unchanged.
- **F4** (note; 玖's quizzed キュウ is allocated through words/九.md): unchanged.
- **Pull request #79:** no interaction with the 15 paths; file 24 is unchanged.

**New findings:** none.

**Optional, outside the 15 paths:** The 以来 Type prompt ("since; ever since", tagged time, suffix and continuity) still grades 爾来 as Wrong. I think that is defensible, because the suffix tag points to the attaching form. I am noting it only so the boundary is a conscious choice.

**Sources read**
- **Packet files, in full:** shared-read-list.json, 00, 01, 02-01, 02-02, 02-03, 03, 05, 17, 24, 25 and 23-reverse-type-context.json.
- **File 04:** read in three ranges (1–250, 251–500, and 501 to the end of the file).
- **Fresh checks this run:** none. My earlier fresh checks remain valid for the unchanged text: Kanjipedia for 伊, 之, 爾, 燎, 燦 and 玖; Kotobank (Daijisen and Nihon Kokugo Daijiten); Aozora 1746, 53221, 42548 and 492; recreation.or.jp; and the Bunri history page. I did not freshly re-fetch the kotobank pages for 以後 and 以降.

**Limits**
- Not reviewed: the renders, files 06–16 and 18–22, the family packets, the strokes, and the trial slices.
- No handset or font acceptance.
- I did not run the Type grades myself; I accepted them as recorded in file 23.