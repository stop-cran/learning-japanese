Snapshot: 41d1a977a99ec19435412d9df51003915df24b1c
Model: Claude Opus 5.5 (claude-opus-5.5)

B232 R3 delta recheck: correctness and scoped coverage (base 6735099a5976ee409abd097dccb1c2ccdbb5d859; prior r2 a4f584ffc1bde27c3be4d705d3015ba09f09c8d6)

Verdict: all 11 paths are CLEAN for both correctness and scoped coverage. No new actionable findings. Two optional suggestions follow.

## Reconciliation of R2 items

- **F1 (衿: Shinjigen names 金 or 今) — RESOLVED.**
  - revision-sources shortClause from the Kanjipedia capture 9ce55d75…: Shinjigen's formation text calls 衿 a sound-and-meaning compound of 衣 with 金 (キム) as the sound element, or alternatively 今 (キム). Naming both is therefore the source's own wording. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - The added variant-form explanation is supported by 字通 gaiji 118de5 (衤 + 金), which 名義抄 pairs with 衿 (06 jitsuGaiji).
  - The 字通 sentence ("takes 今 as the sound element") still matches 06 (声符は今).
- **G1 (半襟 unsourced) — RESOLVED.**
  - The weblio capture 80625cf6… (URL 半衿) heads はん‐えり【半襟】, both in 06 supplementaryWordHeadings and in the shortClause.
  - JMdict 1479200 (半襟/はんえり) is present in jmdict-entries.xml.
  - "the spelling Digital Daijisen uses as its heading" is accurate.
