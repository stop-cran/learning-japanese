# B188 correctness confirmation

## Snapshot
`fec69a37d630943e404762f99901298a14da9043`, checked against `ecfe3a020ddd`. This was a full serial replay: one call per response, every confirm-* file read, and no web, edit, command or delegation.

## Scope
Assigned facet only: correctness and scoped coverage. Quiz safety and comprehensibility were not reviewed.

## Verdicts
**Correctness: pass, with no defects found.** The text now matches the pinned JMdict entries, the frozen KANJIDIC metadata and the supplied source observations.

**Scoped coverage: pass.** I covered:
- all 30 new articles
- all 19 reused articles
- the 18-article diff
- the 8 unchanged comparison articles
- all 11 family files
- the frozen metadata
- the source evidence

**Dispositions:**
- **Kanji, clean:** 肺, 胆, 胎, 胴, 脅, 腸, 膜, 舗 (胆 and 胴 were revised).
- **Kanji, clean, bounded source note (U1/U2):** 胞, 脚.
- **Words, clean:** 大胆, 店舗, 肺, 肺炎, 胃腸, 胎児, 胎盤, 胞子, 胴, 胴体, 脅す, 脅威, 脚本, 腸, 膜, 舗装, 落胆, 行脚, 鼓膜.
- **脅かす:** clean, with the new person-intimidation example verified.
- **Reused kanji:** 体, 児, 大, 威, 子, 店, 本, 炎, 盤, 胃, 落, 装, 鼓 are unchanged and clean. 肝, 行 and 足 were revised or reused with changes and are clean.
- **Reused words:** おどかす, 肝, 足 are clean.
- **Comparison articles:** 額, はい, 胸, 商店, 病気, どう, 散歩, 敷く are accurate. Every new navigation link targets an existing article.

## Reconciliation of my earlier items
- **D1, 脅す "threatened into revealing": resolved.** The example now reads "threatened in an attempt to make him reveal the secret", with a note that the sentence does not say whether he did. That is faithful to 〜ように脅された and to JMdict 1238070, "to frighten (into doing)".
- **U1, 胞 "cell; womb": resolved for the bounded claim.**
  - The card claims only a womb *association*.
  - The supplied observation, Kanjipedia 0006371500 "womb and cell associations" plus はら, is consistent with the pinned entries 胞衣 (placenta), 同胞 (はらから), 細胞 and 卵胞.
  - It also fits the frozen glosses placenta/sac/sheath. Their omission of "womb" or "cell" is not a contradiction.
- **U2, 脚 "supporting leg": resolved for the bounded claim.**
  - The card makes no rigid foot/leg rule.
  - The frozen glosses "undercarriage, lower part, base" support the supporting sense.
  - Pinned entries 橋脚, 三脚, 立脚 and 1404630 sense 5 ("lower radical", usually 脚) point the same way.
  - 足 sense 2 "leg (esp. 脚)" and 2083950 are used accurately.
- **O1, no gallbladder example: addressed.** 胆.md now says the organ is 胆のう (たんのう). That matches JMdict 1419050, and the rare 胆囊 spelling is not introduced. The 胆 Notes say 胆 (きも) can also name the gallbladder and have an inner-spirit use, with Kanjipedia as the source. The 肝 articles treat the courage sense (1214630 sense 2) as the only practised mapping.
- **O2, 脅威 pattern: resolved.** The note says "脅威だ … 脅威に感じる", which matches the examples. The example translation is correct. The する-verb claim holds (1238090 is vs/vt).
- **O5, vague 胴 aside: resolved.** The line is removed with no dangling reference. The new 額 exclusion and the どう link are accurate: 1454010 sense 3 is a drum frame, and 1207500 is a picture frame.
- **O3 (老舗 ろうほ), O4 (胞 has one word article), O6 (行脚 figurative uses), O7 (大胆 nuance):** optional. None is required. The 老舗 entries (1585290 and 2864063) are separate and correct.

## Findings
**New regressions: none.**

**脅かす example:**
- "刃物で人を脅かす (はものでひとをおびやかす) — to intimidate a person with a blade" fits 1578075 sense 1 (intimidate/frighten/scare).
- It is distinct from the two endangering examples, which fit sense 2.
- The rewritten text says おびやかす is not limited to abstract things.
- The Kanjipedia humanity example was not used.

**Other changes checked:**
- 胴体 "Characters" wording: fine.
- 脚 カク row, "recognize 脚気, no separate item": accurate, since 脚気 has no priority tag but is not rare.
- 腸 はらわた/わた rows, "usually kana": matches 2863260 and 2863261.
- 行 Notes on 行脚 (Buddhist association, non-religious tour): matches 1281900 senses 1–2.

## Optional
- 胞's title "cell; womb" could add "sac/placenta" to mirror the frozen glosses. This is not required.
- 行灯 あんどん in the 行 アン row is a standard reading, but no pinned family entry covers it. The row predates this revision and I found no defect.

## Limits
- All Daijisen and Kanjipedia observations are author-attributed. I made no independent retrieval, and my earlier Kanjipedia fetch stays denied. The exact wording of the Daijisen clause is therefore unverified.
- For the 脅かす example, the intimidation sense is independently corroborated by pinned JMdict 1578075. For 胞 and 脚, the bounded claims are corroborated by the frozen metadata and pinned JMdict.
- No native-speaker or device verification.
- Quiz and comprehensibility facets are unreviewed.
