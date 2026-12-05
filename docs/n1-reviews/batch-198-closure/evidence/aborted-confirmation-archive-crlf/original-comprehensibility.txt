Snapshot: 181eda62b441b4be3b8df5c191a7a81acfed2cc5 (signed local UNPUBLISHED); base 3011533ca283f8ee0205272ed98da8b37610b61b; contentVersion 73bb8acb2faaeaa9.

Scope:
- Assigned facets only: Comprehensibility (for an English-speaking learner) and Scoped coverage (assessed separately). Linguistic correctness, quiz safety, and consistency/manifest integration were NOT reviewed.
- Text extents reviewed (complete, from immutable packet b198-packet-181eda62b441):
  - Guidance/metadata: snapshot.txt, rubric-01.txt, format-01.txt, content-contract-01.txt, b198-mechanical-181eda62b441\render-evidence-01.txt, b198-render-author-round-1\results.json (lines 1-120).
  - All 23 new articles (common-01.txt through common-04.txt; plus kanji-鍛.md and kanji-鎌.md for exact line numbers): kanji/鍛.md, kanji/鎌.md, kanji/鎮.md, kanji/閑.md, kanji/閣.md, kanji/閥.md, kanji/閲.md, kanji/闘.md, kanji/阻.md, kanji/陛.md; words/内閣.md, words/派閥.md, words/鍛える.md, words/鍛錬.md, words/鎌.md, words/鎮める.md, words/鎮圧.md, words/閑散.md, words/閲覧.md, words/闘争.md, words/阻む.md, words/阻止.md, words/陛下.md.
  - All 14 reused articles (reused-01.txt through reused-03.txt) and their actual B198 diffs (changed-01.txt, changed-02.txt): kanji/下.md, kanji/争.md, kanji/内.md, kanji/圧.md, kanji/戦.md, kanji/散.md, kanji/止.md, kanji/派.md, kanji/覧.md, kanji/錬.md, kanji/静.md; words/戦い.md, words/戦う.md, words/静まる.md.
- Rendered images inspected (73 full-resolution PNGs, all viewed serially one tool call per turn):
  - All 23 new articles at both desktop (1280x900) and mobile (390x844) widths (46 images, from b198-render-author-round-1): desktop-10.png..desktop-19.png, mobile-10.png..mobile-19.png, desktop-21.png, mobile-21.png, desktop-24.png..desktop-35.png, mobile-24.png..mobile-35.png.
  - All 3 reused word articles with prose/alternate-spelling edits at both widths (6 images, from b198-render-author-round-1): desktop-22.png, mobile-22.png, desktop-23.png, mobile-23.png, desktop-36.png, mobile-36.png.
  - All 21 right-edge reading-table witnesses (21 images, from b198-scroll-author-round-1): mobile-00-right.png..mobile-20-right.png.
  - Missing/not inspected images: full-page desktop/mobile PNGs for the 11 reused kanji (00..09, 20) whose edits were limited to Common words bullet/link additions and Metadata lines (their 11 right-edge table witnesses mobile-00-right.png..mobile-09-right.png and mobile-20-right.png were inspected); contact sheets desktop-contact-1..5.png and mobile-contact-1..5.png were not relied upon.
- Reviewer / model actually observable: Third independent blind reviewer; runtime self-identification in prompt metadata is Gemini 4 Neon (model ID: gemini-4-neon). Authoritative response-model and tool-seriality verification rests with the coordinating writer's audit.

Verdicts:
- Overall Comprehensibility: NEEDS FIX (2 minor defects: kanji/鍛.md, kanji/鎌.md)
- Overall Scoped coverage: CLEAN
- Per-article verdicts (Comprehensibility | Scoped coverage):
  - kanji/鍛.md: NEEDS FIX | CLEAN
  - kanji/鎌.md: NEEDS FIX | CLEAN
  - kanji/鎮.md: CLEAN | CLEAN
  - kanji/閑.md: CLEAN | CLEAN
  - kanji/閣.md: CLEAN | CLEAN
  - kanji/閥.md: CLEAN | CLEAN
  - kanji/閲.md: CLEAN | CLEAN
  - kanji/闘.md: CLEAN | CLEAN
  - kanji/阻.md: CLEAN | CLEAN
  - kanji/陛.md: CLEAN | CLEAN
  - words/内閣.md: CLEAN | CLEAN
  - words/派閥.md: CLEAN | CLEAN
  - words/鍛える.md: CLEAN | CLEAN
  - words/鍛錬.md: CLEAN | CLEAN
  - words/鎌.md: CLEAN | CLEAN
  - words/鎮める.md: CLEAN | CLEAN
  - words/鎮圧.md: CLEAN | CLEAN
  - words/閑散.md: CLEAN | CLEAN
  - words/閲覧.md: CLEAN | CLEAN
  - words/闘争.md: CLEAN | CLEAN
  - words/阻む.md: CLEAN | CLEAN
  - words/阻止.md: CLEAN | CLEAN
  - words/陛下.md: CLEAN | CLEAN
  - Reused kanji (下, 争, 内, 圧, 戦, 散, 止, 派, 覧, 錬, 静 — B198 changes only): CLEAN | CLEAN
  - Reused words (戦い, 戦う, 静まる — B198 changes only): CLEAN | CLEAN
