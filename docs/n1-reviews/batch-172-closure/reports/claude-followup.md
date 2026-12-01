**Snapshot:** B172 revision bafbe30366e0e3dea36b2098f793faa47d9f8a31, checked against my original snapshot 9512eb31aed1494a89c98b225f82e0ad069befb7. Read-only. I am Claude Sonnet 5.5 (model ID: claude-sonnet-5.5).

**Scope:** I reviewed the five changed cards for correctness and scoped coverage, and checked for regressions.
- I read `confirm-diff-1.txt`, `confirm-articles-1.txt` (the only confirm-articles file present) and `confirm-source-evidence.json`.
- The full cards match the diff. All other articles and quiz metadata are treated as unchanged, as you stated.
- Comprehensibility, consistency and quiz safety are not reviewed.
- I did not open the other `confirm-*` files or the `*-followup-task` files.

**Verdicts** (correctness / scoped coverage)

| Card | Correctness | Coverage | Basis |
|---|---|---|---|
| kanji 拘 | CLEAN | CLEAN | The Notes now separate two words. こだわる (1004480): "be particular about; insist on", or negatively "be obsessive about", usually kana. かかわる (1589880): senses 1–3 are unrestricted and sense 4 requires 拘る. It makes no frequency claim about which reading is usual. |
| kanji 拙 | CLEAN | CLEAN | The humble-use aside is removed. The remaining text is accurate, and nothing else on the card depended on it. |
| kanji 拳 | CLEAN | CLEAN | The new shape cues are consistent with the evidence file. The glosses match the earlier quiz labels. |
| kanji 拷 | CLEAN | CLEAN | The sentence I flagged is removed. The ゴウ claim and the recognition-only コウ and うつ remain accurate. |
| kanji 据 | CLEAN | CLEAN | Only the quiz-meta sentence is removed. The キョ and す.わる rows still say "source-only … not selected for questions", so source boundaries hold. |

**Checks on the revised 拘 passage**
- The two-word split and the negative sense match 1004480, where senses 1–2 are usually kana and the dated sense 3 is correctly left out.
- "First three senses … including involvement" matches the evidence file's statement that senses 1–3 carry no spelling restriction.
- The unchanged Readings row still gives the sense-4 gloss for かか.わる. It does not conflict with the Notes.
- "Neither native reading replaces コウ in 拘束" refers to the two words just described. It does not claim those are the card's only kun readings.

**Findings:** None. No new error or regression was found in the revised passages.

**Reconciliation of my original items**
- Optional 1 (こだわる omitted the negative sense): **resolved**.
- Optional 5 (拷 "therefore" sentence): **resolved**.
- Optional 2 (にもかかわらず / 拘わらず not covered): **optional, unchanged**. It was not added, and I could not verify it because web fetches were denied.
- Optional 3 (拠 よりどころ; 拠る sense 1 also lists 拠る): **optional, unchanged**.
- Optional 4 (拳骨 "knuckles" in example 2): **optional, unchanged**.
- Optional 6 (拒む invented fence example): **optional, unchanged**.
- Optional 7 (据える 腰を据える idioms): **optional, unchanged**.
- Optional 8 (拒 ふせ.ぐ): **optional, unchanged**.
- None of the optional items is a defect, and none is a prerequisite for the articles' stated scope.

**Limits**
- The glyph-structure cues for 挙, 奉 and 奏 rest on the author's evidence-file observation. They agree with my knowledge of the standard Japanese forms, but I did not check them against a rendered font.
- I did not check that kanji/挙.md, 奉.md, 奏.md and 天.md exist, or that their mnemonics are consistent with the new cues.
- I did not re-read the sense-1 gloss of 1589880 this round. "Including involvement" rests on the evidence file and the existing 関わる article.
- Evidence is the packet only. I made no fresh dictionary fetches.
- There was no native-speaker, device or rendering verification.
