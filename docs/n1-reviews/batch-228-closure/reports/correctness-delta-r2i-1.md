B228 r2i recheck (faa31046…; reviewed parent a1faa6e1 on 7db53a24; upstream parent ad4ae404). Independent, read-only. Model: Claude Opus 5.5 (claude-opus-5.5).

VERDICTS (correctness / scoped coverage)
- kanji/肇.md — CLEAN / CLEAN (unchanged since R1; carried)
- kanji/胤.md — CLEAN / CLEAN (changed; fresh)
- kanji/脩.md — CLEAN / CLEAN (changed; fresh)
- kanji/脹.md — CLEAN / CLEAN (unchanged; carried)
- words/肇国.md — CLEAN / CLEAN (unchanged; carried)
- words/落胤.md — CLEAN / CLEAN (changed; fresh)
- words/束脩.md — CLEAN / CLEAN (unchanged; carried)
- words/膨張.md — CLEAN / CLEAN (unchanged; carried)
- kanji/国.md — CLEAN / CLEAN (unchanged; carried)
- kanji/張.md — CLEAN / CLEAN (changed; fresh)
- kanji/束.md — CLEAN / CLEAN (unchanged; carried)
- kanji/膨.md — CLEAN / CLEAN (unchanged; carried)
- kanji/落.md — CLEAN / CLEAN (unchanged; carried)
No actionable findings. "Carried" = 09 lists the file unchanged vs 70bf8e16; I re-read its full r2i text in 02 and saw nothing contradicting R1.

CHANGED PASSAGES (fresh, all from 08 diff and 02 full text)
1. 胤 Notes "a single 幺 above 月, framed by a stroke on each side" — correct. 胤 is 丿 | 幺 over 月 | 乚; "beside" was wrong, "above" fixes it and agrees with the card's "肉 … between the two outer strokes" and "幺 … inside them".
2. "a woman other than his lawful wife" (落胤 Meaning, 胤 Meaning) — matches 正妻以外 in the Kanjipedia quote on the card and in the 06 matched terms for Kanjipedia and Daijisen 落胤. Optional only: "principal wife" would fit premodern concubinage more exactly, since 側室 children also fall under 正妻以外. Not a defect.
3. 嫡子 "the heir to a house, or a legitimate child" — exactly JMdict 1422910 sense 1 "heir", sense 2 "legitimate child" (05-01).
4. 修理 (しゅうり, "repair") — JMdict 1332400 primary reading しゅうり, gloss "repair; mending; fixing; servicing" (metadata-context record). Correct, and appropriately bounded to the 脩/修 contrast.
5. 脩 Metadata IDs: 1429750 = 長い/永い ながい "long"; 1979510 = 干し肉/干肉/乾し肉/乾肉 ほしにく "dried meat; jerky"; 1332400 = 修理. Each matches the word the card names (長い link in the なが.い row, 干し肉 in the ほじし row, 修理 in Notes). Verified only from the writer's metadata-context extracts with entry hashes; these three entries are not in the 05 families XML.
6. 張 Notes first bullet now names 膨 for 膨張 — accurate, consistent with 張 Readings and 膨 card wording ("swell; expand; inflate").
No other text changed in the four files (08 hunks are exactly these).

DISPOSITIONS OF R1 OPTIONAL NOTES
1 lawful wife — applied correctly (see 2).
2 嫡子 — applied correctly (see 3).
3 肇国 prewar ideology — not applied; I accept that. It was reviewer knowledge without a packet source, and the card's "formal, old-fashioned … history writing and older texts" is not wrong. Still optional.
4 膨 in 張 Notes — applied correctly.
5 "Common words" label — left as repository practice; accepted, remains optional.

REGRESSION / INTEGRATION
- 03-retained.diff for 国/張/束/膨/落 is unchanged in substance from R1 except 張's applied note; reciprocal pairs in 06c match 04's nine required pairs and every link I read resolves to the named file.
- 06c: no removed paths; added/changed sets equal 01's article and stroke scopes. revision-comparison: Type output and literal reading TSV byte-identical r1→r2i (41 shared typing cases, no grade/hint changes). Per 01/06c, upstream #81/#82 touches none of the 13 scopes. I saw no in-scope effect from the merge. I did not inspect upstream's own files.
- metadata-context: remaining scanner leads (字通 ×4, 落とし on 胤) are reasonably dispositioned as dictionary name and compound element; I agree no word ID should be added. Inherited 張/束 leads are retained pre-existing text, outside the changed passages.

STATUS OF R1 LIMITS
- Kanjipedia 胤 (0000283300): RESOLVED, fresh live read succeeded. 会意; 肉, 八（わかれる）, 幺（つづく）; 血縁が長く続く. Senses ①たね。血すじ。子孫 ②あとを継ぐ. This supports the card's Shinjigen account and "carry on the line". Shinjigen gives no positions; "八 = the two outer strokes" is the card's reasonable shape mapping.
- Still publisher-notes only, unchanged: 字通 on 長 in 脹; 字通 脩/修 interchangeable; Kanjipedia 脩 rewriting note; Kanjipedia 脹 ふく.よか (06 kun list confirms the reading exists); Daijisen 肇 name reading はじめ (06 matched term).
- 脹 "removed from Joyo 2010 and added to name kanji", attributed to Daijisen: packet shows Daijisen 常用漢字表から削除 and the 字通 heading 人名用漢字. The fact is correct to my knowledge (the five 2010 removals moved to jinmeiyō); attribution is still only partly evidenced. Unchanged, minor.
- Kanjipedia 落胤 kotoba page (0007036800) fetched live but returned only a page shell, so the verbatim quote rests on the 06 matched terms (正妻以外, おとしだね).
- Out of scope, as before: stroke JSON, manifest, batch JSON.

EXACT READ EXTENT (this round, fresh)
Folder b228-faa310468199-blind: shared-read-list.json, then 01-snapshot.json, 02-articles-01…05.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01.xml, 05-relevant-families-02.xml, 06-publisher-evidence.json, 06c-integration.json, 08-article-delta.diff, 09-revision-bindings.json. All were read in full, in order, one view each. Parent files folder: b228-r2i-revision-comparison.json and b228-r2i-metadata-context.json, both in full.
Live: Kanjipedia kanji/0000283300 (content returned) and Kanjipedia kotoba/0007036800 (empty shell).
Carried from R1 (not re-fetched): Kanjipedia 肇 0004824500, Kotobank 胤 字通, Kanjipedia 束脩 0004334600.
No Git, commands, edits, other agents, other reports or publication. No permission denials.