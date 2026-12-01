# Snapshot

Snapshot `dc3e6fc52425675cde4a7d0988366d3dfa035d3a` (base `ca64fc01…`). The packet's `local-proofs.json` reports no new-article lint errors. Line numbers below are packet-file lines, with the `FILE` header counted as line 1.

# Scope

- **Facet:** correctness and scoped coverage only. That covers readings, allocation, restricted senses, grammar, examples, formation claims and coverage.
- **Articles:** 10 new kanji, 8 new words, and the 10 reused articles' changes (`changed.txt`, `reused-1`, `reused-2`).
- **Evidence read:** the JMdict families, `primary-1`, `sources-1` (KANJIDIC2/Kanjipedia), `external-1`, `external-exception-1`, the reading and meaning proofs, `comparison-1/2` and `local-proofs.json`.
- **Not reviewed:** quiz safety, consistency, manifests, native builders and comprehensibility.

# Verdicts

Correctness is CLEAN for every article below unless noted. No established factual or reading error was found.

**Kanji**
- **槽:** CLEAN. The ふね/そう restriction matches JMdict 1602800. Sense 2 (tank/trough) is unrestricted, and senses 1 and 3 are `stagk` 船/舟.
- **欺:** CLEAN.
- **款:** CLEAN. Optional note 3.
- **殉:** CLEAN. The 殉じる "same action as superior" sense is supported (JMdict 2016650, sense 2).
- **殖:** CLEAN. 殖える has ichi1 and an `s_inf` about population/capital growth (JMdict 1602440). 殖やす is `rK` (JMdict 1602880).
- **殴:** CLEAN. 擲る and 撲る are `rK` (JMdict 1181390).
- **江:** CLEAN with a minor wording issue (Finding 3).
- **没:** CLEAN with a minor citation gap (Finding 4). Readings agree with KANJIDIC2/Kanjipedia, and the source-only kun are properly fenced.
- **沼:** CLEAN. The slang senses 3 and 4 (JMdict 1350010) are correctly left out.
- **沿:** CLEAN with a minor wording issue (Finding 2).

**Words**
- **日没:** CLEAN on JMdict 1464450 (にちぼつ, sunset). The にちもつ claim rests only on the packet's Daijisen paraphrase and is UNVERIFIED by me.
- **欺く:** CLEAN on senses and conjugation (JMdict 1225420, senses 1 and 2). Minor coverage gap (Finding 1).
- **殉職:** CLEAN (JMdict 1341470).
- **水槽:** CLEAN on JMdict 1371800 (sense 1 water tank, sense 2 fish tank). The みずぶね alternative rests on Daijisen 水船 sense 2 via `external-1`, not JMdict, and is UNVERIFIED by me. JMdict 水船 1737500 sense 1 does list "water tank/cistern".
- **江戸:** CLEAN. Rendaku, JMdict 1279870 and the historical framing all check out.
- **沼:** CLEAN. JMdict 1350010 sense 1 is taught. Sense 2 is described as a suffix meaning being hooked on something; the "hobby" nuance comes from Daijisen.
- **沿う:** CLEAN. Minor coverage gap (Finding 5).
- **約款:** CLEAN. JMdict 1538110 supports "stipulation/clause". The "standard terms for many customers" sense is attributed to Daijisen, and I could not re-check it. やっかん is correct.

**Reused changes** (戸, 日, 水, 約, 職, だます, なぐる, 増える, 日の入り, 東京): CLEAN. The added cross-links and examples are consistent with the primary entries. 殖える in the 増える edit is correctly described as usually about population or capital growth (JMdict 1602440).

# Findings

None are major or blocking. All are minor.

1. **Minor, coverage.** `words/欺く.md` L33 (Distinctive meaning).
   - Aを欺くB is described only abstractly. Daijisen's moonlight/daylight illustration is mentioned in English, with no Japanese sentence or gloss and no attachment form.
   - Impact: the learner cannot recognise the construction in text.
   - Evidence: JMdict 1225420 sense 2 ("in form Ａを欺くＢ", to be as… as…).
   - Remedy: add one attested example with a translation, or mark the construction as recognition-only.
   - Confidence: high on the gap. I could not re-verify the Daijisen text.
2. **Minor, wording.** `kanji/沿.md` L43, Notes bullet 2: "沿う is そう, with 沿 writing そ and う in kana."
   - It can be misread as 沿 writing both そ and う.
   - The word card's wording, "writes そ, followed by the kana ending う", is clearer.
   - Remedy: use the same phrasing.
   - Confidence: high.
3. **Minor, wording and coverage.** `kanji/江.md` L24 (Meaning) and L32 (長江 row).
   - "The same spelling also has a long-river sense" is ambiguous. It means the word 長江 (JMdict 1623070, sense 2), not 江 alone.
   - The 江/こう "large river" sense is archaic (JMdict 2229860, not cited), yet the title and Meaning present "large river" without a qualifier.
   - Remedy: say that the 長江 entry has a generic "long river" sense, and mark the standalone river sense as archaic or literary.
   - Confidence: medium to high.
4. **Minor, citation.** `kanji/没.md` L24 and L48.
   - "Confiscation and absence senses" are supported by JMdict 没する 2013080 and 没 1521960 (restricted senses) plus Kanjipedia. Those entries are not in the metadata list (1431670, 1437560, 1464450, 1529520).
   - Not an error. Remedy: add the entry IDs.
5. **Minor, coverage.** `words/沿う.md` L16–21 and L33.
   - The Dictionary line cites senses 1, 2 and 3 (JMdict 1176700). Sense 3, meeting expectations or wishes (期待に沿う), is only hinted at ("expectation-related uses") and has no example.
   - The 添う note is supported by `s_inf` "also written 添う" and by Daijisen.
   - Remedy: add one short 期待に沿う example, or trim the cited senses to 1 and 2.
   - Confidence: high.

# Optional

- **Coverage:** `kanji/款.md` could cite standalone 款 かん (JMdict 2790000, title/article). `kanji/槽.md` omits 槽 そう "biwa body" (JMdict 2027990) and 槽 うけ (JMdict 2257270). That is acceptable because the card is recognition-scoped (`quizKunyomi: []`).
- **Example naturalness:** `words/日没.md` 今日は日没が早い is acceptable, but 冬は日没が早い is more typical.
- **Attributive form:** `words/沿う.md` could show 〜に沿った+N.
- **Cross-link:** `kanji/戸.md` lists 江戸 under Common words, but its と Readings row does not mention it.
- **Example form:** `words/沼.md` gives the カメラ沼 metaphor without a Japanese sentence. This is acceptable.

# Limits

- **No fresh external access:** `web_fetch` to Weblio Daijisen was denied twice. Every Daijisen or Kanjipedia claim rests on the packet's `external-1` / `external-exception-1` paraphrases and the supplied JMdict snapshot (2026-12-01) and frozen KANJIDIC2 (2026-11-02). I did not independently verify these:
  - the 欺く moonlight example
  - 日没 にちもつ
  - 水船 みずぶね
  - 約款 standard terms
  - 沼 camera usage
- **Unassigned facets:** quiz reachability, excluded pairs, answer labels, reverse choices, gates and manifests were not reviewed. Noted but not assessed: 欺 and 惑 share the gloss "delude" in the labels.
- **Verification:** no native-speaker or device verification, and no model ranking.
