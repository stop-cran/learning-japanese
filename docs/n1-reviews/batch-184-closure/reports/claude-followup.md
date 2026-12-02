# B184 Correctness Confirmation: 85448de30b4b49a757693caa64d70ce62ac7fa6c

## Snapshot
This re-checks the revised commit against f06d8352310f. The correctness facet only is reviewed. Quiz safety, comprehensibility and other facets are not reviewed.

## Scope
I read all of these, one file per response:
- the 27 new and 17 reused articles
- the 15-article diff
- the 11 comparison articles
- the 225 pinned families
- the source-evidence JSON

My initial run's three concurrent fetches broke the serial rule. That trace stays noncompliant, but this re-check was fully serial. Source clauses are author-fetched evidence, not my fresh access.

## Verdicts
- **Correctness facet:** PASS. I found no demonstrated defect and no regression in the changed passages.
- **Scoped coverage:** PASS. Every claimed reading, sense restriction, link target and family ID I checked is present and consistent.
- **Per-article dispositions:**
  - All 27 new articles are CLEAN: the 10 kanji cards 硫 碑 礁 祉 祥 禅 禍 租 秩 称 and the 17 word articles.
    - 碑 carries an optional note (see O/F2 below).
    - 福祉 and 発祥 carry optional notes (O1 and O3 below).
  - All 17 reused articles are CLEAN. Of these, only 黄 changed.
    - The 黄金 おうごん row matches JMdict 1181860, and こがね is separately 2839304.

## Reconciliation of my earlier items
| Item | Status |
|---|---|
| **F1** 租税 "課税 can also refer to the tax imposed" | **Withdrawn.** My premise was too narrow. The Seisenban 課税 clause 「また、割り当てた租税」 supports the sense. The existing, unchanged 課税 article makes the same statement. |
| **F2** 碑 いしぶみ vs ひ | **Partially resolved, now optional.** The article now says ひ belongs to the 碑 spelling, and the PDF attests 碑（いしぶみ）を読む. It explicitly makes no frequency claim. Frequency of bare 碑 as いしぶみ vs ひ stays unquantified. JMdict 1702990 has ひ restricted to 碑, but its priority tags do not rank the readings. |
| **F3** 禍根 second example | **Resolved; I concede overstatement.** The old "root of the conflict" was acceptable. The new "source of trouble" is clearer, and JMdict 1194410 lists "source of trouble". |
| **F4** 禅 card "gloss below" | **Resolved.** It now says "gloss in the Readings table". |
| **F5** source-only rows | **Resolved.** Each has a short actual clause or header in the evidence JSON, e.g. 租 外みつぎ・ちんがり and 称 外となえる・たたえる…. The 租 direction (borrowing by paying, i.e. lessee) is correct. 家賃 1192270 and 賃借り 1432010 support the 家賃 note and ちんがり. |
| **O1** 福祉 ふくち | Optional, unchanged. JMdict lists it, and the article makes no rarity claim. |
| **O2** 座礁 shoal | **Resolved.** The wording is now "broader dictionary usage", sourced to Seisenban, not Daijisen. |
| **O3** 発祥 "beginning" | Optional, unchanged. JMdict gives "origin" plus two archaic senses. |
| **O4** 禍 card 曲 phrasing | **Resolved, improved.** JMdict 2261020 禍/曲 まが is archaic and distinct from 曲 きょく 1239700. |
| **O5** duplicated "Additional word pair" metadata lines | Optional cosmetic, unchanged. |

## Findings
**Demonstrated defects:** none.

**Consequential unresolved claims:** none. The only open evidence gap is bare-碑 reading frequency, and no article asserts it.

## Optional
- Add frequency evidence for 碑 only if you ever want to make a claim about which reading is more common.
- O1, O3 and O5 are polish only.

## Limits
- Author-fetched clauses are supplied evidence, not independent web access.
- I did not read inventory.json or the gate, label or quiz files.
- No native or device verification is claimed.
- Kanjipedia 外 means outside the Jōyō table, not rarity.
- CLEAN means no defect found, not exhaustive correctness.
