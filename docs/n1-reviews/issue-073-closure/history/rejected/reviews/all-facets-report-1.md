Issue #73 independent read-only review — 997ddde7f05d (搾る / 絞る)

SNAPSHOT
- Candidate 997ddde7f05d2de8765e5b4a00e6e5f1abfb4ce2: signature G (stop-cran), parent 0b071ffdd2aba7170dcf147d99d1d7ecdf17d482, contentVersion 3505e38255c740d2.
- All 15 packet files match the SHA-256 values in inventory.json (0 mismatches). All 4 renders match render-results.json.

SCOPE
- Files reviewed: words/搾る.md and words/絞る.md in full. kanji/搾.md and kanji/絞.md were used only as evidence.
- Facets: correctness, scoped coverage, comprehensibility, and consistency/quiz safety.
- Model: Auto mode. The concrete model is not verifiably exposed to me.

VERDICTS (same for both articles)
- Correctness: CLEAN.
- Scoped coverage: CLEAN.
- Comprehensibility: CLEAN. Glyph legibility on a device is UNVERIFIED.
- Consistency/quiz safety: CLEAN for Type direction. Finding F1 (Low, non-blocking) applies to EN→JP multiple choice.
- Acceptance: MET. In the actual after-run, the EN and RU Type prompts end with "· 扌" (搾る) and "· 糸" (絞る). Grades are unchanged (Exact, Wrong, KanaOnly). No strict semantic compartments are added, and the Japanese examples are unchanged.

FINDINGS

F1 — Low — quiz safety (side effect outside the Type acceptance)
- Where: 搾る.md:7 (tag 扌) and 絞る.md:8 (tag 糸). In WordQuizScreen.kt, line 119 is where the EnToJp question calls WordQuizPrompt with big=true, and lines 175-176 build the hint from the type plus the tags.
- Claim: the component tag also appears in EN→JP multiple-choice prompts. There the options are Japanese, and the pair is already mutually excluded, so the cue does not separate the two spellings. Instead, a learner can pick the only option that contains the component.
- Size estimate: from my static re-scoring of the 5,718 committed articles with the Words.kt score. It ignores stack filtering and title deduplication.
  - 搾る: the top tier has 40 candidates (score 7), and 8 of them have 手-radical kanji (払い戻す, 払い込む, 拒む, 指す, 挿す, 探る, 摂る, 摘む). About 50% of draws (C(32,3)/C(40,3)) would have no 扌 distractor.
  - 絞る: the top tier has 25 candidates (score 9), and 2 have 糸 (結う, 縛る). About 77% of draws would have no 糸 distractor.
- Impact: in those draws the item can be answered by matching the glyph, which may inflate EN→JP results for these two cards. No grading is wrong, and the option sets are unchanged (optionDigest144 is identical before and after).
- Remedy: an owner decision. Either accept and disclose this as a known trade-off, or open a follow-up Android change that shows component-cue tags only in Type direction. That change is outside this content task, and there is no content-only fix that keeps the tag mechanism.
- Confidence: high on the mechanism (read from the code); medium on the percentages (approximate).

No other findings.

EVIDENCE BEHIND THE CLEAN VERDICTS
- Correctness:
  - 搾 has 扌 on the left (the kanji card lists radical 手 as 扌, no. 64; Kanjipedia per the source record).
  - 絞 has 糸 on the left (the kanji card lists radical 糸, no. 120, at the left).
  - The added characters are U+624C and U+7CF8, which are regular CJK unified ideographs, not Kangxi radical compatibility characters. The tag and the cue use the same characters.
  - Each cue makes only a spelling claim. The lemon-overlap qualification is intact (搾る.md:28, 絞る.md:26) and matches the JMdict "esp." notes.
- Scoped coverage:
  - git diff --stat from base to candidate shows only manifest.json (contentVersion plus 2 hashes) and the two articles.
  - Each article gains one tag and one cue paragraph plus a blank line (搾る.md:24, 絞る.md:39, both under "How the kanji combine").
  - IDs, title, reading, jlpt, type, kanji, exclusions and all examples are unchanged.
- Actual native run vs. controls:
  - Actual run: correctHints went from 0 to 4. directedScoresChecked is 22,866 (= 4×5,717 − 2, so every directed pair involving either word). optionDigest144 is identical before and after.
  - The four hypothetical controls (published 0, one-sided 2, two-sided 4, swapped 0) are base-plus-injection runs, not the signed run. I treated them separately.
- Tag side effects:
  - git grep finds that these are the only CJK tags in words/, and no other word has 扌 or 糸, so scores are unaffected today.
  - WordStacks has only fixed stacks; onomatopoeia is the only tag-based stack, so no new stack appears.
- Renders: all four lesson captures show legible 扌 and 糸 with no clipping or overflow at widths 1280 and 390, and line wrapping looks natural. These are Edge lesson renders, not Compose or phone evidence.

OPTIONAL
- O1: on a phone, 扌 at bodyMedium size could be misread as 才 or オ. This is not verified on Compose or a device.
- O2: docs/content-format.md:176 and :188 call word tags free study metadata but do not say they appear in EN→JP and Type hints. A one-line note there would make future component-cue tags deliberate. This is out of scope for this task.
- O3 (pre-existing, not a regression): the RU UI shows untranslated "godan-verb · transitive · pressure", and the two articles tag their verb forms differently (godan-verb vs. verb + godan).

LIMITS
- I did not run a native replay, Compose or Android, or a device. Only the EN corpus was in scope.
- No native-speaker or exhaustive linguistic certification.
- I did no fresh web retrieval and relied on the supplied JMdict entry, kanji cards and source record.
- The F1 percentages are a static estimate, not an app run.
- Read coverage:
  - All 15 packet files completely, in single views, including the 14 listed files plus inventory.json.
  - All 4 PNG renders.
  - Raw sources: WordQuizScreen.kt lines 100-162 plus grep hits, Words.kt lines 95-135 plus grep hits, native-stdout.tsv in full, and codepoint checks on the after-inputs.
  - Read-only git commands on the repository (diff, grep, log, cat-file).
- I did not read the writer's scorecard or any other reviewer's findings.
- No consequential claim is left unresolved apart from the F1 owner decision.