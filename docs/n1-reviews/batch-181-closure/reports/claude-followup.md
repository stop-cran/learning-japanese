## Snapshot
B181 fix commit `3f5d3d6752aeebb12c71fe1b98c5414340c45748`, against `bfc689002e636a601ed0483628f7c7509c2de1d5`. I read the eleven revised articles, both diffs, both comparison files, `confirm-families-1.txt`, `confirm-source-evidence.json`, and `serial-shared-1..4` (all 25 shared articles). Each was read in its own single call.

## Scope
Reviewer: Claude Sonnet 5.5. Facet: correctness (readings, allocation, restricted senses, grammar, examples, formation claims) plus scoped coverage. Comprehensibility and consistency/quiz safety were **not reviewed**. The quiz-metadata edits (獲 `quizKunyomi: []`, 爽 exclusions 昭/朗) were checked only for effects on correctness. No native or device acceptance is claimed.

## Verdicts
Correctness and scoped coverage are CLEAN for all 25 shared articles, with limits stated below.

- **Kanji, changed or relevant:**
  - 珠: CLEAN. Gloss narrowed, direct しゅ/じゅ note.
  - 獲: CLEAN. Gloss narrowed.
  - 爽: CLEAN. The 昭 and 朗 glosses in Notes match those cards.
  - 狩 and 猟: CLEAN. "hunting wild animals" is consistent, and 猟師 1554450 is listed.
- **Kanji, unchanged:** 牲, 犠, 猛, 猶 and 獄 are CLEAN. Reused 予 is CLEAN on supplied evidence (see Limits). 暑 is CLEAN: the ショ row is now "on, recognition".
- **Words, changed:**
  - 真珠: CLEAN. "Here 真 is しん and 珠 is じゅ … not しんしゅ; compare 珠算".
  - 犠牲: CLEAN. The new example 多くの人が戦争の犠牲になった is natural and grammatical, and the note says it is not voluntary sacrifice. It matches JMdict 1225450 sense 2, and the dictionary line cites senses 1, 2, 3.
  - 監獄: CLEAN on supplied evidence. Coverage is now supported (see Limits).
  - 狩猟: CLEAN. The title and gloss are narrowed, matching JMdict 1328760.
  - 玉: CLEAN. "bead of an abacus; 珠 is another spelling" matches 1240530 sense 8. The cited senses 1, 8, 10, 16 are correct.
- **Words, unchanged:**
  - 地獄, 潮干狩り, 爽快, 狩場, 猛暑, 猛烈, 猟師, 猶予, 獲得, 獲物 and 珠算 are CLEAN. 猟師 has a single spelling and reading in family 1554450, so nothing is missing.
  - 得る, as reused, is CLEAN. It says 獲る is "particularly for catching game", and the possibility auxiliary stays restricted to 得る (1588760 sense 4).

## Findings (reconciliation of my original findings)
1. **珠 "ball; jewel; coin suffix" (original finding 1): resolved.**
   - The Common words line is now "珠 たま — jewel; pearl; abacus bead (spelling of 玉)".
   - The Notes keep "does not permit replacing the normal spelling of a sports ball or a coin … indiscriminately". The "especially" associations are not turned into exclusivity or rarity.
2. **獲る unqualified "obtain; gain" (original finding 2): resolved.**
   - The gloss is now "obtain; catch (especially game)", matching 1588760 s_inf. No prize or title usage is invented; that sense belongs only to the separate とる entry 2854609.
   - The note about the legitimate alternate とる is accurate. Quiz safety was not reviewed.
3. **Unsourced "voiced じゅ" mechanism (original finding 3): resolved.**
   - The mechanism is gone. The text gives a direct correspondence: 珠 is しゅ in 珠算 and じゅ in 真珠. The シュ row is anchored to 珠算, with 真珠 explicitly flagged "(珠 is じゅ in this word)".
   - Both words are attested (1328790, 1363810).
4. **監獄 versus 刑務所 register (original finding 4): resolved.**
   - The new claim is narrow: the legal umbrella name 監獄 was replaced by 刑事施設. It does not claim the word is archaic, nor that 刑務所 replaced it.
   - It matches the supplied Daijisen observation in `confirm-source-evidence.json`, and the "not a rule … old building" sentence prevents overreach.

No new defect or regression was demonstrated.

## Optional
- 狩る full example sentence, the unexemplified senses (猛烈 s2, 猶予 s2–3, 犠牲 s2/3, 地獄 s4, the 狩り viewing use) and the 猛 prefix entry 2081490 are all unadopted. They remain optional and are not defects.
- 暑 ショ labelling: adopted.
- 爽快 "does not merely mean that something was newly made": unchanged. It is a comprehensibility matter and unassigned.
- Wording polish:
  - 狩, 猟 and 狩場 still say "hunting game" without the gloss that 狩猟 now gives.
  - The 獲 row label "source-only (not quizzed)" sits beside "taught here".
  - "In reporting" in 犠牲 is an unsourced register gloss, though plausible.
  - 犠牲が出る would show the casualty sense more directly than 犠牲になる.
  - 珠算 "サン is voiced to ざん" is descriptive and JMdict-attested; "is read ザン" would parallel the 珠 fix.

## Limits
- **Source access.**
  - The Kanjipedia 予 A3 clause ("③ためらう。「猶予」") and the Daijisen 監獄 observation are the author's fresh reads, supplied in `confirm-source-evidence.json`. I have no independent access.
  - My earlier fetches were denied. My one fresh attempt in this phase (the weblio 監獄 URL) was also denied. I did not retry.
  - I confirmed 予 A3 and 監獄 only against that supplied evidence.
- I did not verify whether ジュ is a listed on-reading of 珠 in KANJIDIC2 or Kanjipedia. The article claims only that 珠 is じゅ in 真珠.
- Example naturalness is my own judgment.
- The full 1233010 family entry, among others, is verified only from my original phase-1 read.
- Comprehensibility and quiz safety, including the 獲 and 爽 metadata edits and reachable fallback choices, are unreviewed.
