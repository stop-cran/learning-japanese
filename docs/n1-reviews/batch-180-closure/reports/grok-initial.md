Snapshot: 99e6afab4651cd1398513557e6a81125a1a9c158 (packet drafts; not a device build).
Scope: Comprehensibility and scoped coverage only. All 30 new articles; 17 reused diffs (伯, 出, 利, 坊, 干, 強, 悩, 暖, 次, 流, 用, 納, 雑, うるさい, やや, ようやく, 激しい). Primary JMdict entries read. Families checked: 患う 1212200, 思い煩う 1852700, 煩い 1855030, 雨漏り 1172160, 囲炉裏 1156000. Model: Grok 4.7 (grok-4.7). No other reviewers. Correctness, quiz safety, and consistency were not reviewed.
Verdicts: Each line is comprehensibility / scoped coverage. Packet line numbers include the `FILE` wrapper; article lines are one less.
- 漏, 漸, 潟, 潤, 潮, 濫, 炉, 烈, 煩, 爵: CLEAN / CLEAN
- 伯爵, 利潤, 干潟, 強烈, 暖炉, 漏らす, 漏る, 漏れる, 漏出, 漸次, 潟, 潤す, 潮, 潮流, 濫用, 煩悩: CLEAN / CLEAN
- 潤う: NEEDS FIX / CLEAN
- 潤む: CLEAN / NEEDS FIX
- 煩雑: NEEDS FIX / CLEAN
- 煩う: UNVERIFIED / CLEAN
- All 17 reused changes: CLEAN / CLEAN for the added text only
Findings:
- Moderate; comprehensibility; `words/潤う.md` packet 18 and 21 (article 17 and 20). `雨で土が潤いました` is intransitive (`土が`, `雨で`), but the gloss is “The rain moistened the soil.” The next sentence says 土 receives the moisture. Impact: the gloss reverses the が/で lesson that distinguishes 潤う from 潤す. Remedy: gloss the soil as what becomes moist. Evidence: JMdict 1341790 sense 1, intransitive “to become moist.” Confidence: high.
- Minor; comprehensibility; `words/煩雑.md` packet 33 (article 32). `繁雑` is introduced with no reading. Impact: an unfamiliar alternate spelling is left unreadable on a phone. Remedy: `繁雑 (はんざつ)`. Evidence: JMdict 1481970, same reading as 煩雑. Confidence: high.
- Minor; scoped coverage; `words/潤む.md` packet 16–19 and 33 (article 15–18 and 32). The title and prose include “dim or blurred,” but both examples are tearful (`目が潤みました`, `潤んだ声`). “Cry loudly” does not show the other sense. Remedy: add one attested dim/blurred example with a reading, or bound the examples to the tearful uses and give a concrete collocation. Do not invent one. Evidence: JMdict 1341820 senses 1 and 3 versus sense 2. Confidence: high that the gap exists.
Optional: Show `強烈に` or drop that unillustrated instruction. `漏出` names transitive use without a pattern. `潮` names opportunity without a pattern. `潟` examples are lagoon-only, which the article already says. `潤う` does not show the heart/mind sense. `伯爵` packet 19 has a stray space in `はくぶつかんで はくしゃくの…`. `潮`’s last sentence tangles うしお with 塩. `煩雑`’s “literal dirt” warning is unmotivated. `漏らす`’s “failing to do something completely” is broader than the `書き漏らす` gloss “omit.” None of these is an established defect.
Limits: Public dictionary fetches were denied, so Daijisen was not re-read. `言い煩う` has no JMdict headword; external-1.txt only paraphrases Daijisen sense 4, and the full sentence in `words/煩う.md` packet 19 was not independently checked. `思い煩う` itself matches 1852700. The `漏る` classical-citation sentence was not re-checked; correctness is unassigned, and that citation is not treated as a comprehensibility defect. Inherited reused prose was not fully re-reviewed. No phone or Android rendering was checked. Parenthetical readings in the new word articles otherwise match the sentences and stay concise.
