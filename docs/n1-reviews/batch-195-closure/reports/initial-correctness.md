B195 N1 REVIEW (correctness + scoped coverage), reviewer model: Claude Sonnet 5.5

SNAPSHOT
Candidate ff8843d33e3d, base 409bf86e6db7, content 641c31271095e13a. Packet: b195-packet-ff8843d33e3d.

SCOPE (files read in full, one call at a time)
- snapshot, common-01..04 (24 new articles), reused-01..02, changed-01 (14 edited).
- Sources: frozen-01, primary-01, external-01, source-record-01.
- Quiz files: readingDispositions, supplementaryMappings, supportMappings, kanjiQuizAudit, wordQuizAudit, requiredReciprocalPairs, quizAudit, curatedProjection, accounting.
- stroke-evidence-01.

VERDICTS
- New kanji 迭 逐 逓 逝 遇 遍 遭 遮 遵 遷:
  - Correctness: OK. Strokes (8/10/10/10/12/12/14/14/15/15), radical 162, on/kun and meanings match frozen-01, stroke evidence and Kanjipedia.
  - Scoped coverage: OK, with finding F1.
- New words 境遇 変遷 左遷 待遇 普遍 更迭 逐一 逓減 逝去 遭遇 遭難 遮る 遮断 遵守:
  - Correctness: OK. Glosses, senses, transitivity, readings and priority tags match primary JMdict 1236000, 1511260, 1290940, 1410610 (senses 1 and 2), 1602820, 1279430, 1422480, 1436770, 1381360, 1402890, 1402900, 1323290, 1323320, 1342180.
  - Examples and translations read correct.
  - Scoped coverage: OK. Each has a supplementary mapping and a reciprocal pair. 逓減 is the documented no-tag exception.
- Edited kanji 一 会 去 境 変 守 左 待 断 普 更 減 難 and words/会う.md:
  - Correctness: OK. The changes are additive only (a word bullet plus a metadata line). 会 gets metadata only. 会う gets a sentence linking to 遭, supported by JMdict 1198180 (遭う ichi1/news2; 遇う rare).
  - Scoped coverage: OK. All 12 supplementary mappings and 28 reciprocal pairs are present.
- Quiz safety: no defect found.
  - Kanji and word exclusion lists are mutually consistent (更迭↔左遷, 遭遇 excludes 遭難/会う).
  - Distractors are visually similar and carry non-overlapping labels.
  - The 遭 あ.う → 会う mapping is explicit (newArticle false, sense 2) and the 遭/会 kanji exclusions are reciprocal, so no ambiguity was found.
  - curatedProjection kun lists are empty except 遭 あ.う and 遮 さえぎ.る, matching the cards' selected readings.

FINDINGS
F1 (Low; reading coverage; common-01..04 kanji 逐/遵/遇/迭 reading sections). Reading handling is uneven.
- Source-record readingSafetyAdditions lists extras: 逐 ジク/お.う; 遵 シュン/したが.う; 遇 グ/あ.う/もてな.す/たまたま; 迭 か.わる/たが.いに.
- 逐 omits ジク. 遵 omits シュン. 迭 kun appear only in a Notes bullet. 遇 mentions グ/もてなす/たまたま.
- quiz-readingDispositions has no rows for these extras.
- Impact: the quiz and reading gate may later flag these as undispositioned, and learners get inconsistent rarity guidance.
- Remedy: add one-line "rare/source-only" mentions or disposition rows.
- Confidence: medium.

F2 (Info; wording; 遭難 example). "got into distress" is stilted; prefer "got into trouble" or "was stranded". Optional.

F3 (Info; 逝 card). It calls 逝く "literary". I found no explicit register tag in the primary XML shown, only the 2856718 reference (families not read). Soften to "rare/elevated" or cite a source. Confidence: low-medium.

F4 (Info; 遭難). "Not for small everyday mishaps" is an editorial claim. It is plausible (Kanjipedia: life-threatening disaster), but JMdict also glosses "accident/mishap".

OPTIONAL
- Add the 遭 vs 遇 split note to the 会う card (already linked).

LIMITS
- Not read: families-01..11, comparison-01..35, pin-01, inventory.json, and the duplicate kanji-*/words-* files.
  - Entry 1000300 (遇う, あしらう), 1198200 and 2856718 were therefore not independently confirmed.
  - Comparison-article claims were not verified against their source articles.
- The dictionary evidence is a port ("complete pinned families projection", not fresh raw XML).
- No native-speaker judgment or live source access was used. No Git reads were made.
- Severity is proportionate: nothing blocks merge.