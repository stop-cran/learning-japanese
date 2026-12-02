# Independent correctness review: snapshot ecfe3a020ddd8b4be6457f8d82250f97abfed49f

## Snapshot
ecfe3a020ddd8b4be6457f8d82250f97abfed49f, read-only. I report no native-speaker or device verification and do not rank models.

## Scope
- **Facet:** correctness (readings, allocation, restricted senses, constructions, examples, formation claims) plus scoped coverage.
- **Files read:** all 10 new kanji cards, all 20 new word articles, all `changed-*` and `reused-*`, `primary-1`, `sources-members`, and `families-1..10`.
- **Also read:** `gate-lint`, `quiz-supportMappings` and `quiz-supplementaryMappings`.
- **Mapping files:** I used these two only to check sense restrictions on alternate mappings.
- **Not reviewed:** quiz safety (answer labels, exclusions, fallback and reverse choices) and comprehensibility.

## Verdicts
All readings, allocations and cited JMdict senses checked out except where noted. Passages are cited by section, because the supplied views carry no line numbers.

**Kanji**

| Card | Verdict | Note |
|---|---|---|
| 肺 | CLEAN | |
| 胆 | CLEAN | Optional coverage gap, see O1 |
| 胎 | CLEAN | 胎む is a rare spelling of はらむ, usually kana (JMdict 1611300) |
| 胞 | UNVERIFIED | Title gloss only, see U1. Readings are fine |
| 胴 | CLEAN | Optional O5 |
| 脅 | CLEAN | Allocation おびや/おど plus kana is correct |
| 脚 | CLEAN | One low unresolved claim, see U2 |
| 腸 | CLEAN | はらわた/わた match JMdict 2863260/1 |
| 膜 | CLEAN | |
| 舗 | CLEAN | Radical 人 and the 舌 grouping are handled honestly |

**Words**
- **CLEAN:** 大胆, 店舗, 肺, 肺炎, 胃腸, 胎児, 胎盤, 胞子, 胴, 胴体 (sense 2 covers hull and fuselage), 脅かす (おびやかす), 脚本, 腸, 膜, 舗装, 落胆, 行脚 (senses 1 and 2), 鼓膜.
- **CLEAN with optional polish:** 脅威 (O2). JMdict 1238090 does record a する-verb use, so that claim holds.
- **NEEDS FIX (low):** 脅す, see D1.

**Changed and reused**
- 体, 児, 大, 威, 子, 店, 本, 炎, 盤, 肝, 胃, 落, 行, 装, 足, 鼓, and words おどかす, 肝, 足: CLEAN.
- The reciprocal additions are accurate.
- Alternate mappings are faithful to JMdict:
  - 胆→肝 sense 2.
  - 脚→足 sense 2.
  - 脅→おどかす senses 1–2.
- 足 sense 6 (transport) is correctly limited to the 足 spelling.

**Scoped coverage:** all new items and reciprocal links are present.

## Findings

### Demonstrated defects
**D1 (low), `words/脅す.md`.**
- **Claim:** example 2 translates 彼は秘密を話すように脅された as "He was threatened into revealing the secret."
- **Problem:** the Japanese does not say he complied, but "into revealing" asserts it.
- **Remedy:** use "He was threatened (told under threat) to reveal the secret."
- **Evidence:** the construction 〜ように脅す is attested; the issue is translation fidelity only.
- **Confidence:** high.

### Consequential unresolved claims
**U1 (low–medium), `kanji/胞.md`.**
- **Claim:** the title is "cell; womb", and Notes say "Kanjipedia also lists はら".
- **Problem:** the frozen KANJIDIC glosses (placenta, sac, sheath) contain neither "cell" nor "womb".
- **What supports it:** "womb" is supported only indirectly, by 同胞 (はらから) and 胞衣 (afterbirth/placenta, JMdict 1584120), and by the unverified Kanjipedia claim.
- **Remedy:** consider "cell; sac (placental covering)", or keep "womb" qualified as an association.
- **Confidence:** moderate.

**U2 (low), `kanji/脚.md` and `words/足.md`.**
- **Claim:** "leg; supporting leg" and "legs and supports".
- **Problem:** JMdict 1404630 sense 2 glosses only "leg". "Supporting leg" rests on Kanjipedia and Kanji Cafe, which I could not verify independently.
- **Remedy:** gloss it as "leg (also of furniture)" or attribute the claim to its source.

### Related unverified Kanjipedia claims (not defects)
- 舗: フ, みせ and し.く readings.
- 胆 and 胴: トウ.
- These are properly kept out of the frozen metadata and practice sets.

## Optional
- **O1:** 胆's headline gallbladder sense has no example word. 胆嚢, 胆石 and 胆汁 (JMdict 1419050, 1419040, 1419030) were pinned in the supplied family data.
- **O2:** 脅威 teaches 脅威を感じる, but example 2 uses 脅威に感じた. Add a 脅威を感じる example or adjust the note.
- **O3:** 舗: 老舗 ろうほ (formal, JMdict 2864063) would show ホ in 老舗.
- **O4:** 胞 has only one word article (胞子). 細胞 appears only in the Notes.
- **O5:** 胴, Notes: "historical large-intestine account in the character source" is vague.
- **O6:** 行脚: modern figurative uses (e.g. お詫び行脚) are not covered.
- **O7:** 大胆: the "brazen" nuance is not mentioned.

## Limits
- **Web fetch:** the Kanjipedia fetch was denied, so no web verification was done.
- **Kanjipedia claims:** these rest on the card text only.
- **Lint:** I read gate-lint.
  - The three WARNs for 胆, 脅 and 脚 are the intentional alternate mappings, and I found them faithful.
  - The five ERRORs concern 体, 子, 店 and 落, in lines the diffs do not touch.
  - I did not verify them against a baseline, and they are outside my facet.
- **External evidence file:** I opened `external.txt`, which is the author's paraphrased evidence and not independent. It is outside my allowed file list.
  - I used it only to confirm that the 脚 "supporting" claim and the 同胞 retrieval limit were observed by the author.
  - I did not use it for any CLEAN verdict.
  - I also opened `package-check.txt`.
- **Files not read:** `comparison-*`, `labels-*`, other `quiz-*`, `gate-reading_options` and the remaining sources files.
