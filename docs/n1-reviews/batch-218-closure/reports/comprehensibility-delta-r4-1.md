B218 learner-comprehensibility and scoped coverage confirmation — R4 candidate `29b709eb3d963b8cdbfceff762a376fea68a0a6b` (parent `acf0e92b7597125d4f692cd39adf40eaf81367c5`, `contentVersion a896e020cb4eb1df`).

Overall verdict: **CLEAN** (0 actionable defects; both R3 actionable findings are resolved, and both R4 content revisions are clear and accurate in context).

### Per-path verdicts (Comprehensibility / Scoped coverage)

| Path | Comprehensibility | Scoped coverage |
| --- | --- | --- |
| kanji/渚.md | CLEAN | CLEAN |
| kanji/渥.md | CLEAN | CLEAN |
| kanji/澪.md | CLEAN | CLEAN |
| kanji/熙.md | CLEAN | CLEAN |
| words/渚畔.md | CLEAN | CLEAN |
| words/優渥.md | CLEAN | CLEAN |
| words/澪つくし.md | CLEAN | CLEAN |
| words/康熙字典.md | CLEAN | CLEAN |
| kanji/優.md | CLEAN | CLEAN |
| kanji/典.md | CLEAN | CLEAN |
| kanji/字.md | CLEAN | CLEAN |
| kanji/康.md | CLEAN | CLEAN |
| kanji/畔.md | CLEAN | CLEAN |

### Dispositions of R3 findings & R4 revisions

1. **`kanji/渚.md` (R3 Medium finding — practiced vs. reference contradiction): RESOLVED.**
   - Added a clear note directly below the Readings table (`The reading quiz asks for **ショ**, as in 渚畔. When you meet 渚 on its own, **なぎさ** is the useful reading to recognize; it isn't quizzed here.`) and reworded the `Common words` bullets so `渚畔` no longer reuses the overloaded label "for recognition." Practiced vs. reference material is now unambiguous.
2. **`kanji/熙.md` (R3 Low finding — internal snapshot jargon): RESOLVED.**
   - Replaced `"To dry" in the frozen inventory.` in the `かわ.く` row with `KANJIDIC2 lists かわく, “to dry.” *Jitsū* rejects “drying” as the character's original meaning. For the everyday verb, write [乾く](../words/乾く.md).` Clear and learner-facing.
3. **`words/優渥.md` (R4 revision): CLEAN.**
   - Meaning now clearly frames deferential/traditional superior or imperial usage while explicitly noting it is not limited to royalty; the revised first example (`天皇皇后両陛下から優渥なるお言葉をいただいた`) has accurate full-sentence kana and natural English translation.
4. **`words/澪つくし.md` (R4 revision): CLEAN.**
   - Added paragraph in `Distinctive meaning` explains the classical waka wordplay with `身を尽くし (みをつくし)` clearly and explicitly separates poetic punning from etymology.
5. **Unchanged R4 paths (`kanji/渥.md`, `kanji/澪.md`, `words/渚畔.md`, `words/康熙字典.md`, and retained edits `kanji/優.md`, `kanji/典.md`, `kanji/字.md`, `kanji/康.md`, `kanji/畔.md`):** Article hashes in `01-snapshot.json` are unchanged from R3; all remain CLEAN for comprehensibility and scoped coverage.

### Actionable defects

None.

### Optional polish (non-blocking)

- **`kanji/渥.md` / `kanji/澪.md` (`Readings`):** Adding a brief note below the Readings table (matching `kanji/渚.md`) stating which reading is quizzed versus reference-only would make quiz expectations even more uniform across the batch.
- **`kanji/渥.md` (`あつ.い`) & `kanji/熙.md` (`ひか.る`):** The phrase `a spelling headed by Kanjipedia` is slightly technical; `listed in Kanjipedia` is more natural for learners.
- **`kanji/字.md` / `kanji/康.md` (retained direct interactions):** Minor inherited phrasing (`everyday ジ words` before `康熙字典`; singular `the selected word` under two linked words) remains harmless for comprehension and optional to smooth if touched later.

### Direct reads, visual reads & limits

- **Directly read in full (serial direct tool calls):** `shared-read-list.json` and all 9 named common files in `b218-29b709eb3d96-blind` (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json` in ranges 1–250, 251–500, 501–735, `05-selected-families.xml`, and `17-since-initial-review.diff`).
- **Direct R4 visual reads (`b218-29b709eb3d96-render`, `contentVersion a896e020cb4eb1df`):** `desktop-04.png` (`kanji/渚.md`), `mobile-04.png` (`kanji/渚.md`), `desktop-07.png` (`kanji/熙.md`), `mobile-07-table-00.png` (`kanji/熙.md` far-edge table), `mobile-09.png` (`words/優渥.md`), and `mobile-12.png` (`words/澪つくし.md`). All inspected R4 renders display cleanly with intact formatting, readable tables, and no far-edge clipping.
- **Accepted as recorded / explicit limits:** Unchanged R4 screenshots not re-opened (content hashes unchanged from R3), external publisher/source URLs (accepted as recorded in `04-declarations.json`), and actual Android device rendering, fonts, or SRS scheduling behavior (not covered by local HTML captures).