**Snapshot:** revision 22c364d02b20ad1476d2ae94d267be1e5bd772d6, checked against the original review of 99e6afab4651cd1398513557e6a81125a1a9c158.

**Scope:**
- **Reviewer and facet:** one reviewer (claude-sonnet-5.5), correctness and scoped coverage only. Comprehensibility and consistency/quiz safety are not reviewed.
- **Evidence read, in full:** confirm-diff-1, confirm-articles-1 and -2 (all 11 revised articles), confirm-comparison-1, confirm-families-1, confirm-source-evidence.json and confirm-spelling-census.json.
- **Fresh access:** none. I retried the encoded Daijisen URL for 煩う and it was denied again. Every Daijisen claim below rests on the supplied author rechecks. I checked those against the pinned JMdict entries, but I did not check them against Daijisen itself.

**Verdicts** (correctness / scoped coverage):
- kanji 暖: CLEAN / CLEAN. Only the 炉 link in Notes changed, and the title "hearth; furnace" matches the 炉 card.
- kanji 濫: CLEAN / CLEAN.
- 伯爵: CLEAN / CLEAN.
- 漏らす: CLEAN / CLEAN.
- 漸次: CLEAN / CLEAN.
- 潤う: CLEAN / CLEAN.
- 潤む: CLEAN / CLEAN.
- 濫用: CLEAN / CLEAN.
- 煩雑: CLEAN / CLEAN. 繁雑 reads はんざつ, matching the JMdict spelling.
- 漏る: NEEDS FIX (minor, N1) / CLEAN.
- 煩う: UNVERIFIED (narrow: N2) / CLEAN.
- The other 19 shared files are untouched by the diff, so my original verdicts stand.

**Reconciliation of my findings**
- **F1 (煩う): resolved, with one narrow residual (N2).**
  - **Standalone worry sense:** the worry sense now has its own literary-labelled example. The 言い煩う attachment is presented as Daijisen-attested recognition, not a model sentence.
  - **JMdict citations:** 1852700 (思い煩う, "to worry about; to be vexed") and 1540910 are cited, and both match confirm-families-1.
  - **Withdrawn:** my "worry sense mostly occurs in 思い煩う" remedy and my doubt about the original polite sentence. The author's boundary note correctly says the sources don't establish either.
  - **Stem attachment:** "言い is the ます-stem of 言う" is correct. The conjugation 煩います/煩って/煩わない is correct.
- **F2 (乱用): resolved.**
  - **Revised text:** 濫用 and kanji 濫 now say "start with 乱用".
  - **JMdict support:** 1549120 lists 乱用 with ichi1/news1/nf11 and 濫用 untagged. The revision rests on spelling tags, not measured frequency.
  - **Census:** it lists 29 spellings, and I counted 29. Only 氾濫 has qualifying own-spelling tags. The entries I could check against confirm-families-1 (1481420, 1549120, 1606220, 1643970) match.
  - **Choice of 濫用:** it is the strongest untagged choice, since its reading carries ichi1/news1.
  - **濫伐:** it is the only other spelling with its own tag (ichi2). ichi2 is outside the stated qualifying set, so that is a policy point, not a correctness defect.
- **F3 (漏る): partially resolved.**
  - The bucket sentence is replaced by a roof/rain sentence, and "start with 漏れる; rain/roof is a learning focus, not a rule" is correctly hedged.
  - 雨が漏らなくなりました is grammatical.
  - N1 is a new residual (below).
- **F4 (漏らす): resolved.**
  - The suffix sense now reads "overlooking or failing to do something by mistake", which matches JMdict sense 6 (fail to do / omit by mistake / forget to do).
  - The footer now lists senses 1–6.
- **F5 (潤う): resolved.** The translation is now "The soil became moist from the rain", consistent with the intransitive label.

**Findings**
- **N1 (minor, introduced by the revision): words/漏る.md, "The liquid takes が; から marks where it passes through."**
  - Only example 1 still has から. The new example 2 has no from-phrase.
  - format.txt says to name the example when a note applies to only one.
  - Remedy: write "In the first example, から marks…".
  - Confidence: high.
- **N2 (minor, unverified): words/煩う.md, "short quotation from Soseki's *Sorekara* cited in Digital Daijisen" and the quotation wording.**
  - confirm-source-evidence records only "an independent-verb literary quotation" in sense 1. It does not give the wording or the author and work.
  - I could not check either. The quotation is the only standalone example of the worry sense, so it matters.
  - Remedy: confirm the exact wording and attribution against the entry, or drop the author name.
  - Confidence: medium.

**Checked, no defect**
- **潤む:**
  - 霧に潤む町の灯 (きりにうるむまちのひ), "town lights blurred by mist", fits JMdict sense 2 (get dim / blurred).
  - "The two sentences above illustrate tearful uses" fits senses 1 and 3.
  - The Daijisen sense 1 citation is author-supplied.
- **漸次:** 着々 is glossed "steadily" in JMdict 1597480. "Step by step" comes from the existing 着々 article, which the text calls its "displayed" meaning. The overlap claim is hedged and supported.
- **煩う:** 憂慮 as "concern or anxiety" matches 1540910.
- **伯爵:** the stray space in the example 2 reading is fixed.

**Optional**
- **Open from the original review:**
  - 潟: the examples are constructed.
  - 漏出: no mention of 漏洩.
  - Kanjipedia-sourced origins for the kanji cards.
  - 氾濫 recognition note on kanji 濫.
  - 潮: examples for senses 2 and 3.
  - 干潟: "not かんせき".
  - Filler negations such as "nor does it mean every omission was deliberate".
- **New polish:**
  - 漏る example 2: "ので" means "because", but the translation says "After". Consider "Since we repaired the roof…".
  - 漸次: 着々 pairs with progress and preparation verbs, while 漸次 pairs with change. One clause could sharpen the contrast.
  - 濫用: name the basis for "start with 乱用" (JMdict tags sit on 乱用, not on the 濫用 spelling).

**Limits**
- No fresh Daijisen, JMdict or KANJIDIC2 access.
- The spelling census is author-supplied. I checked its internal consistency and four entries against confirm-families-1, but I did not reproduce the full-pin scan.
- The naturalness of 雨が漏らなくなりました is my unverified judgment.
- Out-of-facet observation for the quiz reviewer: 憂慮.md and 着々.md do not list 煩う and 漸次 in their `quiz_exclusions`. I did not assess whether that matters.
- No native or device verification.
