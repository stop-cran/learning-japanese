Snapshot: fa197b9370bb546a22e550997e9005304c63e038 (base b92566a40be1f223926e4826bd22bdc2ac0b3c2a; contentVersion 8d4d521d814c8152; manifest SHA256 d0ef2bf9b9fe9a2284ddadd912adfa82bd36dae2b5ddfe07dae41211b4ce224b). Read-only blind review; no uncommitted edits.

Scope:
- Reviewer model (exposed execution/response model): Gemini 4 Neon (gemini-4-neon).
- Assigned facets: COMPREHENSIBILITY (primary) and SCOPED COVERAGE (assessed separately). CORRECTNESS and CONSISTENCY/QUIZ SAFETY are unassigned and not reviewed (one concrete visual/correctness dependency is flagged on kanji/巴.md:44).
- Fresh text reads (all read in place, serially, complete extents unless noted):
  - Common packet (`b208-packet-v2-fa197b9370bb`): `snapshot.txt`, `inventory.json` (lines 1-250 + full directory listing), `comprehension-agent-01.txt`, `rubric-01.txt`, `format-01.txt`, `n1-contract-01.txt`, `common-01.txt` (6 new kanji full bodies: 巴, 巽, 庄, 弘, 彦, 彬), `common-02.txt` (6 new word full bodies: 俊彦, 巴, 巽位, 広報, 庄屋, 文質彬彬), `reused-01.txt` (7 retained kanji full bodies: 位, 俊, 報, 屋, 広, 文, 質), `changed-01.txt` (7 retained deltas), `primary-01.txt` (6 primary JMdict XML families), `frozen-01.txt` (6 KANJIDIC2 frozen records), `source-publisherObservations-01.txt` (carried author observations, not fresh external retrieval), `scope-readingDispositions-01.txt`, and `comparison-02.txt` (targeted grep lines 138-173 for `kanji/包.md`).
  - Mechanical packet (`b208-mechanical-v2-fa197b9370bb`): `inventory.json` (full), `render-locations-01.txt` (full).
- Fresh pixel inspections (25 of 51 supplied captures; all inspected serially, no clipped/unreachable table cells observed):
  - 6/6 new kanji mobile full captures: `b208-author-v3-render\mobile-04.png` (巴), `mobile-05.png` (巽), `mobile-07.png` (庄), `mobile-08.png` (弘), `mobile-09.png` (彦), `mobile-10.png` (彬).
  - 6/6 new word mobile full captures: `b208-author-v3-render\mobile-13.png` (俊彦), `mobile-14.png` (巴), `b208-author-v4-render\mobile-15.png` (巽位), `b208-author-v3-render\mobile-16.png` (広報), `mobile-17.png` (庄屋), `mobile-18.png` (文質彬彬).
  - 13/13 mobile table-right-edge captures: `b208-author-v3-render\mobile-00-table-00.png` (位), `mobile-01-table-00.png` (俊), `b208-author-v4-render\mobile-02-table-00.png` (報), `b208-author-v3-render\mobile-03-table-00.png` (屋), `mobile-04-table-00.png` (巴), `mobile-05-table-00.png` (巽), `mobile-06-table-00.png` (広), `mobile-07-table-00.png` (庄), `mobile-08-table-00.png` (弘), `mobile-09-table-00.png` (彦), `mobile-10-table-00.png` (彬), `mobile-11-table-00.png` (文), `mobile-12-table-00.png` (質).
- Omitted captures (26 of 51): all 19 desktop full captures (`desktop-00..18.png`) and the 7 retained kanji mobile full captures (`v3/mobile-00,01,03,06,11,12.png`, `v4/mobile-02.png`).
- Failed/truncated reads or permission denials: none. (Earlier viewed images rotated out of the 10-image rolling context window only after being inspected on their respective turns.)

