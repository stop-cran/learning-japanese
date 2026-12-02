Snapshot: f06d8352310f72560222583d65a901f83af8e2b9 (packet files only; no uncommitted tree).

Scope: Comprehensibility and scoped coverage for 10 new kanji, 17 new words, and the changed passages in reused 不, 事, 名, 序, 座, 念, 戦, 暗, 根, 発, 福, 税, 記, 賛, 酸, 黄, and ほめる. Reviewer: this run, Grok 4.7. Correctness and quiz safety were not reviewed. No phone or device rendering was done.

Verdicts:
- kanji/硫.md: coverage CLEAN; comprehensibility CLEAN. リュウ is anchored on 硫酸; いおう is kept out of that row.
- kanji/碑.md: coverage CLEAN; comprehensibility CLEAN. Grave-marker warning matches the taught word, not the KANJIDIC "tombstone" gloss.
- kanji/礁.md: coverage CLEAN; comprehensibility CLEAN.
- kanji/祉.md: coverage CLEAN; comprehensibility CLEAN. ふくち is a whole-word alternate, not a new チ key (JMdict 1501060).
- kanji/祥.md: coverage CLEAN for 発祥 and 不祥事; comprehensibility UNVERIFIED. Source-only 祥い, きざ.し, よ.い, and つまび.らか were not re-checked against Kanjipedia or Jitsu.
- kanji/禅.md: coverage CLEAN for Zen and 座禅; comprehensibility NEEDS FIX. 禅る and しずか remain unverified.
- kanji/禍.md: coverage CLEAN; comprehensibility NEEDS FIX.
- kanji/租.md: coverage NEEDS FIX; comprehensibility NEEDS FIX.
- kanji/秩.md: coverage CLEAN; comprehensibility CLEAN. Rank and pay are named, not turned into a model word.
- kanji/称.md: coverage CLEAN; comprehensibility UNVERIFIED for the historical gloss rows. Modern 称える and 称める aids are verified and clear.
- words/不祥事.md, 名称.md, 座礁.md, 座禅.md, 戦禍.md, 暗礁.md, 発祥.md, 硫酸.md, 硫黄.md, 禅.md, 禍根.md, 福祉.md, 租税.md, 秩序.md, 称賛.md, 記念碑.md: coverage CLEAN; comprehensibility CLEAN. Examples, particle notes, and contrasts match the selected JMdict senses.
- words/碑.md: coverage CLEAN; comprehensibility NEEDS FIX.
- Reused changes other than 黄: coverage CLEAN; comprehensibility CLEAN for the added glosses and the 称める note. Inherited prose was not fully re-reviewed.
- kanji/黄.md: coverage CLEAN; comprehensibility NEEDS FIX.
- words/ほめる.md: coverage CLEAN; comprehensibility CLEAN. Rare 称める, kana identity, and ほ plus める match JMdict 1603550.

Findings:
1. Moderate; comprehensibility; kanji/黄.md Readings, オウ row. The changed cell still lists 硫黄 いおう as the typical word for オウ, then says that reading is not a productive allocation. On a narrow table the オウ label and the exception separate, so the row teaches the split the batch is trying to block. Remedy: remove いおう from the オウ cell; keep it only as a whole-word item, as kanji/硫.md already does. Evidence: that cell; JMdict 1552840 (いおう and ゆおう are word readings); words/硫黄.md type jukujikun. Confidence: high.
2. Minor; comprehensibility; words/碑.md, How the kanji combine. 石文 is introduced with no kana, immediately after a warning not to read the word from components. 石 plus 文 invites せきぶん. Remedy: give いしぶみ, and say ひ is restricted to 碑. Evidence: JMdict 1702990, いしぶみ on both spellings, ひ with re_restr 碑. Confidence: high.
3. Minor; comprehensibility; kanji/禅.md Notes, 静 bullet. "The historical しずか gloss below" points past the note; the gloss is in the Readings table above. Remedy: say "in the Readings table." Confidence: high.
4. Minor; comprehensibility; kanji/禍.md Notes. "No shared-spelling reuse" is unexplained process language and can be read as denying a shared spelling. JMdict 2261020 actually spells archaic まが as both 禍 and 曲, distinct from 曲 きょく. Remedy: say that in learner wording and drop "reuse." Evidence: entry 2261020, archaic. Confidence: high.
5. Minor; scoped coverage and comprehensibility; kanji/租.md title and opening. "tax; rent" and "paid-rental branch" never name a rental word or separate it from everyday rent. みつぎ and ちんがり are unglossed. Pinned JMdict 2829343 for 租 そ is rice tax and tribute, not rent. Frozen KANJIDIC meanings are tariff, crop tax, and borrowing. Remedy: contrast the branch with 家賃 やちん, or do not give "rent" equal billing until that sense is shown. Confidence: high that the gap exists; medium on the outside-table rental gloss, which was not re-fetched.

Unresolved, not counted as defects: kanji/祥.md 祥い and the historical gloss rows, kanji/禅.md 禅る and しずか, and kanji/称.md あげる, かなう, はかり, and はかる. The negative warnings not to invent modern spellings are clear. The positive source attributions were not independently checked. Modern boundaries that were checked hold: 称える たた.える 1351230, 称える とな.える 1351240, 唱える となえる 1347490, and rare 称める 1603550 with 称 writing ほ.

Optional: In words/発祥.md, "the second asks" does not match 調べた. Add readings beside 坐礁, 坐禅, and 賞賛. In words/硫黄.md, say explicitly that おう is not 黄's オウ. 称 and 祥 are long on a phone because the source-only rows are paragraph cells; the hedges are useful, so this is density, not a false rule. 発祥 is tagged suru-verb but 発祥する is not shown. 祥's death-anniversary sense (JMdict 2843122, sense 2) is omitted; not needed for the taught compounds.

Limits: Web fetch was denied, so Kanjipedia, Jitsu, and Daijisen pages were not re-read. Author files were not treated as verification. 禍根を残す, 禍根を断つ, 座禅を組む, and 戦禍を免れる were not re-checked as dictionary examples; 暗礁に乗り上げる was, in JMdict 2089170 senses 1 and 2. Comparison-article bodies and inherited reused prose were not fully re-reviewed. No native-speaker or phone-device check.
