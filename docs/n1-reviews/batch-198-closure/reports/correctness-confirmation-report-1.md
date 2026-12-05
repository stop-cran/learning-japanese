B198 correctness confirmation, original reviewer (this is not a fresh blind review)

## Snapshot
- Corrected snapshot 1130763336f5cbbfbf25dd0e549e160672cb5e23 (contentVersion 3bcb3157f425efb6).
- Initial snapshot 181eda62b441b4be3b8df5c191a7a81acfed2cc5; base 3011533ca283f8ee0205272ed98da8b37610b61b.
- Signed locally and unpublished. I worked read-only in packet b198-confirm-1130763336f5.

## Scope and read extents
I made one view request per response and inspected each result before the next. Every file came back complete, with no truncation or denial.

| File | Extent read |
|---|---|
| overview.txt | 10 lines |
| inventory.json | full |
| learner.diff | 108 lines (5 files) |
| articles-01.txt | all 5 articles: 鍛, 鎌, 鎮, 閲覧, 闘争 |
| original-correctness.txt | 60 lines |
| original-correctness-erratum.txt | 12 lines |
| correction-hypotheses.txt | 6 lines |
| evidence-summary.txt | 9 lines |
| selector-binding.json | 136 lines |
| families-01.txt | 6 entries: 1175380, 1312070, 1451020, 1505040, 1380250, 1852260 |
| counterparts-01.txt | 4 articles: 銅, 詰, 紛糾, 視聴 |

- **Not read:** other facets' original reports, the author scorecard, and the consistency, quiz and render artefacts. No fresh external retrieval was made.
- **Model:** my system context identifies me as Claude Opus 5.5 (claude-opus-5.5). I cannot verify the runtime dispatch.

## Verdicts
- **Linguistic correctness: CLEAN.**
- **Scoped coverage of the correction: CLEAN**, within the limits below.
- This narrow confirmation does not reopen or extend the original review's scope.

## Changed claims
1. **鍛 mnemonic — correct.** It now names the 金 radical beside 段 and stays labelled "Modern-shape mnemonic, not etymology." This matches the card's own Kanjipedia account (金 plus 段, beating or forging) and does not pass the mnemonic off as history.
2. **鎌 leading-question gloss and citation — correct.**
   - The inline gloss "ask a leading question" matches 1852260: "to ask a leading question"; "to trick someone (into confirming or revealing the truth)".
   - The card writes かまをかける in kana, which fits the entry's "usually written using kana alone".
   - Adding 1852260 to the Metadata line is accurate.
3. **鎮 copper comparison — correct.** 銅 has 金 on the left and means copper, which matches the unchanged 銅 counterpart.
4. **Remaining 詰/決/縮 sentence — not a defect.** It is pre-existing wording. The rewrite only drops "and meanings differ", which costs nothing material.

## Guard hypotheses (language evidence only; I claim no Japanese interchangeability)
- **闘争–紛糾 — warranted.**
  - Both JMdict entries carry "conflict" and "dispute" glosses: 1451020 sense 1 has "conflict" and sense 2 "(labor) dispute"; 1505040 has "dispute; conflict".
  - The displayed titles are "struggle; conflict" and "complication; dispute", so an English label can plausibly be answered by either word.
  - The Japanese senses do differ. 紛糾 is a tangled or embroiled matter; the counterpart says it is "not physical fighting". So this is a learner-label guard, not equivalence.
- **閲覧–視聴 (author's viewing-guard hypothesis) — supported, and the evidence is stronger than the hypothesis states.**
  - 視聴 is titled "viewing; watching and listening". JMdict 1312070 qualifies it as "(television) viewing; watching".
  - The 閲覧 article itself translates 閲覧のみ as "viewing only", and its sense 2 is "browsing (the web)".
  - So an unqualified English "viewing" label is plausibly attributable to either word. In web contexts both co-occur with on-screen content: ページを閲覧 versus 動画を視聴.
  - Japanese use stays distinct: 閲覧 is for written material and pages, 視聴 for audiovisual material. The direct guard is a conservative, defensible choice.
  - The supplied evidence does not establish the exact displayed English labels as tested; that belongs to the consistency facet.

## Regressions
None found in my facet. The binding and diff show these unchanged: readings, titles, selected senses, source IDs and identities. Only three bodies changed (鍛, 鎌, 鎮); 閲覧 and 闘争 changed headers only, and their bodies are unchanged.

## Reconciling my original findings
- **Original required findings:** there were none, so nothing changes.
- **O1 (阻む, 道を阻む naturalness):** still optional. Article unchanged; no new evidence.
- **O2 (陛下, "queen" scope):** still optional and informational. Article unchanged.
- **Erratum on 1380250:** still applies. I reconfirmed it against families-01.txt: the training sense carries stagk 精錬 and 精煉, excludes 製錬, and 精煉 is flagged "rarely used kanji form". It was report imprecision only, not a content defect.

## Limits
- I did not certify the 銅 distractor's effect on quiz safety or reading/reverse choices, the displayed-label pools, rendering, or Android behaviour.
- The raw gates are not green: audit was 1 on the first run, and legacy lint shows 42 errors / 40 warnings.
- No native-speaker validation and no fresh external retrieval for this confirmation.
- The original optional findings and the unread corpus limits from the initial report still stand.