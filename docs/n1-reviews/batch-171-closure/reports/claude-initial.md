**Snapshot:** 7ec982034f0d9b1e8add4c90f83921eb867cc336, as packaged. Line numbers are packet-file lines (line 1 is the `FILE …` header). Where I could not count lines, I quote the passage.

**Scope:** I reviewed correctness and scoped coverage only. Comprehensibility and consistency/quiz-safety were not assigned and are not reviewed.
- Reviewer: one reviewer, Claude Sonnet 5.5 (model ID: claude-sonnet-5.5), no sub-reviewers.
- Files read in full: snapshot, rubric, format, all 10 kanji cards, all 10 word articles, changed.txt, reused-1/2, sources-1, primary-1, families-1–5, labels-1 and gate-reading_exposure-1.
- Files partly read: inventory.json (first 60 lines) and comparison-1 (lines 1–80).
- Files not read: comparison-2–10, labels-2, quiz-1/2, the other gate files and gate-reading_exposure-2.

**Verdicts** (correctness / scoped coverage)
- **Kanji 戒, 戯, 扉, 扶, 抄, 抑, 披, 抹, 露:** CLEAN / CLEAN. Readings, stroke counts, radicals, kun/on allocation and restricted senses match the packet's JMdict entries.
- **Kanji 把:** UNVERIFIED (F2) / CLEAN.
- **Word 戯曲:** UNVERIFIED (F1) / CLEAN.
- **Words 扉, 扶養, 抄本, 把握, 抑制, 披露, 暴露, 警戒:** CLEAN / CLEAN. I checked readings, particles, passive and transitive use, translations, and the sentence-level use of 扶養家族, 戸籍謄本/抄本, 披露宴 and 曝露.
- **Word 抹茶:** CLEAN / CLEAN. I could not re-read the Daijisen 抹 citation, but the powder sense is corroborated by the packet's Kanjipedia こな and JMdict 末茶.
- **Reused 制, 茶, 警, 養, 暴, 悪戯:** CLEAN / CLEAN.
- **Reused 握:** CLEAN / CLEAN.
- **Reused 曲:** CLEAN / CLEAN (optional O6).
- **Reused 本:** CLEAN / CLEAN (F3 is a minor citation mismatch).

**Findings**
- **F1 — minor, unresolved claim (correctness).**
  - Where: words-戯曲.md L23: "曲 here has the sense of a script, not its familiar musical-piece meaning: Digital Daijisen, 曲 explicitly lists 戯曲 under that sense."
  - Impact: this is the whole kanji-contribution explanation. JMdict 1225010 sense 2 is "Chinese opera", where 曲 is a song or lyric form. "Not its familiar musical-piece meaning" may over-flatten that.
  - Remedy: record the exact Daijisen sense number and wording, or hedge to "a dramatic composition".
  - Evidence: I could not read the Daijisen page (see Limits). Confidence low–medium.
- **F2 — minor, unresolved claim (correctness).**
  - Where: kanji-把.md L43: "the standard-use table notes 一把 ワ, 三把 バ and 十把 パ".
  - What is supported: JMdict 1607320 supports the counter 把 as わ/ば/ぱ, and 1165640 supports 一把 いちわ.
  - What is not supported: the claim about what the Joyo table itself notes. I could not access the PDF.
  - Remedy: confirm the page and exact wording. "十把 パ" may be clearer as 十把 じっぱ. Confidence unknown.
- **F3 — minor, demonstrated (source record).**
  - Where: the reused 本 card's new `Metadata: Word pairs` line cites JMdict 1755110 for the existing "山本 やまもと (surname)" row.
  - Evidence: entry 1755110 (山元/山下/山本) glosses only "foot/base of a mountain; mine; owner of a mountain", with no surname sense.
  - Impact: the word/reading pair is attested, but the entry does not support the "surname" label.
  - Remedy: cite a name dictionary, or drop or qualify the surname example. Confidence medium–high.

**Optional**
- **O1:** 戒 L24 says it "appears in words about rules or precepts" but gives no example. KANJIDIC2 lists "commandment" and JMdict 1609250 sense 2 lists "commandment; precept". A short example such as 戒律 would anchor it.
- **O2:** 露 could mention that 露 abbreviates Russia (JMdict 1147330, e.g. 日露) and the あらわ form (1560080). Both are attested in the gate output and absent from the card.
- **O3:** 抄本 L19 ("これは長い物語の一部だけを書き写した抄本だ。") is a self-defining sentence, not an attested use. L31 hedges 戸籍抄本 well. A note on the official name for computerised registers (個人事項証明書) is unverified by me and optional.
- **O4:** 抑 omits そもそも (JMdict 1006950, usually kana) and 披 omits ひら.く (Kanjipedia). Both are outside the frozen metadata and not required.
- **O5:** The 扉 card lists 開扉 (JMdict 1202900) as a "Typical word". It is dictionary-attested but rare.
- **O6:** The reused 曲 card still says "Learn two practical branches" yet now lists 戯曲 with no explanation of 曲's role in it.
- **O7 (outside my facet):** In the reused 握 card, the inserted "Word pairs" line splits the KANJIDIC2 link from its "2026-11-02 snapshot." text. That date now reads as detached from KANJIDIC2.
- **O8 (outside my facet):** words-披露.md L23, "Read ヒ + ロウ, not ひろ", is hard to parse because ひろう itself begins with ひろ.

**Limits**
- web_fetch was denied for weblio.jp (曲) and bunka.go.jp (Joyo PDF), with no interactive approval available. I read no Daijisen or Joyo pages and no live JMdict, so F1 and F2 stay unresolved.
- The following depend on the author's reading of Daijisen and Kanjipedia, plus packet-file corroboration where noted:
  - 抄's "copying and papermaking" (consistent with the packet's Kanjipedia す.く listing).
  - 扉's "door panel, including one of a pair of doors" (not in JMdict 1483380).
  - Daijisen/Kanjipedia citations and entry IDs.
- I checked the readings, senses and restrictions against the packet's complete JMdict families. I did not verify the KANJIDIC2 or Kanjipedia source records themselves, only the packet's extracts.
- I did not compute inventory hashes. I did not assess quiz safety, navigation, link existence, manifest integration or comprehensibility. I do not claim native-speaker or device verification.
