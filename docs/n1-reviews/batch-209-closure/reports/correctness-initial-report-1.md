B209 initial review — CORRECTNESS (primary) + SCOPED COVERAGE. Read-only.

SNAPSHOT
b844f9b66ce9a01855f5dd07a466ca3d22f22e1e; base 48921d4f1b586fd53e14c2e9c91a31f3487a2a3f; contentVersion a2108c4cfdb10a72 (as stated in packet snapshot.txt; I did not check out the repo).

SCOPE
- Reviewer: normal App reviewer, exposed model claude-opus-5.5. No custom-agent family; launch label not used to infer one.
- Text read completely (view, serial, no truncation, no denials): packet snapshot, common-01/02 (all 10 new articles), reused-01/02 (all 7 retained articles), changed-01, accuracy-agent-01, rubric-01, families-01..04, primary-01, source-characterEntries-01, source-publisherObservations-01.
- Comparisons: NOT fully read. Targeted grep only (智慧 in comparison-08 恵.md and comparison-22 知恵.md; FILE inventory of comparison-01..24). Reverse-donor families, readingSafety, supplementalWordReadings, scope/frozen/contract/catalog/confusable files and the whole mechanical packet (incl. 弟/てい and withdrawn 悌 trial) were NOT read.
- Fresh retrieval (web_fetch, this review): KanjiPedia 惣 (0004253000), KanjiPedia 惇 (0003256500), kotobank 思惟 (Daijisen/Nikkoku/Jitsu). All other publisher claims (忠恕の道, 敦厚な人柄, 慧眼の士, 慧眼/えげん pages, 恕す, 惇い, 慧い, Kanken 総菜 column) checked only against carried author observations, not freshly retrieved.
- Pixel/render: none. No browser preview, no Android/phone evidence.

VERDICTS (Correctness / Scoped coverage; other facets UNASSIGNED)
kanji/恕.md CLEAN / CLEAN
kanji/惇.md NEEDS FIX (minor, F1) / CLEAN
kanji/惟.md CLEAN / CLEAN
kanji/惣.md CLEAN / CLEAN
kanji/慧.md CLEAN / CLEAN
words/忠恕.md CLEAN / CLEAN
words/惇厚.md NEEDS FIX (minor, F1) / CLEAN
words/思惟.md CLEAN / CLEAN
words/惣菜.md CLEAN / CLEAN (optional O2)
words/慧眼.md CLEAN / CLEAN
kanji/厚.md (delta) NEEDS FIX (minor, F1) / CLEAN
kanji/忠.md (delta) CLEAN / CLEAN
kanji/思.md (delta) CLEAN / CLEAN
kanji/眼.md (delta) CLEAN / CLEAN
kanji/総.md (delta) CLEAN / CLEAN
kanji/菜.md (delta) CLEAN / CLEAN
words/おかず.md (delta) CLEAN / CLEAN
Retained verdicts cover changed passages and direct interactions only.

FINDINGS
F1 — Minor — Correctness (primary vs variant spelling priority)
Where: kanji/惇.md src L24 ("it is also written 敦厚") and L43 ("alternate spelling 敦厚") [packet common-01 L78, L97]; words/惇厚.md src L17 ("The same word is also written 敦厚") [common-02 L106]; kanji/厚.md src L39 ("also written 敦厚") [reused-01 L40].
Claim/impact: wording frames 惇厚 as the base spelling and 敦厚 as the variant/"alternate". Evidence points the other way: pinned JMdict 1614860 lists 敦厚 first (惇厚 second, 敦煌 iK); Digital Daijisen and Nikkoku head the entry 敦厚 (author's own carried observation; 惇厚 only has a short Jitsu headword); KanjiPedia 惇 (fresh) lists 敦(トン) as a 類 character. A learner would infer 惇厚 is the normal spelling. 惇厚.md partly mitigates (L17 second sentence, L20, L42–44 explain source spelling and Type cue), but the "alternate" label on 惇.md is outright inverted.
Remedy: say 敦厚 is the usual dictionary-headword spelling and 惇厚 is a recognized variant taught here as this kanji's model; change "alternate spelling 敦厚" to e.g. "more usual spelling 敦厚". Keep the Type-cue note.
Confidence: medium-high (no priority tags on either spelling, so this rests on ordering + monolingual headwords, not frequency data).

No other correctness defects found. Checks performed and passed: all readings/POS/senses against pinned families (忠恕 1717490; 惇厚 1614860; 思惟 1309520 しい/しゆい split — fresh Daijisen/Nikkoku confirm overlap both ways and Nikkoku's 「い」は「惟」の漢音; 惣菜 1399580 惣菜 spec1 / 総菜 news2 nf25; 慧眼 1250570 けいがん vs 2207770 えげん; 惟る/惟みる 2518010, これ 1628530 惟[rK], 惟うに 2394680, 全て 1595730 惣て/総て rK; 恵/慧 2743950; 知恵 1420530 智慧; おかず 1588930); KanjiPedia on/kun for all five kanji (惇 fresh: ジュン・トン / あつい・まこと, no シュン — discrepancy preserved as stated); 恕す/惇い/慧い presented as source-only, not JMdict; stroke counts; shape claims (如, 郭, 停, 唯/維/雄/焦/雇 with 隹, 息, 悲, 雪, 慧=彗+心); 惣 article's "総 supplies a replacement spelling… not a rule for replacing every 総" is consistent with fresh KanjiPedia 「総」が書きかえ字 and its なりたち (揔 誤字; 牛 is an erroneous form), so the 物-over-心 mnemonic must remain labeled a memory aid (I saw it treated as such in the article); 慧 article's pointer to 智慧 in 知恵 is satisfied by comparison-22 知恵.md L173 and 恵.md L86; retained delta links (総→../words/惣菜.md with shared-article note, 菜/おかず/忠/思/眼 additions) consistent with families.

OPTIONAL (not defects)
O1 惣.md: could add that KanjiPedia's なりたち treats 惣 as originally a miswritten form of 揔/摠 (fresh retrieval), which explains the pervasive 惣/総 alternation seen in families (惣領/総領, 総社/惣社, 総門/惣門, 総髪/惣髪, 惣菜屋/総菜屋). Current text is accurate without it.
O2 惣菜.md: modern usage leans to お惣菜 and bought ready-made dishes (惣菜屋/惣菜店/惣菜パン appear in the pinned families); a brief mention of the お惣菜 form would aid recognition. Present examples are labeled original and acceptable.
O3 (outside my facet, note only) 忠恕↔惇厚 mutual typing alternatives rely on broad semantic overlap; 思惟 front-matter typing_hint value — consistency reviewer owns these.

LIMITS
- No pixel, render, browser or Android evidence; no Type/choice diagnostic run.
- 147 comparison articles, reverse-donor families, readingSafety/supplemental readings, contracts/catalogs/confusable registry and the mechanical packet not read; interactions with those are unreviewed beyond targeted greps above.
- Publisher examples except 思惟 (fresh) are carried author observations, not independently retrieved. Dictionary recognition was not taken as idiomaticity evidence; no frequency data consulted.
- CLEAN verdicts are bounded to the passages read and checks listed.

Remaining idle for clarification or correction confirmation.