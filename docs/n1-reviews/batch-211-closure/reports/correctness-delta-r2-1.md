B211 DELTA CONFIRMATION — CORRECTNESS (scoped coverage reported separately)

Snapshot
- Candidate 1807d9fd2cdbf7e015edddd46a393c7e36c1d8a9, contentVersion 1da17e985f808990, manifest f8390dad…987c.
- Delta from the original review snapshot 6d680c5aa3b09bfaa8cc68d3f0d6c60819a0be74.
- Selection base 6283e4e6.

Scope
- Facet: correctness, plus separate scoped-coverage verdicts. Unassigned and not reviewed: consistency, comprehensibility, quiz/Type mechanics and pool design, format contract, render, Android, phone and font.
- Reads in final-delta packet, complete and untruncated: snapshot.txt, directory listing, diff-01…05 in order, articles/01…18 (all 18 full articles).
- Not read: evidence.json, inventory.json, legacy-lint.txt, render-results.json, render PNGs.
- Reads from the original packet b211-packet-6d680c5aa3b0, families-01.txt: grep for 1428500/1283210/1481710, then lines 173–205 (full 高ぶる 1283210 k_ele/r_ele).
- No fresh web retrieval. New Kotobank and TKG claims rely on the author captures embedded in the diff/ledger.
- Disclosure: the diff includes ledger fields that name other reviewers' finding IDs and dispositions. I read them only as part of the mandated diff and did not use them for verdicts.
- Disclosure: one broad grep for the JMdict "(P)" definition, run over the parent files directory, matched lines in other batches' review runs (b180, b200). Those files are not B211 and I did not open or use them.
- Actual response model: claude-opus-5.5 (self-identification; the coordinator verifies execution records).

Reconciliation of my original findings
My original report had no actionable findings, only two Optional items.
- Optional-1 (晃 origin attributed to "Kanjipedia" rather than "Shin Jigen, cited by Kanjipedia"): RESOLVED. kanji/晃.md Meaning and origin now reads "Shin Jigen, cited by Kanjipedia, analyzes 晃 as 日 plus 光", which matches the other four cards.
- Optional-2 (Type grades 晃々/煌々 and 意気軒高 as Wrong; the "晃; no 々" hint is terse): RESOLVED for the part within my reach.
  - Hints are now "Repeat 晃 without 々" and "昂".
  - Both articles now state that the card practices the 晃晃 / 昂 spelling while recording the alternatives. That is linguistically accurate.
  - Keeping the alternatives graded Wrong is a quiz-design choice outside my facet; it is not a correctness defect.
- Original limit (negative "no 昂がる / 昂い / 昌-さかん / 晃-あきらか" spellings): STILL A LIMIT, and now OPTIONAL wording. See Optional-A.

New finding
N1 — Minor — correctness — kanji/昂.md:37 (たか.ぶる row). The same wording is in the ledger dictionaryPackets reason for 昂 たか.ぶる.
- Claim: "JMdict lists them as other spellings of 高ぶる and marks only 高ぶる as common."
- Evidence:
  - JMdict 1283210 (pinned family, families-01.txt:173–193) gives 高ぶる only `<ke_pri>news2</ke_pri><ke_pri>nf44</ke_pri>`; たかぶる also has only news2/nf44.
  - Under JMdict's own convention (DTD ke_pri note), only news1, ichi1, spec1, spec2 and gai1 earn the "(P)"/common mark. news2 does not.
  - So JMdict does not mark 高ぶる as common. It only gives it secondary priority tags.
  - The previous wording, "whose priority tags belong to 高ぶる", was accurate. The revision turned a correct statement into an incorrect one.
- Impact: a small factual misstatement about dictionary marking. It overstates the commonness of 高ぶる. It does not affect readings or allocation.
- Remedy: restore wording such as "…and gives priority tags (news2) only to 高ぶる; 昂ぶる and 昂る are untagged". Apply the same change to the ledger reason.
- Confidence: high on the tags, which I read directly. Medium-high on the convention: the packet does not carry the DTD text, so the "(P)" definition is from my knowledge of the JMdict DTD.

