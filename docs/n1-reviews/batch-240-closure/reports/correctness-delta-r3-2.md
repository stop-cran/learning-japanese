I finished the r3 recheck of B240 (commit c7413ddd) and sent the one report to the N1 kanji completion session. There are no new findings, and all 15 cards are clean for both correctness and scoped coverage.

- **The only change is correct.** JMdict 1229610 is the verb 汲む (くむ), and its first sense is "to draw (water); to ladle; to scoop up", which is the word the 勺 card links. The entry has no 勺 spelling, so the card's claim that no checked JMdict word reads 勺 as くむ still holds. The ID is in the right order in the Metadata list, and no other line changed from r2 to r3.
- **My two optional suggestions from r2:** I accepted the author's reasons for declining both, so neither is still open.
- **Unchanged cards:** I re-read the other 14 cards and found no regressions, so their r2 verdicts carry forward.

I didn't open `words/汲む.md` or any live web pages this round. The author's statements about tests, the link check and the scanner rely on their own records, which I didn't verify.