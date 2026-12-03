Snapshot: 91adebf00f06f16279b64f117451b45a12b7a4bf (diff base fdd0d793052827da02fd7face1c4ebc8f3436e81; contentVersion 719a589e370b1a40)

Scope:
- Packet files read in full: overview.txt (1-25), learner.diff (1-407), and addendum reconciliation.md (1-45).
- Rendered evidence inspected: b194-render-confirmation/results.json (all 78 captures summarized; 0 documentWidth!=width overflows), b194-scroll-confirmation/results.json (all 26 scrolled-table records summarized; all lastColumn fits=true and returnedToStart=true), and 8 PNG captures visually inspected:
  - b194-render-confirmation: mobile-12.png (kanji/距.md), mobile-20.png (kanji/迅.md), mobile-23.png (kanji/鏡.md), mobile-25.png (kanji/騒.md), mobile-35.png (words/車軸.md), desktop-18.png (kanji/轄.md).
  - b194-scroll-confirmation: mobile-01-right.png (kanji/侮.md), mobile-18-right.png (kanji/轄.md), mobile-19-right.png (kanji/辱.md).
- Model: Gemini 4 Neon (gemini-4-neon).

Verdicts:
- Comprehensibility: CLEAN (all revised passages across 10 kanji cards, 6 word cards, and 5 maintenance-edited kanji cards)
- Scoped coverage: CLEAN (all new Notes bullets, sound/sense/stroke notes, and maintenance links stay in scope and preserve required qualifications)
- Rendered mobile/desktop readability & table scrollability: CLEAN

Dispositions:
- Finding 1 (kanji/距.md Notes bullet 2 "below" locator): CONFIRMED RESOLVED — now reads "in the Readings table above" (verified in learner.diff:114 and mobile-12.png).
- Optional 1 (kanji/轄.md くさび row assuming 楔): CONFIRMED APPLIED — now reads "alongside the usual 楔 (くさび), wedge" (verified in learner.diff:192 and mobile-18-right.png).
- Optional 2 (kanji/侮.md Readings ブ row unlinked 侮辱): CONFIRMED APPLIED — now links `[侮辱](../words/侮辱.md)` (verified in learner.diff:12 and mobile-01-right.png).
- New reconciliation learner text:
  - Exclusion Notes bullets on 赦, 赴, 距, 践 (2), 軌, 軸, 轄 (2), 辱, 迅: all clear, concrete, beginner-accessible, and in scope.
  - words/車軸.md sound note: much clearer for a beginner ("軸 keeps its usual reading ジク, with no sound change in the compound").
  - kanji/辱.md はずかし.める second-sense note: concise, matter-of-fact, and clearly scoped to the disgrace sense.
  - kanji/迅.md stroke-count note: clearly explains the 6 vs. 7 stroke difference (one-dot vs. two-dot 辶).
- Maintenance edits (厳→敢, 弾→弓, 斜→斗, 鏡→眼, 騒→潮): all five read naturally; mnemonic disclaimers on 厳 and 斜 are intact, 眼鏡 めがね whole-word reading is explicitly preserved in 鏡, and 潮騒 recognition framing is preserved in 騒.

Findings:
- None.

Optional:
- kanji/迅.md `## Meaning and origin` (learner.diff:249): "Write it in six strokes, as the stroke-order diagram shows: 辶 takes three of them." Immediately clear from the colon clause, though "Write 迅 in six strokes..." would avoid a momentary pronoun bounce from the preceding sentence's subject ("The indexing radical 辵"). Nonblocking.

Limits:
- Did not read articles.txt or sources.txt in full (full context of all changed passages was verified via learner.diff, the initial shared-sample read, and rendered captures).
- Did not visually inspect the remaining 72 PNGs in b194-render-confirmation or 23 PNGs in b194-scroll-confirmation (all 78 render captures and 26 scroll records were verified via results.json).
- Did not verify live GitHub link targets or native Android rendering.