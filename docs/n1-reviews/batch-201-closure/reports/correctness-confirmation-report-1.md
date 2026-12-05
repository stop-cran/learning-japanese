B201 CORRECTNESS CONFIRMATION — same reviewer; facets: linguistic correctness and scoped coverage, assessed separately

## Snapshot
- Revised: 8097368be793bcc5cae0c26b7385e04311cdb265 (signed, local, unpublished), contentVersion 53b2f55f4b9cc825.
- Initial: 39c357fdff8467546d66eb18c2460b8c25e2408a. Accepted base: 20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3.
- Read in place from b201-confirm-8097368be793. I did not use the mutable checkout.
- Runtime model: Claude Opus 5.5 (claude-opus-5.5).
- Disclosure: my initial run made four overlapping tool calls. This confirmation used exactly one tool call per response, serially.

## Read scope
- **Read in full:** directory listing, overview.txt, learner.diff, articles-01.txt and articles-02.txt (all eight changed articles: kanji 騰 髄 魂 麗 麻; words 沸騰 霊魂 魂), headed-evidence-01.txt, and original-correctness.txt (my own report).
- **Not read:** inventory.json, families-01/02, counterparts-01/02, character-sources-01, source-bindings-01, and the gate, proof, label, render and native files. For the 騰る/騰がる allocation I relied on the immutable initial packet, which I had already read in full (JMdict 1352290 and 1352320, primary-01 line 132). For the new 鬼/魅/醜/佳 claims I relied on the headed sources in headed-evidence.
- **Peer reports:** original-consistency.txt and original-comprehensibility.txt are present in the packet; I did not open them.
- **Not reviewed:** consistency/quiz-safety (distractors, quiz_exclusions, quiz reading eligibility, and the header-only edits in 沸騰/霊魂/魂) and visual comprehensibility.

## Verdicts (revised scope), correctness / scoped coverage
- **kanji/騰.md:** CLEAN / CLEAN.
- **words/沸騰.md:** CLEAN / CLEAN. The body is unchanged; only the header changed.
- **kanji/髄.md, 魂.md, 麗.md, 麻.md:** CLEAN / CLEAN. No regressions found.
- **words/霊魂.md, 魂.md:** CLEAN / CLEAN. Only the headers changed; the bodies are unchanged and were re-read.
- Initial verdicts for the unchanged 15 articles carry forward as before.

## Dispositions of my original findings
**F1 — RESOLVED.** kanji/騰.md now handles the reading あがる correctly.
- **Reading row (line 37):** It now lists both financial あがる spellings: 騰がる (rare, in the 上がる family) and 騰る (あがる), "occasionally for rises in prices or pay". This matches JMdict 1352290: 騰がる is a rarely-used kanji form, and sense 6 notes "occ. as 騰る in ref. to money".
- **Sound allocation (Notes, line 49):** It is now exact. In 騰がる, 騰 writes あ; in 騰る, 騰 writes あが and only る is kana. It also states that 騰る can read のぼる.
- **Removed claim:** The old false rule that the dot boundary is not a real spelling is gone.
- **Scope of the rewrite:** It does not overextend. "Keep ordinary 上がる for everyday writing" introduces no ban on 騰る.
- **Other changes:** The reworded 騰げる note ("search-only… price-raising sense of 上げる") matches JMdict 1352320, where 騰げる is a search-only form and sense 3 has s_inf "occ. 騰げる in ref. to price".

**F2 — WITHDRAWN.** The exact predicate example 株価が沸騰する is in the headed Digital Daijisen entry ふっ‐とう【沸騰】, sense 3.
- **Source:** Kotobank, https://kotobank.jp/word/%E6%B2%B8%E9%A8%B0-125255. The example is at prepared line 7 of the original 1–38 inspection, and the writer re-fetched the canonical URL to recheck it.
- **What this settles:** The example is dictionary-attested and natural; my doubt about naturalness is answered. Whether it is the frequent or default phrasing, compared with 株価が高騰する, remains unmeasured. The article does not claim it is the default, so that question raises no defect.
- **Evidence limit:** This is writer-supplied evidence. I did not fetch it myself.

**O1 — RESOLVED.** The rare 騰がる item was removed from "Common words", and the spelling remains in the Readings table.

**O2 — OPTIONAL, not adopted; acceptable.** The 沸騰 excitement/debate sense still has no example. It is stated in Meaning and covered by "The figurative senses…", so this is not a defect.

**O3 — OPTIONAL, not adopted; acceptable.** 御魂 remains the only たま example. 魂消る was never verified by me, so the suggestion carries no correctness weight.

## Regression check of the other revised explanations (no findings)
- **髄 (なずき note):** "archaic なずき can mean brain, skull or head; written 脳 or 髄" matches JMdict 2665990 (archaic; brain/skull/head; 脳 and 髄 spellings). The note correctly says it is not quizzed and points to 脳 (のう) for ordinary "brain".
- **魂:**
  - "鬼 can also mean a dead person's soul" is supported by Kanjipedia 鬼, sense 2 (死者のたましい).
  - "魅 can mean a supernatural spirit" is supported by Daijisen み【魅】, sense 1 (もののけ).
  - "These meanings overlap with 魂 even though their main meanings differ" is accurately hedged.
  - The shape notes are correct: 醜 = 酉 + 鬼; 雲 = 雨 over 云, with no 鬼.
  - 醜 is not claimed to have a spirit meaning, which matches Kanjipedia 醜.
- **麗:**
  - Removing the priority-tag wording loses no needed fact.
  - "Not quizzing うるわしい and うららか… does not mean… rare" avoids inferring commonness from absence.
  - "usually written うららか" matches JMdict 2036250 (uk).
  - 佳 as a beauty-overlap item is supported by Daijisen か【佳】, sense 1.
- **麻:**
  - The マア row ("the source dictionary writes that long sound as マア"; long マー in 麻雀 and 麻婆) is accurate and still bounded.
  - "しびれる ('become numb')" is supported by Kanjipedia 麻, sense 2.
  - バ, しびれる, お and そ are correctly framed as recognition readings, not practice readings.
  - Dropping the 麻婆 spec2 commentary removes no needed fact.

## Limits
- All dictionary, Kanjipedia, Kotobank and Weblio content is supplied packet evidence. I did no fresh external retrieval.
- Headed inspections are partial; their extents are as recorded.
- There is no native-speaker, Android, device or font acceptance. Hashes, gates, tests and lint were not used as linguistic acceptance.
- I did not read the supplied families or counterparts in this confirmation (see Read scope).
- No peer reports or author decision records were read.
- Line numbers refer to the revised kanji/騰.md: the Readings row is line 37 and the Notes allocation is line 49, after the Common words line was removed.