B200 CONFIRMATION — facet: linguistic CORRECTNESS + SCOPED COVERAGE (same reviewer as the initial correctness review; read-only)

## Snapshot
Corrected d303aac85af3c4d2481f60c7b2f8ac346e4b14e9; initial 98790369cb1f6a32d6b6d3f6b303dcd237744721; base 07b940e6fa74080a213b242ed3933f0698a1aae4; contentVersion a3286ca81ba7537f. Local, signed and unpublished. Primary source: the immutable packet b200-confirm-d303aac85af3. I did not read the worktree.

## Scope (exact reads, all serial)
- **Confirm packet, read in full:** overview.txt, inventory.json, learner.diff, articles-01.txt (all four corrected articles: kanji/餓.md, words/頻繁.md, words/飢餓.md, words/駆使.md), families-01.txt (1224090, 1591080, 1244850, 1253760, 1491050), counterparts-01.txt (words/激励.md, words/飢饉.md), character-source-01.txt (Kanjipedia 餓), source-bindings-01.txt, evidence-summary.txt, source-record.diff (read as context, not as approval).
- **Confirm packet, partial:** original-correctness.txt, lines 1–15 only. It is my own report, and its content was already in my context.
- **Original packet:** one grep for 拘 in kanji-駒.md (lines 15 and 46), to reassess F1.
- **Not read:** original-consistency.txt, original-comprehensibility.txt, the other reviewers' confirmations, gate-*, labels-*, native-*, manifest, selector-*, render-binding, readability, unittest, package-check. No images. No network fetches.
- **Model identity:** not exposed to me.

## Verdicts (correctness / scoped coverage)
- **kanji/餓.md:** CLEAN / CLEAN. The caveat now names う.える in 餓える as outside the standard-use table, which matches the captured Kanjipedia record: outside = [う.える], with ガ listed in the table. It still keeps table status separate from validity and rarity. Frontmatter (onyomi ガ; kunyomi う.える; quizKunyomi []) and the readings table are unchanged and still consistent with it. No regression.
- **words/頻繁.md:** CLEAN / CLEAN. "Sense" replaces "reading" correctly. JMdict 1491050 has one pronunciation, ひんぱん, and one sense glossed "frequent; incessant", so the claim that the dictionary also allows an incessant or continual sense is supported. Two small points remain sound: "sense 1" is the whole entry, and the 絶えず caveat holds. Nothing else changed.
- **words/飢餓.md:** CLEAN / CLEAN. JMdict 1224090 glosses 飢餓 as "starvation; famine; hunger" and 1591080 glosses 飢饉 as "famine; crop failure" plus "chronic shortage". The new sentence says English "famine" can translate 飢餓 in context, with 飢餓 highlighting hunger and 飢饉 highlighting the shortage. That fixes the earlier implication that the two words were simply different angles, and it states the overlap without overclaiming. It is consistent with the 飢饉 counterpart article ("serious lack of food… chronic shortage of another resource"). The existing 飢饉 exclusion stays, and the title and remaining text are unchanged.
- **words/駆使.md:** CLEAN / CLEAN. Adding 激励 to quiz_exclusions is well justified: 駆使 sense 2 includes "driving (someone) on", and the 激励 counterpart's actual label is "encouragement; spurring on", so a context-free English choice cannot reliably tell them apart. The article body is unchanged and still correctly treats sense 2 as possibly sounding exploitative. Whether the guard behaves correctly in the quiz code belongs to another facet. I checked only that the lexical justification holds.
- **The other 34 articles (22 new, 12 retained):** unchanged per learner.diff, so my initial CLEAN/CLEAN verdicts carry forward on the initial evidence. I did not re-read them.

## Dispositions
- The four corrections: each one is linguistically correct and introduces no regression. Each matches the complete supplied JMdict families and Kanjipedia record.
- **F1 (Low, optional, unchanged), kanji/駒.md:46:** "[拘] and [釣] have different left radicals and similar hooked right-hand outlines; only 駒 combines 馬 with the full 句 shape." Reassessed independently: the final clause is literally true, since only 駒 has 馬 with 句. The phrase "similar hooked … outlines" still understates 拘, whose right side is exactly 句. This is imprecise but not false, and it does not mislead about 駒's identity. It stays optional polish, not required. A possible wording: "拘 shares 句 on the right, with 扌; 釣 has 勺."
- My earlier optional notes are unchanged: 駆's old-form phonetic 區, and the omission of しばら.く from 須.

## Optional
None new.

## Limits
- The initial limits still apply: I did not read the comparison files, external-02, source-record-* or pin, and I made no fresh network retrieval. Stored source observations were treated as supplied evidence.
- Mechanical, test and JVM results (492 Python tests, the 33-case guard) were noted but not verified. They are not linguistic approval.
- No native-speaker, Android-device or whole-corpus claim. Quiz-code/integration and visual comprehensibility were not reviewed.