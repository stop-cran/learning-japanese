## B186 correctness confirmation

**Snapshot:** revised commit `3bff6cf29b029db71a60b70a6d2d5935fd8a461e` against `2f392d076c0de131276b39184d9d606e1e0706d6`. I read all 27 confirm files serially, including the 14-article diff and all 218 families. The facet is correctness plus scoped coverage. Comprehensibility and consistency/quiz safety are **not reviewed**.

**Scope:** 10 kanji, 19 new words, 22 reused articles, 6 unchanged comparison articles, frozen metadata and attributed source evidence. The frozen KANJIDIC2 values in confirm-frozen match every kanji card: strokes, radical, on, and kun (including the empty kun lists for 紋, 累, 紳 and 繊). No rare or frequency rule is inferred from missing tags.

### Verdicts
- **Kanji (10), correctness:** CLEAN. 紛 and 罷 are now fixed. 糾, 累 and 紋 pass the changed-passage checks below.
- **Words (19), correctness:** CLEAN. 紳士 is CLEAN with disclosed limit L1.
- **Reused (22) and comparison (6):** CLEAN. The 信 and 通信網 edits are correct, and `止む.md` exists (entry 1310640).
- **Scoped coverage:** CLEAN for all 57 articles.

### Reconciliation of my earlier items
- **F1 (紳士 adult-male label):** partially resolved. The footer now says "Usage source, including the respectful adult-male label: Kanjipedia" and still cites JMdict 1364950 sense 1, so the attribution is honest and hedged. JMdict 1364970 (menswear) is indirect support. I did not independently fetch Kanjipedia (denied, not retried), so this is limit L1 and not a defect.
- **F2 ("below" references in 紛 and 罷):** resolved. Both now say "readings table above".
- **F3 (糾弾 footer label):** resolved. It now reads "Kanjipedia, 糾" and links the kanji page 0001395300.
- **F4 (累積 example 2):** resolved. 累積赤字が増えている is grammatical (増える is intransitive and takes が). The text correctly says 累積 modifies 赤字 and is not the verb. The を guidance is kept as a statement, supported by JMdict 1556030 vt/vi. The Daijisen 累積赤字 attribution is in the evidence record, but I did not fetch it.
- **Optional, 紡ぐ example 1:** resolved ("I spin yarn from wool").
- **Optional, 紋 Metadata:** resolved (1957010 added).
- **Limit, 止む.md existence:** resolved.

### Changed-passage checks (no regressions)
- **糾 ただす paragraph:** matches the entries. 1610220 (糺す/糾す, 正す as irregular, usually kana), 1320660 (質す, 正す irregular, usually kana) and 1376630 (ordinary 正す, correct) are all correct. No interchangeability is claimed.
- **累 recognition bullet:** supported by 1957080 (累/るい: trouble, harmful effect, involvement). It adds no kun reading.
- **紛らす footer (senses 1, 2) and 紛れる footer (senses 1, 2, 4, 5):** match their entries.
- **通信 and 1433330 additions:** correct.

### Findings
**No demonstrated defects. No unresolved consequential claims.**

### Optional (unchanged polish, not previously reported)
- 罷 glosses 署 as "a signature or office". 署 means office or station, and signature belongs to 署名.
- The 紛らわしい note about 紛らす is slightly muddled. The adjective derives from 紛らわす (1505000).

### Limits
- **L1:** Kanjipedia 紳士 was not independently verified (see F1).
- **L2:** The Daijisen and Kanjipedia claims rest on author-attributed evidence.
- **L3:** I did not search exhaustively for leftover 累積得点 in unchanged articles.
- **L4:** The inherited gate-lint ERRORs on older cards were treated as pre-existing and not rechecked.
- No native or device verification is claimed.
