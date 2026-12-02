**Snapshot:** 928316385de748adf93e4b2d4ac64ba32b3087c2. This is the clean committed candidate; its base is 0a074eef.

**Scope:**
- One blind, read-only reviewer: Claude Sonnet 5.5 (model ID `claude-sonnet-5.5`). No model ranking is claimed.
- Facets reviewed: correctness and scoped coverage only.
- Articles reviewed:
  - the 10 new kanji
  - the 18 new words
  - 厚い, 極める, 個所 and ねばねば in full
  - the 19 other changed kanji cards, by diff only
- Comprehensibility and consistency/quiz safety are not reviewed.
- Line numbers count the front-matter `---` as line 1.

**Verdicts (correctness / scoped coverage)**
- **Kanji**
  - 窃, 窒, 窮, 窯, 箇, 簿, 粘, 粛: CLEAN / CLEAN.
  - 篤: CLEAN / CLEAN, with minor F3.
  - 竜: NEEDS FIX / NEEDS FIX (F1). Its "radical 117 vs Kanjipedia 212" claim is UNVERIFIED.
- **Words**
  - 危篤: CLEAN / CLEAN. JMdict 1218680 is a noun plus no-adjective, which matches "not a model for 危篤な".
  - 厳粛: CLEAN / CLEAN. 1262670 is adjectival-noun only; senses 1–2 are used correctly.
  - 名簿: CLEAN / CLEAN. 1531830 め いぼ is kept separate from the archaic みょうぶ 2639540.
  - 帳簿, 窒素, 窮地, 篤志家, 粘る, 粘土, 自粛, 竜巻, 恐竜: CLEAN / CLEAN.
  - 窃盗: CLEAN / CLEAN. 1386110 is a transitive suru-verb.
  - 窒息: CLEAN / CLEAN. 1422540 is intransitive.
  - 窮屈: CLEAN / CLEAN. Senses 1 and 3 are taught, and senses 2 and 4 are acknowledged.
  - 窯, 窯業: CLEAN / CLEAN. The glass and cement remarks rest on Kanjipedia pages I could not open (see Limits).
  - 竜: NEEDS FIX / NEEDS FIX (F1).
- **Reused**
  - 厚い: UNVERIFIED (one example, F2) / CLEAN. The stagk handling matches 1275320 (sense 3 is 篤い-only, senses 1 and 4 are 厚い-only, sense 2 is shared).
  - 極める: CLEAN / CLEAN. 窮める is rare and limited to senses 1–2 (sense 3 is stagk 極める), and 究める 2860220 and きめる 1254180 are kept separate.
  - 個所: CLEAN / CLEAN. 1590250 matches the noun/counter split and the さんかしょ note.
  - ねばねば: CLEAN / CLEAN. 1600180 lists 粘々 and 粘粘 as rare spellings.
- **Other changed kanji cards** (個, 危, 厚, 厳, 名, 土, 地, 家, 屈, 巻, 帳, 志, 恐, 息, 所, 業, 盗, 素, 自): CLEAN / CLEAN for the added lines. Each added compound uses the reading its card teaches.

**Findings**

**F1. Major. Correctness (reading allocation, natural examples) and scoped coverage.**
- **Where:**
  - `words/竜.md` lines 3, 11, 15, 17–18 and 24
  - `kanji/竜.md` lines 32, 34, 40 and 47
  - `words/恐竜.md` line 28
- **Claim:** The standalone word 竜 is taught as たつ. Two invented sentences are glossed with it: 「かべにおおきな**たつ**のえがある」 and 「このものがたりには**たつ**がとうじょうする」. Line 24 says to "use the complete word and sense to choose a reading", but never says which reading plain 竜 normally takes.
- **Evidence:**
  - JMdict 1629170 lists りゅう, たつ and りょう. Only りゅう has priority tags (news1, nf04).
  - Senses 1 and 2 are unrestricted, so たつ is a documented reading. The rubric says another reading does not invalidate it.
  - Standalone dragon 竜 in ordinary modern prose is read りゅう. This is my linguistic knowledge. Inside the packet, only the priority tags and the 恐竜 (りゅう) versus 竜巻 (たつ) split support it.
- **Impact:** Learners are trained to read an ordinary 竜 as たつ. The sentences model a reading Japanese readers would not use. The 竜 article never says which reading applies alone or in compounds such as 竜宮 and 竜王.
- **Remedy:**
  - Make the word card りゅう (kango). Keep たつ through 竜巻; the card's `quizKunyomi: [たつ]` stays supportable that way.
  - Or, if たつ stays, drop the invented standalone sentences and state plainly that plain 竜 is normally りゅう.
  - Update the kanji-card lines and the 恐竜 line to match.
- **Confidence:** High on the priority tags, medium-high on the naturalness judgment.

**F2. Minor. UNVERIFIED. `words/厚い.md` line 23.**
- **Claim:** "友情に篤い (ゆうじょうにあつい) describes devotion to one's friends."
- **Problem:** This is an invented collocation on a rare spelling. JMdict sense 2 supports 篤い for warmth, not this phrase. I could not open the cited Kanjipedia 篤い page.
- **Remedy:** Use an expression the cited entry quotes, or mark the phrase as illustrative.
- **Confidence:** Low to medium.

**F3. Minor. `kanji/篤.md` line 38.**
- **Claim:** 篤い is listed under "Common words", but line 32 says source-only. JMdict's 篤い spelling has no priority tag.
- **Remedy:** Add "(rare spelling; recognition)", as the 窮める and 粘々 entries do.
- **Confidence:** Medium.

**Optional**
- `kanji/粛.md`: "simplified character" would be clearer as "modern (shinjitai) form".
- `words/帳簿.md`: the related entry 2639540 is the historical 名簿 みょうぶ entry, which the article never discusses.

**Limits**
- Web fetches of Kanjipedia and SLJFAQ were denied. I did not open these claims, all of which are source-only or secondary:
  - 窃む, 窃かに and 粛む
  - 窯 and 窯業 reaching glass and cement
  - リン for 竜, ホ for 簿, デン for 粘, and ふさがる for 窒
  - the 竜 radical conflict (117 vs 212)
- JMdict was checked only against the supplied family extracts.
- I only sampled the meaning-label files (`labels-1` only) and did not inspect the cutoff/reach files.
- `gate-reading_options` ends "3 problem(s)" (ぐう, りん, でん). `gate-reading_exposure` reports 0 production hits, and the simulation shows only curated options being drawn. I did not adjudicate this; it belongs to the consistency facet.
- No native-speaker or device verification was done.
