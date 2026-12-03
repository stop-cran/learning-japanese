B194 post-fix confirmation.

Snapshot: 91adebf00f06f16279b64f117451b45a12b7a4bf (base fdd0d793). Overall: no new correctness defect found; no blocking issue.

Scope: overview.txt and learner.diff lines 1-420 (whole file, in two chunks), read in full. Model: Claude Sonnet 5.5. I did not read reconciliation.md, sources.txt, articles.txt, sources.diff, quiz-delta.json or the rendered pages. I also did not open the changed files outside the diff. Where I rely on source facts, they come from my earlier live Kanjipedia and JMdict reads (see Limits).

Verdicts per facet
- Correctness of changed passages: pass.
- Scoped coverage: pass.

Dispositions
- 距 "below" dangling: resolved. It now reads "in the Readings table above".
- 車軸 cryptic note: resolved. "軸 keeps its usual reading ジク, with no sound change" is true, and the earlier voicing claim is gone.
- 辱める second sense: resolved. The Readings row now notes the sexual-assault sense and says the card teaches only disgrace. This matches JMdict (辱める and 辱め).
- 迅 stroke count: resolved. The card keeps 6 (辶 = 3). The note that Kanjipedia counts the older two-dot 辶 form as 7 matches what I saw: the 旧字 box on the Kanjipedia page printed 画数(7). KANJIDIC also has an alternative count of 5.
- 隔たる link (declined): I accept this as optional and low. The 距 Notes now point to the Readings table, so nothing is dangling.
- 践: my live verification was blocked by HTTP 500 and I can't confirm it from the diff. The 践 card is unchanged in formation, and its new Notes are consistent with the KANJIDIC/JMdict data. 践 formation (踐 = 足+戔) remains unverified by me unless sources.txt's live read covers it; I did not read that file.

New Notes bullets (stated distinctions)
- 赦: 免 spared/exempt and 放 released; pardon overlaps. True.
- 赴: 行/往 general going, 向 facing, 進 advancing; 赴 = going to a destination such as a post. True.
- 距: 遠 far, 離 separate, 間 space; "距離 can be short as well as long". True.
- 践: 踏 usual treading; 履 footwear/fulfilling a duty (as in 履行); 行/施/執 carrying out; 練 training. True.
- 軌: 跡 trace, 範 model. True.
- 軸: 心 centre, 柱 pillar. True.
- 轄: 監/督 oversee, 統 unify, 治 govern, 領 territory; the pin is not the axle 軸. True. The Readings row now says 轄 is a rare spelling "alongside the usual 楔", which matches JMdict 1568290.
- 辱: 侮 contempt vs 辱 shame; 侮辱 joins them. True.
- 迅: 疾 swift/illness, 急 urgent, 敏 quick in perceiving. True.
All cited kanji are correctly glossed and read.

Maintenance edits
- 厳→敢 "dare; act boldly", 弾→弓 "bow (for arrows)", 斜→斗 "dipper; volume measure", 鏡→眼 "eye; vision; discernment", 騒→潮 "tide; seawater; current": glosses fine. The relative links are same-directory form like the neighbouring links.
- 眼鏡 めがね stays whole-word, and 潮騒 しおさい keeps 騒 read さい as a non-card reading (recognition only). Good.
- I cannot see from the diff whether 敢.md, 弓.md, 斗.md, 眼.md and 潮.md exist, so link resolution is unverified.

Quiz arrays: none wrong on meaning. 実践 +稽古, 応用, 活用 (plus 実習) are valid near-synonyms or related senses; 管轄 +担当, 距離 +差/隙間, 軌道 +コース, 迅速 +急速, 践 +施/執/練, 轄 +督/領/軸 and 迅 +敏 are appropriate.

Findings (new defects): none. Optional, low: 実践 and 迅 articles could mention 稽古/敏 inline, but this is not needed.

Limits: reconciliation.md, sources.txt and the other optional files were not read. I did not check the 践 Kanjipedia page; the one I had tried returned HTTP 500. The existence of the new link targets is unchecked, as is whether the front-matter YAML parses. I did not re-fetch any live source for this round.