Checked parallel claims, no defect:
- kanji/旭.md:36 "marks 朝日, not 旭, as the common spelling": 朝日 has ichi1/news1 (families-01:309–313), so this is correct.
- kanji/昌.md:37 "marks only 繁盛 as the common spelling": 繁盛 has ichi1/news2 (families-01:332–336), so this is correct.

Other revised passages checked, no defect
- Grade-9 paragraph on all five new kanji: correct. KANJIDIC grade 9 means jinmeiyō, and all five are jinmeiyō.
- 意気軒昂:
  - Daijisen ト・タル leads, and the な/だ forms are corroborated by 四字熟語を知る辞典 (―な・―だ・―として) and by JMdict adj-na.
  - 「まだ意気軒昂なのだ」 is correctly glossed and correctly credited to 坂上弘 (さかがみひろし), 日々の収拾, 1970.
  - Typing-hint sentence: correct.
- 旭日: 旭日のアメリカ / 落日のイギリス (らくじつ) is correctly placed under Nikkoku sense 2 and correctly translated.
- 昴宿 Spelling cue: "昴, 昴星 and 昴宿 can all name the Pleiades" is consistent with JMdict 1567890/2247880/2247870 and the carried Nikkoku/字通 captures.
[Historical source-derived example omitted. The final card uses independently authored examples.]
- kanji/宿.md:
  - New rows 宿る (やどる, dwell/reside) and 宿す (やどす, harbor; carry a child) are correct.
  - The transitivity statement (る intransitive, す transitive) is correct.
- 隆昌, 隆盛 and 繁栄 Typing quiz paragraphs:
  - The grammar claims are correct: 隆昌 is noun-only (JMdict 1853030, Nikkoku 〘名詞〙), 隆盛 is adj-na (1552940), and 繁栄 forms 繁栄する.
  - Whether one-directional acceptance is the right policy belongs to the quiz facet, not mine.
- Ledger and diff wording changes ("JMdict does not list…"; the Kanjipedia ひかる note) carry no new readings.

Correctness verdicts (18 scopes)
- kanji/昂.md: NEEDS FIX (N1, minor).
- CLEAN: kanji/旭.md, 昌.md, 昴.md, 晃.md; words/意気軒昂.md, 旭日.md, 昴宿.md, 晃晃.md, 隆昌.md; retained kanji/日.md, 意.md, 気.md, 軒.md, 隆.md, 宿.md (including the new やど.る/やど.す rows); new scopes words/隆盛.md and 繁栄.md (Typing quiz paragraphs only).

Scoped coverage verdicts (18 scopes)
- CLEAN for all 18. I read every full article and every changed passage, together with their direct interactions with linked words. I checked each new dictionary claim against pinned JMdict tags or the carried headed captures.
- Retained 日, 意, 気, 軒 and 隆 are byte-unchanged since the original review, so their prior verdicts carry over.
- For 隆盛 and 繁栄, coverage is limited to the added paragraph and its interaction with 隆昌. Inherited teaching is not recertified.

Optional
- A. kanji/昂.md:35–36, 昌.md:36, 晃.md:36. The wording changed from "the pinned JMdict snapshot has no…" to the unbounded "JMdict does not list…". The evidence is still only the pinned 2026-12-01 snapshot and the families screen. The claim is very likely true, but the earlier bounded wording matched the evidence more exactly. Consider "JMdict (2026-12-01 snapshot) does not list…".
- B. kanji/宿.md Notes: "Unlike the noun やど, やど.る is intransitive…" contrasts a noun with a transitivity property. "やど.る is intransitive and やど.す transitive" would be cleaner.

Limits
- Fresh retrieval:
  - I did not fetch TKG 宿る/宿す, the Kotobank 旭日/意気軒昂/煌煌-495082/昴宿 pages, or the 坂上弘 quotation context.
  - Those claims rest on the author's captures, which I checked only for internal consistency against article text.
- The full pin is unopened, so the negative-spelling claims are bounded as in the original report.
- I made no assessment of Type grading, hint UX, quiz exclusions, renders (36 captures not inspected) or app behaviour.
- CLEAN means no actionable defect established in that scope, not exhaustive certification.