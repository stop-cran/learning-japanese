# Snapshot
b4a04a61402e984d4002d4b7d054ab9ad4832148. Reviewer: Claude Sonnet 5.5 (claude-sonnet-5.5), blind and read-only.

# Scope
- **Facet:** correctness plus scoped coverage. This covers readings, allocation, restricted senses, constructions, examples, formation claims and coverage.
- **Not reviewed:** comprehensibility and consistency/quiz safety.
- **Read:** snapshot, rubric and format; all 30 sample files; changed-1/2; reused-1/2/3; primary-1/2; families-1–10; sources-members; quiz-readingDispositions, quiz-wordQuizAudit and quiz-requiredReciprocalPairs.
- **Skimmed only:** labels-1 and labels-8.

# Verdicts
| Article(s) | Correctness | Coverage |
|---|---|---|
| kanji 羅 翁 耐 聖 聴 肖 肝 肢 肥 | CLEAN against JMdict/KANJIDIC. The Kanjipedia-only claims (including 聴 ゆる.す) are UNVERIFIED, see U1. | CLEAN |
| kanji 肪 | CLEAN for ボウ and 脂肪. The Kanjipedia ホウ/あぶら note is UNVERIFIED. | CLEAN |
| words 網羅 羅列 翁 忍耐 耐震 聖書 神聖 聴覚 肖像 肝 肝心 肝臓 肥える 肥やし 肥やす 肥料 脂肪 選択肢 四肢 | CLEAN | CLEAN |
| words 視聴 | NEEDS FIX (F2, low) | CLEAN |
| reused/changed: 像 列 四 心 忍 択 料 書 神 網 聞 脂 臓 視 覚 選 震, words たえる 太る 聞く | CLEAN (added lines only) | CLEAN |
| reused kanji/太.md | NEEDS FIX (F1) | CLEAN |

I checked these against the pinned JMdict entries:
- **肝:** たん is restricted to 胆. The "crux" sense is limited to きも/キモ.
- **翁:** the suffix sense is limited to おう.
- **肥る:** the only rare form is 肥る.
- **聞く:** the 聴く senses.
- **聴す:** it is a search-only form under 許す.
- **視聴:** してい is marked obsolete.
- **聖人:** しょうにん is a separate entry.
- **足:** the 肢 sense.

# Findings
**F1. Defect, moderate. Correctness. reused-1.txt, `kanji/太.md`, Common words, third bullet (line ≈38 counting the FILE label as line 1); same line in changed-1.txt.**
- **Claim:** `- [太る](../words/太る.md) ふとる — gain weight (rare recognition spelling)`.
- **Impact:** this labels the primary spelling 太る as rare, so a learner would wrongly discount a core N3 word.
- **Contradictions:** the card's own Readings table lists ふと.る as a normal reading, and the Meaning section treats 太る as ordinary.
- **Evidence:** JMdict 1408220 has 太る as the main spelling. Only 肥る carries "rarely used kanji form". The wording looks copied from the 肥 card.
- **Remedy:** drop the label, or write "肥る is a rare spelling; see 肥".
- **Confidence:** high.

**F2. Defect, low. Correctness. words/視聴.md, Synonyms and antonyms paragraph (line ≈29).**
- **Claim:** "試聴 (しちょう) is a different spelling for listening to try or preview…".
- **Impact:** this reads as an orthographic variant of 視聴.
- **Evidence:** 試聴 is a separate JMdict entry, 1312520, with the same reading. The article's own entry list includes it.
- **Remedy:** say "a different word with the same reading".
- **Confidence:** high.

**Unresolved**
- **U1, low:** I could not fetch Kanjipedia (permission denied), so these claims are unchecked. JMdict itself supports only "permit", via the "occ. written 聴す" note under 許す (1232870).
  - 肪 ホウ/あぶら.
  - The 聴 ゆる.す gloss "hear or grant a request" (quiz-readingDispositions).
  - The 羅 kun header omission.
  - The 翁 Noh-mask sense.
  - The 肖 and 肢 notes.

# Optional
- **聖書:** 経典 is framed as Buddhist scriptures, but JMdict 1251620 also glosses it "scriptures (Bible, Koran, etc.)".
- **肥やし:** the pattern note "Nを肥やしにする" does not match the example 「…自分の肥やしにしたい」 (も, 自分の).
- **肥える:** 「猫が少し肥えた」 is dictionary-supported but 太った is more natural.
- **耐震:** both examples use compounds (耐震性, 耐震工事). The bare adj-no use (耐震の…) is not shown, and 耐震工事 is not in the JMdict pin.
- **忍耐:** no example shows a vt construction such as 忍耐を要する.
- **羅列:** a "mere listing" nuance could be stronger.
- **四肢:** the "not four separate fingers" phrasing is unclear (a comprehensibility issue).
- **quiz-readingDispositions:** the 肝 カン reason text is about 肝心 and 心's voicing, not about 肝's カン allocation.

# Limits
- JMdict evidence comes from the packet pins, not fresh fetches.
- Strokes, radicals and grades were checked only for consistency with sources-members, not externally.
- Mnemonic and shape claims were judged for plausibility.
- I did not inspect quiz answer labels, excluded pairs, reachable fallbacks or reverse choices for these items.
- The gate, meaning, comparison, sources-strokeEvidence, b187 and reading-option/exposure files were not read.
- No native-speaker or device verification, and no model ranking.
