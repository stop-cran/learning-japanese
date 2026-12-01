## Snapshot
Revision 3460524449213393dde54edca395a526e0e5bd8f, confirming against the original snapshot 7ec982034f0d9b1e8add4c90f83921eb867cc336.

## Scope
Facet: correctness, plus scoped coverage. Files read, one at a time:
- `confirm-diff-1.txt`
- `confirm-source-evidence.json`
- `confirm-articles-1.txt`, `-2.txt` and `-3.txt`
- `primary-1.txt`, re-read only to check JMdict entry 1601280.

## Verdicts (correctness / scoped coverage)
- 戒: CLEAN / CLEAN.
- 戯: CLEAN / CLEAN.
- 曲: CLEAN / CLEAN.
- 本: CLEAN / CLEAN.
- 握: CLEAN / CLEAN.
- 養: CLEAN / CLEAN.
- 戯曲: CLEAN / CLEAN. The sense 7 citation rests on author-supplied evidence.
- 抹茶: CLEAN / CLEAN. The sense 3 citation rests on author-supplied evidence.
- 把 (the 把 card, unchanged): CLEAN / CLEAN. The Joyo page 124 row rests on author-supplied evidence.
- 披露: CLEAN / CLEAN.
- 暴露: CLEAN / CLEAN. It is deliberately scoped to disclosure.
- 扶養 and 把握: CLEAN / CLEAN. Only `quiz_exclusions` changed; I did not review quiz safety.
- Other original-sample articles: unchanged, so my original verdicts stand.

## Findings
- **F1 (戯曲, 曲 = "script") — resolved.**
  - Evidence: the 戯曲 article's "How the kanji combine" section now cites "sense 7 of the character entry" in Daijisen. The new 曲 card paragraph says the same.
  - Supplied evidence (`confirm-source-evidence.json`): sense 7 is 脚本, with 戯曲 as its example.
  - The Chinese-opera sense stays out of scope, as the 戯曲 "Distinctive meaning" section says.
- **F2 (把 card, Joyo 一把ワ/三把バ/十把パ) — resolved.** The card is unchanged. Supplied evidence shows these labels on physical Joyo page 124 and says they mark 把's reading within each expression. That matches the card's wording.
- **F3 (本 card, 山本) — resolved.**
  - 1755110 is removed from the "Common-word pairs" citation.
  - 山本 やまもと (surname) is cited separately to Jisho's names entry, classified "Place, Family or surname".
  - The Readings row is unchanged and now properly sourced. The scanner flag is a known, disclosed JMdict-only issue.
- No regressions found.

## Optional observations
- O1 (precept for 戒): resolved. 戒め now has "also a precept (a rule for conduct)", per supplied 1609250 sense 2. No example word was added, and none is needed.
- O6 (曲 card "two practical branches"): resolved. The new paragraph frames 戯曲 as a separate role.
- O7 (握 KANJIDIC2 date): resolved. The "2026-11-02 snapshot" is reattached to KANJIDIC2.
- O8 (披露 wording): resolved. "ひろう, with a long final vowel" is correct.
- 戯 ざれる: improved. "Old meaning 'be elegant or refined,' restricted to this reading" matches my earlier restriction check.
- 養: complete. 扶 is now in the constituent inventory, matching the Common words list.
- 抹: resolved. Sense 3 is named, with 抹茶 as its example.
- 暴露: the narrowing is accurate.
  - The "JMdict also lists the spelling 曝露" line is verified: entry 1601280 has an unrestricted second spelling 曝露.
  - Physical exposure is no longer claimed, and no physical-use rule is asserted.
  - The title still says "disclosure; exposure", which matches the JMdict glosses, so no defect.
- Still optional and unchanged, none of them defects:
  - the 露 Russia/あらわ mention (O2);
  - the self-defining second 抄本 example (O3);
  - 抑 そもそも and 披 ひら.く omitted (O4);
  - 開扉 being rare (O5).

## Limits
- The Daijisen sense numbers (曲 sense 7, 抹 sense 3) and the Joyo page 124 row are author-supplied. I did not fetch them myself; my original fetches were denied.
- The Jisho 山本 name entry is also author-supplied, and `confirm-metadata-scan.txt` was not read.
- The 戒め precept sense (1609250 sense 2) is accepted from the supplied evidence.
- The `quiz_exclusions` additions on 扶養 and 把握 are not assessed.
- This is not a native-speaker or device verification.
