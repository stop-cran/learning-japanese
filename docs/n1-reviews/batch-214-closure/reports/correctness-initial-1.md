B214 first independent review — correctness and scoped coverage. Candidate 05b54b300b61b80bfe1e8259706261d1b288e16d, parent 73b48cf3d57f, contentVersion 9043e0eba5a68911. Model: Claude Opus 5.5 (claude-opus-5.5). This was a read-only review: no edits, no publishing, and no other agents or reviewers consulted.

## Result
One actionable defect:
- **F1:** the Digital Daijisen link on the 杜仲茶 card points to a page with no Daijisen section.

Everything else is CLEAN, apart from optional items. The Shin Jigen print claims are only checked indirectly, through the Kanjipedia (Shin Jigen-sourced) なりたち entries.

## Findings

### F1 — words/杜仲茶.md (02-articles-01.txt:276, last line of the article) — medium — confidence high
- **Evidence:** The Dictionary line reads "[Digital Daijisen, とちゅうちゃ](https://kotobank.jp/word/杜仲茶-686935)". That kotobank page has only these sections: 食の医学館, 百科事典マイペディア and 飲み物がわかる辞典. It has no デジタル大辞泉 section.
- **The entry itself does exist.** Daijisen heads とちゅう‐ちゃ【×杜仲茶】 (I confirmed this on Weblio's デジタル大辞泉 index, weblio.jp/content/杜仲茶). It also heads と‐ちゅう【×杜仲】, whose definition mentions brewing the leaves as tea (kotobank 杜仲-583806).
- **Learner consequence:** Following the link to check the source doesn't reach Daijisen. The article's point 4 attribution looks unverified, even though the claim behind it is true.
- **Remedy:** Pick one:
  - (a) Keep the とちゅうちゃ label and point it at a page that actually shows the Daijisen とちゅうちゃ heading, such as https://www.weblio.jp/content/杜仲茶. Weblio is already used as a Daijisen source in 抵.md.
  - (b) Cite "Digital Daijisen, 杜仲" (kotobank 杜仲-583806) and relabel the line to match.
  - Optionally, also keep 686935 and label it with the dictionary it actually contains.
  - Rerun the 15-links check after the change.

## Per-article verdicts (correctness / scoped coverage)
**New kanji (full scope):**
- **杜:** CLEAN / adequate. 7 strokes, radical 木. Readings ト/ズ (トウ per KANJIDIC2) and やまなし/ふさぐ/とじる/もり match Kanjipedia. Shrine-grove sense and 形声 with phonetic 土 match. もり is linked but intentionally not quizzed, consistent with the recognition flag.
- **柊:** CLEAN / adequate. 9 strokes, 木. シュウ/ひいらぎ. 形声 with phonetic 冬 matches Kanjipedia (Shin Jigen) and Jitsū.
- **柾:** CLEAN / adequate. 9 strokes, 木, no on reading, まさ/まさき. Senses (straight grain; Euonymus japonicus) and 会意 木+正 match Kanjipedia. Kanjipedia flags 柾 as a 国字 — see the optional items.
- **梧:** CLEAN / adequate. 11 strokes, ゴ/あおぎり. Kanjipedia confirms both あおぎり and ゴトウ for 梧桐, and 形声 with phonetic 吾. Correctly separates the tree sense from the phonetic use in 抵梧.
- **椰:** CLEAN / adequate. 13 strokes, ヤ/やし, Arecaceae in general. 形声 with phonetic 耶. Matches Kanjipedia and the Daijisen kanji entry.

**New words (full scope):**
- **杜仲茶:** NEEDS FIX (F1) / coverage adequate. JMdict 2153390 "Tochū tea" is correct. Both examples use the headword and are natural.
- **柊:** CLEAN / adequate.
  - JMdict 1922100: sense 1 is holly olive; sense 2 "holly" is flagged as a mistranslation; sense 3 is the ponyfish. The card handles all three correctly.
  - Daijisen has ひいらぎ【柊／疼木】 with the plant and fish senses, plus a separate ひらぎ heading. This matches the card.
  - 柊鰯 and Setsubun are consistent with Daijisen.
- **柾:** CLEAN / adequate. JMdict 1735280 is correct. Daijisen's separate まさ (short for 柾目) and まさき (evergreen hedge shrub) headings are cited accurately.
- **抵梧:** CLEAN / adequate.
  - JMdict 2572440 is dated; noun or suru-verb.
  - Daijisen heads only 牴牾, while Nihon Kokugo Daijiten heads 牴牾・抵梧, exactly as line 103 says.
  - The NDL scans are print evidence for the spelling only (not opened — see Limits). The reading is supported by JMdict and Nihon Kokugo Daijiten.
- **椰子:** CLEAN / adequate. JMdict 1568330: Arecaceae in general, usually kana. Daijisen covers the general sense, usually the coconut palm, and includes date palms. Consistent.

**Retained articles (edit and direct-interaction scope):**
- **仲, 子, 抵, 茶:** CLEAN / adequate. 杜仲茶 under チュウ and チャ, 椰子 under シ, and 抵梧 ていご under テイ are all correct. The 抵 metadata adds 2572440. activatedBaselinePairs is empty, so no new quizzing is activated.
- **words/森:** CLEAN / adequate. The 鎮守の杜 example is supported: Nihon Kokugo Daijiten heads ちんじゅの森（杜）, and JMdict 1362490 sense 2 marks 杜 especially for a shrine grove. The typing hint disambiguates 杜 from 森; the Type check (08) still marks 杜 as Wrong, which is the intended outcome.

## Optional items (not defects)
1. **抵梧 quiz exclusions:** Add 食い違い, which 02-02:99 recommends. Low risk: 08 shows it absent as an article.
2. **森 wording (02-03:199):** "a road sign or an author's choice of 杜 need not designate a different kind of tree" is awkward. Suggested: "杜 on a sign or in a title still means an ordinary grove, often a shrine's."
3. **杜仲茶 examples:**
   - They name the tea in two ways ("hardy rubber tree leaf tea" and "tochū tea"); pick one.
   - "I filled my flask" (02-01:262) overstates 水筒に入れた; "I put cold tochū tea in my water bottle" is closer.
4. **抵梧 examples:** They are modern plain-style sentences, while the article frames the word as older legal prose. Consider a note, or more formal phrasing.
5. **柾:** Could add that it is a 国字 (Kanjipedia, Jitsū); the original Chinese character is a variant of 柩.
6. **杜 distractors:** 社 is a stronger look-alike than 仕.
7. **ひらぎ:** Typing kana ひらぎ for the 柊 card is marked Wrong in 08. It is a real sound-change form (Daijisen heading; JMdict restricts it to 柊). This is outside my facet; noting it for whoever owns the Type check.

## Reads and limits
- **Packet:** Read shared-read-list.json and all its files serially and completely: 00, 01, 02-01/02/03, 03, 04, 05. Also read 07, 08 and 09, and grep-checked 15-links.json and the gate files for specific strings only.
- **Issue:** Read comment 7058679348 (point 4).
- **External sources checked:**
  - kotobank: 杜仲茶-686935, 杜仲-583806, 牴牾-574142, 柾-633988, 柊-608337, 椰子-648204, 椰-647460, 鎮守の森-569966
  - Weblio: 杜仲茶 (Daijisen)
  - Kanjipedia kanji pages: 杜, 柊, 柾, 梧, 椰
- **Not opened:** NDL scans (pid 1366085, 786210) and the Kanjipedia kotoba pages. The print attestation of 抵梧 is therefore UNVERIFIED by me. Shin Jigen print was not consulted; Kanjipedia's Shin Jigen-sourced entries were used as a proxy.
- **Quotations:** Dictionary quotations are kept to headings and short glosses; no dictionary example sentences are quoted.