**Snapshot:** 2f392d076c0de131276b39184d9d606e1e0706d6. Packet files only; I identified no uncommitted changes.

**Scope:** Read-only review of correctness and scoped coverage, by one reviewer (Claude Sonnet 5.5). I read:
- All 29 shared sample files.
- `changed-1`/`changed-2` and `reused-1`..`reused-5`.
- `primary-1` and `families-1`..`families-10`.
- `sources-members`, `sources-sources`, `gate-lint`, `gate-audit`, `format` and `rubric`.

Comprehensibility, consistency and quiz safety are **not reviewed**. That includes labels, excluded pairs, fallback and reverse choices, counts and manifest.

**Verdicts** (correctness / scoped coverage)

All 10 kanji cards match the frozen KANJIDIC2 rows in `sources-members.txt` for strokes, radical, on and kun. Every frozen reading has a Readings row.

| Kanji | Correctness | Scoped coverage |
|---|---|---|
| 糾 | CLEAN | CLEAN |
| 紋 | CLEAN | CLEAN |
| 紛 | NEEDS FIX (F2, minor) | CLEAN |
| 紡 | CLEAN | CLEAN |
| 累 | CLEAN | CLEAN |
| 紳 | CLEAN | CLEAN |
| 網 | CLEAN | CLEAN |
| 繁 | CLEAN | CLEAN |
| 繊 | CLEAN | CLEAN |
| 罷 | NEEDS FIX (F2, minor) | CLEAN |

The 糾 card's ただ.す row is supported by JMdict 1610220 (糺す/糾す, 正す marked irregular kanji usage, usually kana). It also cites 1320660 (質す) and 1376630 (正す).

| Word | Correctness | Scoped coverage |
|---|---|---|
| 糾弾 | NEEDS FIX (F3, minor) | CLEAN |
| 累積 | UNVERIFIED (F4, minor) | CLEAN |
| 紳士 | UNVERIFIED (F1, minor) | CLEAN |
| 家紋, 指紋, 紛らす, 紛らわしい, 紛れる, 紛失, 紛糾, 紡ぐ, 紡績, 累計, 網戸, 繁栄, 繊細, 繊維, 罷免, 通信網 | CLEAN | CLEAN |

Each of the CLEAN words was checked against its JMdict entry, senses, restrictions, example grammar and formation claims.

- **22 changed/reused articles** (19 kanji cards, 茂る, 煩雑, 辞める): CLEAN for the changed passages, on correctness and scoped coverage.
- **Reused-text claims:** 繁る and 繁雑 are not rare (JMdict 1533740, 1481970). 罷める is in 辞める (1318950) and is not 止める (1310680). 罷む belongs to 止む (1310640).

**Findings**
- **F1. 紳士 second sense. Minor, UNVERIFIED, confidence low-medium.**
  - **Where:** `words-紳士.md`, Meaning ("serve as a respectful term for an adult man") and the first Distinctive meaning sentence.
  - **Evidence:** The cited JMdict 1364950 has one sense, "gentleman". The Dictionary line says "sense 1" only. 1364970 supports only 紳士服. The adult-male use rests on a Kanjipedia 紳士 page that `sources-sources.txt` says it recorded. I could not fetch the page.
  - **Remedy:** Cite the source for that use, or soften the claim.
- **F2. Wrong direction word. Minor, demonstrated.**
  - **Where:** `kanji-紛.md` Notes bullet 3 ("the suffix まぎれ below") and `kanji-罷.md` Notes bullet 4 ("the bound prefix row below").
  - **Evidence:** Both rows are in the Readings table above the Notes.
  - **Remedy:** Change "below" to "above" or "in the table".
- **F3. Mislabelled citation. Minor, demonstrated.**
  - **Where:** `words-糾弾.md`, last line: "[Kanjipedia, 糾弾](…/kanji/0001395300)".
  - **Evidence:** That URL is the 糾 kanji page, the same one `kanji-糾.md` and `sources-sources.txt` cite for 糾.
  - **Remedy:** Relabel it "Kanjipedia, 糾", or link a verified word page.
- **F4. 累積 second example. Minor, confidence low.**
  - **Where:** `words-累積.md`, 毎日の得点を累積して記録する。
  - **Evidence:** JMdict 1556030 sense 1 (vt/vi) makes the grammar valid. But summing daily scores is the prototypical 累計 use (1555970), which the article contrasts with 累積. The sentence is constructed, so its idiomaticity is not shown.
  - **Remedy:** Use an attested collocation, or qualify the transitive use.

**Optional**
- 紡ぐ example 1 is a plain-form sentence translated as an imperative ("Spin yarn from wool."). Add a subject or use a generic "one".
- `kanji-紋.md` says 文 is another spelling of もん, which JMdict 1957010 supports. That entry is missing from the card's Metadata entry list.

**Limits**
- My one web fetch (Kanjipedia 紳士) was denied, and I did not work around it. All Kanjipedia claims rest on the packet's `sources-sources.txt` records, not on independent checks.
- JMdict evidence is the pinned XML in the packet. Sense numbers are counted by order in the XML.
- Example naturalness is my judgment. There was no native-speaker or device verification.
- I could not confirm that the link target `../words/止む.md` exists. `gate-lint` does not flag it.
- `gate-lint` reports 14 ERRORs on inherited cards 失, 指, 積, 計, 辞, 通 and 雑 (kana readings in metadata with no Readings row). `gate-audit` says the base is preserved outside the recorded changes, so I treat them as pre-existing and did not assess them further.
- `gate-audit` itself says it is a mechanical check, not lexical-allocation verification.
- I did not read the `labels`, `quiz`, `comparison`, `meaning-*`, native-source or proof files.
