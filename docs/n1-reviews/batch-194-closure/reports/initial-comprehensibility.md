Snapshot: fdd0d793052827da02fd7face1c4ebc8f3436e81 (base e0a101ce5ee6b28988abd1379d2553f769f61f49, content version e1fdfc5ac58cad78)

Scope:
- Packet files read in full: snapshot.txt (1-6), common-01.txt (1-335), common-02.txt (1-370), common-03.txt (1-147), reused-01.txt (1-321), reused-02.txt (1-313), reused-03.txt (1-49), changed-01.txt (1-206), changed-02.txt (1-3).
- Reference file consulted: comparison-01.txt (1-200) to check baseline "source-only" convention.
- Rendered evidence inspected: b194-render-candidate/results.json (all 68 entries summarized), b194-scroll-candidate/results.json (all 21 records summarized), and 14 PNG captures:
  - b194-render-candidate: mobile-06.png (kanji/購.md), mobile-08.png (kanji/赴.md), mobile-09.png (kanji/距.md), desktop-09.png (kanji/距.md), mobile-10.png (kanji/践.md), mobile-13.png (kanji/軌.md), mobile-14.png (kanji/軸.md), mobile-15.png (kanji/轄.md), mobile-16.png (kanji/辱.md), mobile-17.png (kanji/迅.md), mobile-28.png (words/距離.md).
  - b194-scroll-candidate: mobile-02-right.png (kanji/入.md), mobile-07-right.png (kanji/赦.md), mobile-09-right.png (kanji/距.md), mobile-15-right.png (kanji/轄.md).
- Model: Gemini 4 Neon (gemini-4-neon).

Verdicts:
- kanji/距.md: comprehensibility NEEDS FIX; scoped coverage CLEAN
- Other 9 new kanji articles (kanji/購.md, kanji/赦.md, kanji/赴.md, kanji/践.md, kanji/軌.md, kanji/軸.md, kanji/轄.md, kanji/辱.md, kanji/迅.md): comprehensibility CLEAN; scoped coverage CLEAN
- All 11 new word articles (words/侮辱.md, words/実践.md, words/恩赦.md, words/管轄.md, words/購入.md, words/赴く.md, words/赴任.md, words/距離.md, words/車軸.md, words/軌道.md, words/迅速.md): comprehensibility CLEAN; scoped coverage CLEAN
- All 13 reused/edited articles (kanji/任.md, kanji/侮.md, kanji/入.md, kanji/実.md, kanji/恩.md, kanji/管.md, kanji/踏.md, kanji/車.md, kanji/速.md, kanji/道.md, kanji/離.md, words/踏む.md, words/隔てる.md — evaluated on B194 edits in full-article context): comprehensibility CLEAN; scoped coverage CLEAN
- Rendered mobile/desktop readability & table scrollability: CLEAN

Findings:
1. minor; comprehensibility; kanji/距.md `## Notes`, bullet 2 (common-01.txt:217); Claim and learner impact: The note says "Its rare spelling 距てる is a different verb from intransitive 距たる below." However, 距たる is not below Notes—only Metadata and Lexical recognition evidence follow. 距たる appears above in the Readings table (`へだ.たる` row). A beginner scanning downward for 距たる will not find it and may assume a section is missing. Remedy: Change "below" to "in the Readings table above" (and optionally repeat "(へだたる)" after 距たる). Evidence: common-01.txt:197-221; confirmed visually in b194-render-candidate/mobile-09.png and desktop-09.png. Confidence: high.

Optional:
- kanji/轄.md `## Readings`, `くさび` row (common-02.txt:32): "JMdict lists 轄 as a rare spelling in the 楔 family." A beginner may not know how to read or interpret 楔 ("wedge"); clarifying as "alongside the more common spelling 楔 (くさび, wedge)" would make the note self-contained.
- kanji/侮.md `## Readings`, `ブ` row (reused-01.txt:79): The pre-existing `侮辱 ぶじょく` entry in Readings remains unlinked even though Common words now links `[侮辱](../words/侮辱.md)`; linking it in Readings would be a small consistency improvement.

Limits:
- Did not read primary-01, families-01..04, frozen-01, external-01, quiz-readingDispositions-01, quiz-supportMappings-01, quiz-supplementaryMappings-01, or comparison-02..N (not needed for comprehensibility/scoped coverage; quiz-safety and dictionary accuracy are outside this facet).
- Did not inspect the remaining 57 PNGs in b194-render-candidate or 17 PNGs in b194-scroll-candidate (all 68 render entries and 21 scroll records were verified via results.json, plus 14 visual captures covering every new kanji card, table-heavy cards, and a sample word card).
- Did not verify live link resolution on GitHub or Android native rendering (render evidence is GitHub Markdown API + local responsive CSS in headless Edge).