Verdicts (Correctness and Consistency/Quiz Safety are UNASSIGNED):
- `kanji/巴.md`: COMPREHENSIBILITY = NEEDS FIX; SCOPED COVERAGE = CLEAN
- `kanji/巽.md`: COMPREHENSIBILITY = NEEDS FIX; SCOPED COVERAGE = CLEAN
- `kanji/庄.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/弘.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/彦.md`: COMPREHENSIBILITY = NEEDS FIX; SCOPED COVERAGE = CLEAN
- `kanji/彬.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/巴.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/巽位.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/庄屋.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/広報.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/俊彦.md`: COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `words/文質彬彬.md`: COMPREHENSIBILITY = NEEDS FIX; SCOPED COVERAGE = CLEAN
- `kanji/位.md` (retained delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/俊.md` (retained delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/報.md` (retained delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/屋.md` (retained delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/広.md` (retained delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/文.md` (retained delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN
- `kanji/質.md` (retained delta): COMPREHENSIBILITY = CLEAN; SCOPED COVERAGE = CLEAN

Findings:

1. **Medium | COMPREHENSIBILITY (with correctness/consistency dependency) | `kanji/巴.md:44`**
   - Exact claim: "and [包](包.md), whose inside is 己 rather than 巴."
   - Learning impact: In the standard Japanese glyph rendered on the card (`mobile-04.png`) and in `kanji/包.md:22` ("the 巳-like inner block"), the interior of 包 has a closed top loop (巳), not the open 己 shape shown right beside it. Telling the learner that 包's inside is 己 contradicts what they see on screen and undermines the look-alike comparison against 巴 and 起.
   - Remedy: Describe 包's interior accurately as a closed 巳-like shape (distinct from both 巴 and 己), keeping 己 for [起](起.md) (`己` beside `走`).
   - Evidence: Fresh text read of `common-01.txt` (`kanji/巴.md:44`), fresh pixel inspection of `b208-author-v3-render\mobile-04.png`, and fresh grep read of `comparison-02.txt` lines 138-173 (`kanji/包.md:22`).
   - Confidence: High.

2. **Minor | COMPREHENSIBILITY | `kanji/巽.md:46`**
   - Exact claim: "The wind-trigram and yielding senses explain why [風](風.md), [譲](譲.md), [恭](恭.md) and [敬](敬.md) are not safe meaning contrasts."
   - Learning impact: "not safe meaning contrasts" is internal quiz-distractor jargon rather than a standalone learner explanation, and none of the four linked kanji (風, 譲, 恭, 敬) is given an English gloss in the sentence. A learner reading on a phone is not authoring a multiple-choice quiz and may not understand what "not safe meaning contrasts" means.
   - Remedy: Rephrase in plain learner-facing language with brief glosses (as `kanji/彬.md` does for 雅/淑/和), e.g., note that 巽's wind-trigram and yielding/reverent senses overlap with [風](風.md) (wind), [譲](譲.md) (yield), [恭](恭.md) (reverent), and [敬](敬.md) (respect), without making these characters interchangeable in words.
   - Evidence: Fresh text read of `common-01.txt` (`kanji/巽.md:46`) and `comprehension-agent-01.txt` clarity criteria.
   - Confidence: High.

3. **Minor | COMPREHENSIBILITY | `kanji/彦.md:37` and `words/文質彬彬.md:38`**
   - Exact claims: `kanji/彦.md:37`: "Nikkoku also records やまひこ." / `words/文質彬彬.md:38`: "while Nikkoku attests it in a historical quotation."
   - Learning impact: "Nikkoku" is Japanese lexicographical shorthand that is never defined or expanded anywhere in either article. Even the bottom citations write "Seisenban Nihon Kokugo Daijiten" without connecting it to "Nikkoku", leaving an English-speaking learner unable to tell what "Nikkoku" refers to.
   - Remedy: Replace "Nikkoku" with a learner-friendly reference matching the citation line (e.g., "Nihon Kokugo Daijiten" or "the dictionary Nihon Kokugo Daijiten").
   - Evidence: Fresh text reads of `common-01.txt` (`kanji/彦.md:37, 49`) and `common-02.txt` (`words/文質彬彬.md:38, 42`).
   - Confidence: High.

Optional (nonblocking polish):
- `kanji/彦.md:28`: Add a reading/romanization for `字通` (e.g., *Jitsū*) alongside `Shinjigen` so English learners can read the dictionary name.
- `words/文質彬彬.md:18`: "the dictionary's headword mark is expanded here" is slightly meta-editorial and could be simplified while keeping the fragment clearly labeled.
- `kanji/位.md:39`, `kanji/俊.md:34`, `kanji/文.md:41`, `kanji/質.md:45`: Repeating the short register label (`traditional terminology`, `rare`, `literary`) already present in `## Readings` on the new `## Common words` bullet would make the bullet self-contained at a glance (matching `kanji/屋.md`'s "historical village headman").
- `kanji/弘.md:35` and `words/文質彬彬.md:38`: "search form" / "database flag" could be phrased slightly more plainly (e.g., "lookup-only spelling"), though understandable in context.

Limits:
- Correctness and consistency/quiz safety were unassigned and not reviewed as whole facets.
- Publisher observations in `source-publisherObservations-01.txt` are carried author evidence, not fresh external web retrievals by this reviewer.
- Desktop full captures (19) and retained-kanji mobile full captures (7) were omitted; pixel inspection covered all 12 new-article mobile full captures and all 13 mobile table-right-edge captures.
- Supplied captures are 390x844 GitHub Markdown/local-CSS browser renders, not Android reader, physical-phone font, or accessibility tests.
- Retained kanji verdicts apply only to the changed passages in `changed-01.txt` and their immediate interactions, not certification of unchanged pre-existing teaching.