(CLEAN means no actionable defect established within the inspected bounded scope, not exhaustive correctness.)

Findings:
1. Severity: Minor
   Facet: Comprehensibility
   File:lines: kanji/鍛.md:28
   Claim and impact: The mnemonic reads "Picture metal beside 金 being worked again and again, like an ability improved through repeated practice." Line 26 immediately above defines 金 as "metal" (on the left) and 段 as the right-hand component. Telling the learner to picture "metal beside 金" is self-contradictory/garbled ("metal beside metal") and obscures the right-hand 段 component that the mnemonic is meant to help recognize.
   Remedy: Revise line 28 so 金 is the metal and 段 is the element beside it (e.g., "Picture the metal radical 金 with 段 beside it being worked again and again, like an ability improved through repeated practice.").
   Evidence: kanji/鍛.md lines 26-28 in common-01.txt / kanji-鍛.md; also visually verified in desktop-10.png and mobile-10.png.
   Confidence: High

2. Severity: Minor
   Facet: Comprehensibility
   File:lines: kanji/鎌.md:24
   Claim and impact: Line 24 states "Learn its idiomatic use in かまをかける separately from the farming tool." without giving an English gloss for かまをかける anywhere on the kanji card (its meaning, "asking a leading question to draw information out of someone," appears only in words/鎌.md). For an English-speaking learner reading kanji/鎌.md standalone, かまをかける is an unexplained Japanese idiom.
   Remedy: Add a concise inline gloss on kanji/鎌.md:24, e.g., "Learn its idiomatic use in かまをかける (“ask a leading question”) separately from the farming tool."
   Evidence: kanji/鎌.md line 24 in common-01.txt / kanji-鎌.md vs words/鎌.md in common-03.txt; rubric-01.txt ("standalone English explanations, Japanese examples with English translations"); visually verified in desktop-11.png and mobile-11.png.
   Confidence: High

Visual readability and alternate-spelling inspection notes:
- All 23 new articles render cleanly at both desktop (1280x900) and mobile (390x844) widths with legible typography, intact headings/lists/links, and no clipped text or broken glyphs (including rare components such as 眞, 兌, 鬥, 斲, 坒).
- All 21 right-edge reading-table captures (mobile-00-right.png..mobile-20-right.png) show aligned columns and reachable right-edge Typical words cells in the local preview.
- Linked alternate-spelling targets (words/静まる.md for 鎮まる, words/戦う.md for 闘う, words/戦い.md for 闘い) all clearly explain the alternate kanji spelling, shared reading, and kanji-vs-okurigana boundary in their How the kanji combine sections.

Optional (nonblocking):
- In the three updated reused word articles (words/戦い.md:25, words/戦う.md:24, words/静まる.md:28), the alternate-spelling link wraps the entire word ([闘い](../kanji/闘.md), [闘う](../kanji/闘.md), [鎮まる](../kanji/鎮.md)) while pointing to the single-character kanji card, whereas the primary kanji link in the same paragraph wraps only the kanji ([戦](../kanji/戦.md), [静](../kanji/静.md)). Wrapping only the kanji ([闘](../kanji/闘.md)い, [闘](../kanji/闘.md)う, [鎮](../kanji/鎮.md)まる) would make link targets more predictable.
- In words/静まる.md (desktop-36.png, mobile-36.png), pre-existing hard line breaks inside paragraphs render as awkward mid-sentence line breaks under GitHub GFM mode; this is pre-existing rather than introduced by B198's single-line edit.
- Cosmetic punctuation: the Typical words cell for しず.まる in kanji/鎮.md and たたか.う in kanji/闘.md ends without a trailing period ("remains kana"), unlike the neighboring prose cells.

Limits:
- Unassigned facets (linguistic/dictionary correctness, etymology accuracy, quiz safety/distractors/exclusions, and repository consistency/manifest checks) were not reviewed and are NOT certified.
- Raw legacy lint remains red (42 errors / 40 warnings) and is not relabeled as passing.
- Rendered captures are supplied GitHub Markdown API (mode=gfm) + local responsive CSS renders in Playwright headless Microsoft Edge (desktop 1280x900, mobile 390x844); they demonstrate visual readability and horizontal table reachability in the local browser preview only, NOT native Android app rendering, physical phone layout, or touch discoverability.
- Full-page desktop/mobile PNGs for the 11 reused kanji (00..09, 20) were not individually viewed because their B198 changes were limited to Common words bullet/link additions and Metadata lines (all 11 of their right-edge table captures mobile-00-right.png..mobile-09-right.png and mobile-20-right.png were inspected).
- All packet evidence was supplied rather than independently retrieved from external dictionaries.