**Snapshot:** 5e5aa3476b37e5464d649ecbb3e72e133636a4a0, per snapshot.txt. I did not check for uncommitted changes myself. This is a read-only review of the supplied packet.

**Scope:** One reviewer, Claude Sonnet 5.5 (self-reported), on two facets: **correctness** and **scoped coverage**. The comprehensibility and consistency/quiz facets are not reviewed.
- 10 kanji cards: 枠 枢 某 核 栽 桟 棄 棟 棺 楼.
- 11 word articles: 中枢 廃棄 枠 某 核 栽培 桟橋 棟 棺 病棟 鐘楼.
- Reused edits from changed.txt and reused-1.txt: kanji 中 培 廃 橋 病 鐘, and word 捨てる.
- Evidence read: the primary, families, sources, external, external-exception, comparison and word-reading-targets files.
- Comparison articles were context only.

**Verdicts** (correctness / scoped coverage; comprehensibility not reviewed):
- Kanji 枠, 枢, 某, 核, 栽, 桟, 棄, 棟, 棺, 楼: CLEAN / CLEAN. Readings, source-only rows, 棺 かん/ひつぎ vs きゅう, 枢 とぼそ vs からくり, 桟 かけはし, and 棟 むな-/棟木 all match JMdict and the frozen metadata.
- Words 中枢 (1424660, senses 1–2), 廃棄 (1472030, 1–2), 枠 (1562610, 1–3), 核 (1205510, 2/4/5), 棟 (むね 1448350; とう 1448340), 病棟 (1490400), 棺 (1955980), 鐘楼 (1352040; しょうろう/しゅろう): CLEAN / CLEAN.
- 某 (1519700): CLEAN / CLEAN. The first-person ぼう sense 2 is correctly kept out of the taught prefix use.
- 栽培 (1294910, one sense): CLEAN / CLEAN. The aquaculture mention is a Daijisen-only claim; see Optional and Limits.
- **桟橋 (1303650): UNVERIFIED / CLEAN.** See the finding below.
- Reused edits (中 培 廃 橋 病 鐘 捨てる): CLEAN / CLEAN. The changes are additive links and metadata, and the 鐘 row for 鐘楼 matches 1352040.

**Findings:**
1. **Minor · correctness (allocation / restricted sense) · UNVERIFIED · words/桟橋.md, "Distinctive meaning", about line 32 (my count; the viewer showed no line numbers).**
   - **Claim:** "The dictionary also recognizes さんきょう for 桟橋 … Another sense concerns a sloping temporary construction walkway." The footer cites only JMdict 1303650, "sense 1".
   - **Evidence:**
     - JMdict 1303650 has one sense (wharf/pier/jetty), and さんばし and さんきょう are both unrestricted readings of it.
     - The construction-walkway sense is not in JMdict. It rests only on external-1.txt, where the author reports that Daijisen has two separate headings, さん‐ばし【桟橋】 and さん‐きょう【桟橋】.
   - **Impact:** The article never says which reading carries the walkway sense or that the claim comes from Daijisen. A learner can read さんきょう as just a variant of the pier word, with the walkway as a second sense of the same word. That is likely wrong if Daijisen's headings are distinct. kanji/桟.md Notes bullet 2 ("The alternative さんきょう uses キョウ for 橋") is a correct reading analysis under JMdict.
   - **Remedy:** Say that JMdict lists さんきょう as a variant reading of the pier entry. Say that Daijisen has a separate さんきょう entry for the sloping construction plank. Cite Daijisen for that sense, or drop the "another sense" sentence.
   - **Confidence:** Moderate that the wording is imprecise. Low on the Daijisen sense itself, because I could not fetch Weblio.

**Optional:**
- 中枢: the English gloss "nerve center" is idiomatic. The second example illustrates the compound 中枢神経系 (reading correct), not standalone 中枢 sense 2.
- 栽培: name or qualify the Daijisen-only aquaculture use, since JMdict has a single sense.
- 某: mention that JMdict 1519700 also lists the archaic "I" sense under ぼう, as a pronoun (sense 2).
- Kanji cards: Kanjipedia outside-table readings are not mentioned (枢 かなめ, 桟 たな, 棟 かしら, 楼 やぐら). 栽's mnemonic is vague. 楼's note that 数 "shares part of the right-hand outline" is ambiguous, since 娄 is 数's left component. Whether 枠's mnemonic should say 卆 rather than 九/十 is optional. It is already labelled a modern-shape mnemonic, not etymology.

**Limits:**
- web_fetch of Weblio and Jisho was denied, so no fresh public-dictionary checks were possible.
- All Daijisen and Kanjipedia claims rest on the author's observations in external-1.txt, not on my own reading of those entries.
- JMdict conclusions come from the supplied primary and families extracts, not a live lookup.
- Quiz, label, port and manifest material was only skimmed and is not assessed (labels-1/-2, quiz-1/-2, word-reading-proof-1, local-proofs.json, manifest-delta-1).
- Not read: gate-*, native builder, port and meaning files, reverse-*, other manifest-* files, and inventory.json.
- This is not native-speaker, device or Android verification, and I make no model ranking.
