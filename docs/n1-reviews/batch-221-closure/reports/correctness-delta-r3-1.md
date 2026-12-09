B221 correctness confirmation — revised candidate 57917d87b9f66f9daca8555d5c309eb2fed81c4f (parent 69ee4e1e514a). Read-only; no edits; no other reviews or writer rationale opened. No tool denials.

OVERALL: all 11 paths CLEAN for correctness and CLEAN for scoped coverage. No actionable findings.

| Path | Correctness | Scoped coverage |
|---|---|---|
| kanji/瑞.md | CLEAN | CLEAN |
| kanji/瑳.md | CLEAN | CLEAN |
| kanji/瑶.md | CLEAN | CLEAN |
| words/瑞宝章.md | CLEAN | CLEAN |
| words/瑞々しい.md | CLEAN | CLEAN |
| words/切瑳.md | CLEAN | CLEAN |
| words/瑶池.md | CLEAN | CLEAN |
| kanji/切.md | CLEAN | CLEAN |
| kanji/宝.md | CLEAN | CLEAN |
| kanji/池.md | CLEAN | CLEAN |
| kanji/章.md | CLEAN | CLEAN |

CHANGE 1 — words/切瑳.md, front matter, quiz_exclusions (line 9): six exclusions added: 苦心, 奔走, 努める, 一生懸命, 凝らす, 精錬.
- All six are plausible meaning-neighbors of "working hard; applying oneself", or of the polishing/refining sense in the case of 精錬, the same way 鍛錬 already is.
- Exclusions only take distractors out of the pool. They cannot make a correct answer wrong, and no reading, label, example or prose changed.
- The ledger's word-quiz audit lists the same six, and uniquePairCount moved from 38 to 44 (+6). 04-declarations wordQuizAudit also lists 19 entries and 44 pairs. These are consistent.
- No regression in the article's prose, the typing_hint 王 or the 切磋 relationship.

CHANGE 2 — words/瑶池.md, Dictionary line (line 32): the new sentence says Digital Daijisen has no heading for the word in either spelling on Kotobank or Weblio (checked 2026-12-09).
- Kotobank 瑤池-2090990 page: only a Seisenban Nihon Kokugo Daijiten section (heading よう‐ち【瑤池】), with no Digital Daijisen section.
- Weblio /content/瑶池 and /content/瑤池: both lead with Wikipedia only, with no Digital Daijisen section.
- Kotobank search for 瑶池: did not render results through fetch, so it is inconclusive. I could not independently confirm that no separate Kotobank 瑶池 page exists, but the evidence fits the claim.
- The Nikkoku citation is unchanged and still matches: the Kunlun pond of the immortals, and King Mu of Zhou meeting 西王母 there.
- The sentence is accurate, dated and scoped to the two sites. Wording is a paraphrase.

UNCHANGED PATHS: kanji/瑞, 瑳 and 瑶, words/瑞宝章 and 瑞々しい, and kanji/切, 宝, 池 and 章. I re-read their full texts in 02 and the 03 diff, and they match what I reviewed at b597f7f7. 03-retained.diff is unchanged in substance. My earlier CLEAN verdicts and source checks carry forward.

FRESH CHECKS THIS ROUND (2026-12-09): the three Kotobank and Weblio fetches above.
CARRIED FROM THE INITIAL ROUND (fresh then): Kotobank 瑞宝章, 瑶台 and 瑤池; the Cabinet Office decorations page; Kanjipedia 瑞, 瑳 and 瑶.
ACCEPTED AS RECORDED:
- gate, selector, typing and render reruns on this candidate (08, 09, 10–16, 18–21, gate-*.txt, kanji and words slices);
- manifest regeneration and the article binding hashes in 01-snapshot;
- whether the six new exclusion targets resolve to existing cards (validator result, not inspected).

OPTIONAL (non-blocking):
- O5 (new), words/切瑳.md: 精練, "thorough training; drilling", is arguably a closer neighbor to 切瑳's sense than 精錬, "refining metal". If 精練 is a card, consider excluding it too. Confidence: medium; low priority.
- O1–O4 from the initial report remain optional and unapplied; they are acceptable as they stand.

READ IN FULL, serially with view:
- shared-read-list.json, 00-readme.txt, 01-snapshot.json, 02-articles-01.txt, 02-articles-02.txt, 03-retained.diff;
- 04-declarations.json in ranges 1–200, 201–400 and 401–end; the file ends at about line 598 and the range returned everything;
- 05-selected-families.xml, 17-since-initial-review.diff, 17-since-r2-review.diff.

LIMITS:
- Renders (b221-57917d87b9f6-render) not viewed; no handset, font or scheduling check.
- Option and typing evidence not re-inspected for this candidate.