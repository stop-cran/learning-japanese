Snapshot: 7ec982034f0d9b1e8add4c90f83921eb867cc336. Packet drafts and reused diffs only. No live git check. Line numbers include each packet `FILE` banner.

Scope: Comprehensibility and scoped coverage only, for ten new kanji, ten new words, and the nine reused edits in `changed.txt` / `reused-1.txt` / `reused-2.txt`. Reviewer: this run, Grok 4.7 (`grok-4.7`). Correctness, quiz safety, and consistency were not reviewed. Cited Daijisen and Joyo pages were not opened. Web fetch was denied.

Verdicts:
- `kanji/戒.md`: coverage NEEDS FIX. Comprehensibility NEEDS FIX.
- `kanji/戯.md`: coverage CLEAN. Comprehensibility CLEAN.
- `kanji/扉.md`: both CLEAN.
- `kanji/扶.md`: both CLEAN.
- `kanji/抄.md`: both CLEAN.
- `kanji/把.md`: coverage CLEAN. Comprehensibility UNVERIFIED.
- `kanji/抑.md`: both CLEAN.
- `kanji/披.md`: both CLEAN.
- `kanji/抹.md`: both UNVERIFIED.
- `kanji/露.md`: both CLEAN.
- `words/戯曲.md`: coverage CLEAN. Comprehensibility UNVERIFIED.
- `words/扉.md`: both CLEAN.
- `words/扶養.md`: both CLEAN.
- `words/抄本.md`: both CLEAN.
- `words/把握.md`: both CLEAN.
- `words/抑制.md`: both CLEAN.
- `words/披露.md`: both CLEAN.
- `words/抹茶.md`: coverage CLEAN. Comprehensibility UNVERIFIED.
- `words/暴露.md`: both NEEDS FIX.
- `words/警戒.md`: both CLEAN.
- Reused `kanji/曲.md`: both NEEDS FIX.
- Reused `kanji/養.md`: coverage CLEAN. Comprehensibility NEEDS FIX.
- Reused `本`, `制`, `茶`, `警`, `握`, `暴`, `words/悪戯.md`: both CLEAN for these edits.

Findings:
- Minor. Coverage and comprehensibility. `kanji-戒.md:24` and `:33`. The card mentions rules or precepts, but `戒め` is glossed only as caution or admonition. KANJIDIC2’s only meaning is “commandment,” and JMdict 1609250 sense 2 is prohibition, ban, commandment, precept. A learner never sees that sense with a reading. Add sense 2 to the existing `戒め` gloss, or delete the precept sentence. High confidence.
- Minor. Comprehensibility and coverage. `reused-1.txt:21-23` and `:42` (`kanji/曲.md`). The card teaches only bend and musical piece, then lists `戯曲` as “play (drama); script” with no bridge. JMdict 1239700 has no script sense. Add one sentence that this is not the musical sense, or do not list it as an unexplained common word. High confidence.
- Minor. Comprehensibility. `reused-1.txt:110` (`kanji/養.md`). Notes still inventory the other kanji in the common words and omit `扶` after `扶養` was added. Update that sentence. High confidence.
- Minor. Comprehensibility and coverage. `words-暴露.md:16` and `:31`. Physical exposure and the `暴露`/`曝露` field split are asserted, but both examples are secret or scandal disclosures. Supplied JMdict 1601280 sense 1 is one disclosure/exposure sense for both spellings. Add one qualified example, or remove the unillustrated split. Medium confidence.

Consequential unresolved claims:
- `words-戯曲.md:23`. The script sense of `曲` is cited to Daijisen, which was not read. JMdict 1239700 does not list it. Do not treat that breakdown as verified.
- `kanji-抹.md:24` and `words-抹茶.md:23`. Powder as a character sense is cited to Daijisen, which was not read. KANJIDIC2 lists rub, paint, erase. The word `抹茶` itself is verified by JMdict 1525220 sense 1. The `まっちゃ` sound-change warning is clear.
- `kanji/把.md` notes. JMdict 1607320 supports counter readings `わ`/`ば`/`ぱ`. The numeral map 一把 ワ, 三把 バ, 十把 パ was not checked against the cited Joyo PDF.

Optional: Rewrite `kanji-戯.md:35` so “archaic refinement” states JMdict 1224970 sense 3 in plain words. Qualify `抄本` on the N5 `本` common-words list. Drop or exemplify papermaking on `kanji-抄.md:24`. Spell out that ロウ is `ろう` in `披露`. Shorten `戯` table cells for a narrow screen. None of these blocks the clearer articles.

Limits: No Daijisen, Kanjipedia, or Joyo fetch. No phone or Android check. Quiz labels were not reviewed as quiz safety. Pre-existing `曲` `くま` and `警` `いまし.める` gaps were not treated as new. Current legal naming of `戸籍抄本`, and whether `扉` specifically means one leaf of a pair, were not verified beyond JMdict 1651120 and 1483380.