- **G2 (えりくび) — RESOLVED.** No text change was needed. The shortClause in the same Kanjipedia 衿 capture gives えりくび among the meanings of 衿, next to the collar of a garment. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **G3 (あららぎ in Daijisen) — RESOLVED.** No text change was needed. The shortClause in weblio 蘭 2727fb05… gives あららぎ two senses: another name of イチイ, the yew, and an old name of ノビル, the wild onion. JMdict 2448060 agrees (yew, plus archaic 野蒜). [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- **Optional 石蕗 — resolved (applied).** "石 is not read つわ on its own" is supported by JMdict 2060110, which marks つわぶき as gikun.
- **Optional はせを — resolved (applied).** The shortClause says that in the heading はせお, せを is an old way of writing しょう (蕉), and refers the reader to ばしょう (芭蕉); 06 has the heading は‐せお〔‐セヲ〕. The card's wording follows Daijisen closely. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - I raised a concern before reading the clause, that the standard historical kana for 蕉 is セウ. I withdraw it: the card says "an old way", not "the", and Daijisen says exactly this.
- **Optional "a 蘭 word card" — resolved (applied).**
- **Optional quiz-internals notes on 蘭/衿 — kept. I accept this.**
  - The base precedent (茅, 茜, 菫) makes the notes consistent house style.
  - The notes explain why a reading prompt is missing, and the collision provenance in 06 supports them.
- **Optional ラン katakana note — declined. I accept the decline.**
  - JMdict 1549430 gives ラン as re_nokanji with spec1 and no uk tag. That supports recognition, but not a frequency claim such as "often written ラン".
  - No packet source states the frequency, and the card does not need the note.
- **Optional 音訳字 wording — resolved (applied).** "In spellings of foreign words, such as the country name 阿蘭陀" matches Daijisen's 梵語や外国語の音訳字 and 阿蘭陀(オランダ) (06 supplementary 蘭 subentry 3).

## Regression check of 08-article-delta.diff (every hunk)

- **kanji/蕉.md (~L45), 集 look-alike:** correct. 集 is 隹 over 木, with no 艹; 焦 is 隹 over 灬; 蕉 is 艹 over 焦. This is a structural statement, not a sourced claim, and introduces no regression.
- **kanji/蘭.md**
  - **~L24, Meaning:** supported, as above. The rest of the paragraph is unchanged and still matches JMdict 1035520 (ateji and rarely used kanji form; オランダ uk).
  - **~L46, Notes:** a wording-only change, and correct: JMdict 2647530 is 卵 らん (zoology, ovum).
  - **~L54, Metadata:** adds 1002690. That entry is お盆/おぼん "Obon", so it is an appropriate citation for the お盆 the card links in the ラ row. No new unsupported claim.
- **kanji/衿.md**
  - **~L25, Meaning:** supported (F1).
  - **~L41, Common words:** supported (G1).
  - **~L51, Metadata:** adds the Daijisen 半襟 link and JMdict 1479200; both are supported. See optional O1 on the link label.
- **words/芭蕉.md**
  - **~L15, Meaning pointer:** "芭蕉 is also the name of a famous haiku poet". This is supported by 松尾芭蕉 in Daijisen (江戸前期の俳人, 芭蕉は俳号), and Distinctive meaning already says "haiku name", so the slight looseness of "name" is covered.
  - **~L30, Distinctive meaning:** the はせお/はせを sentence is supported by the clause above. "In the spelling exercise, write 芭蕉." is consistent with JMdict 1471550, which has a single kanji form, and with the card's spelling target.
  - The 場所 contrast is unchanged and correct.
- **words/蕗.md**
  - **L8, typing_hint "路 under 艹; not 苳 or 款冬":** correct. JMdict 1500170 lists 苳 and 款冬 as kanji forms of ふき, and the stroke description of 蕗 is accurate. The hint shows only on the Type cases and does not change grades. See optional O2.
  - **~L31, 石蕗 sentence:** supported by JMdict 2060110 (gikun).

No regressions found. No new claim is unsupported.

The six byte-identical scopes (kanji/蔦, kanji/蕗, words/蔦, words/蘭学, kanji/学, words/襟) are confirmed by 09-revision-bindings and by the 01 bindings. My R2 CLEAN verdicts carry over unchanged. 03-retained.diff and 04-declarations.json (reading allocation, withdrawn 蘭 probe, exclusions) are unchanged from r2 as read.

## Verdicts (correctness / scoped coverage)

| # | Path | Correctness | Scoped coverage | Note |
|---|------|-------------|-----------------|------|
| 1 | kanji/蔦.md | CLEAN | CLEAN | unchanged |
| 2 | kanji/蕉.md | CLEAN | CLEAN | |
| 3 | kanji/蕗.md | CLEAN | CLEAN | unchanged |
| 4 | kanji/蘭.md | CLEAN | CLEAN | |
| 5 | kanji/衿.md | CLEAN | CLEAN | F1 is resolved, so this moves up from R2's NEEDS FIX (low) |
| 6 | words/蔦.md | CLEAN | CLEAN | unchanged |
| 7 | words/芭蕉.md | CLEAN | CLEAN | |
| 8 | words/蕗.md | CLEAN | CLEAN | |
| 9 | words/蘭学.md | CLEAN | CLEAN | unchanged |
| 10 | kanji/学.md (changed passages / direct interactions) | CLEAN | CLEAN | unchanged |
| 11 | words/襟.md (changed passages / えり support for 衿) | CLEAN | CLEAN | unchanged |

## New actionable findings

None.

## Optional suggestions (non-blocking)

- **O1 — kanji/衿.md Metadata (~L51).** The link label is "Digital Daijisen, 半襟", but the URL is weblio.jp/content/半衿.
  - The 半衿 page does resolve to the Daijisen 【半襟】 entry, so the citation is valid.
  - For a reader who checks the link, a label such as "[Digital Daijisen, 半衿 (heading 半襟)]" or "[Digital Daijisen, はんえり]" would match the URL better.
  - Cosmetic only. Confidence that it is harmless: high.
- **O2 — words/蕗.md typing_hint (L8).** JMdict 1500170 also lists 菜蕗 as a spelling of ふき, and Daijisen and Kanjipedia list it too.
  - 菜蕗 contains the correct character, so a learner is less likely to type it than 苳 or 款冬.
  - If the Type task also grades 菜蕗 Wrong, consider "not 菜蕗, 苳 or 款冬". Otherwise leave the hint as is.
  - I cannot see how the Type task grades 菜蕗, so this is not a finding.

## Exact material read

- **F\b232-41d1a977a99e-blind\** (one direct view each, full contents):
  - Before the context summary: shared-read-list.json, 01-snapshot.json, 02-articles-01.txt, 02-articles-02.txt, 02-articles-03.txt, 02-articles-04.txt, 03-retained.diff, 04-declarations.json.
  - After it, in order: 05-relevant-families-01.xml (whole file), 05-relevant-families-02.xml (whole file), 06-publisher-evidence.json (whole file, forced large read), 08-article-delta.diff (whole file), 09-revision-bindings.json (whole file).
- **F\b232-41d1a977a99e-delta-evidence\:** revision-sources.json (whole), then jmdict-entries.xml (whole; entries 1002690, 1479200, 1902370, 2060110, 1500170, 2448060).

## Limits

- No live pages were consulted this round. All publisher evidence is the packet's publisher notes: the ledger rows, heading rows and the short clauses in revision-sources, which are tied to capture hashes. I did not read the live dictionary entries or the full captures.
- The r2 material that is unchanged was not re-derived beyond confirming that the hashes and bindings are identical.
- No Git, commands, edits, other agents or other reports were used.
- My context was compacted mid-review. I reviewed the r3 article texts (02-*) and 03/04 before the compaction, and re-verified each change against the exact diff (08) afterwards.