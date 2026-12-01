**Snapshot:** Revision 5eb2831fc28ffde7d5a60e9ef6915d7509e5d5d0, as supplied, confirmed against 5e5aa3476b37e5464d649ecbb3e72e133636a4a0. confirm-source-evidence.json carries the initial hash. I did not independently check the revision hash or any uncommitted changes.

**Scope:** Claude Sonnet 5.5 (self-reported), facets **correctness** and **scoped coverage** only. I read all 17 changed articles (confirm-articles-1/-2/-3), confirm-diff-1/-2 and confirm-source-evidence.json. I also read confirm-families-1/-2 to check the new JMdict IDs. I made every call strictly serially.

**Verdicts** (correctness / scoped coverage), all CLEAN / CLEAN:
- **Kanji:** 枢, 某, 核, 桟, 棺, 楼, 橋, 鐘.
- **Words:** 廃棄, 枠, 某, 核, 栽培, 桟橋, 棟, 棺, 病棟.
- **桟橋:** CLEAN with one disclosed limit. The Daijisen sense-2 claim rests on the author's recheck, not my own access.

**Reconciliation of my original findings:**
1. **桟橋 さんきょう / construction-walkway allocation: resolved, and my allocation hypothesis is withdrawn.** I had tentatively tied the construction sense to the さんきょう heading. The author's recheck puts it under さんばし sense 2 (傾斜をつけて足場にかけ渡す板). It records さんきょう sense 1 as a cliff/ravine bridge and sense 2 as a pointer to さんばし.
   - The revised words/桟橋.md "Distinctive meaning" now says "JMdict also lists さんきょう for the pier word". That matches the single unrestricted-reading sense of JMdict 1303650.
   - It then says "Digital Daijisen records a second sense under さんばし for an inclined board used to reach a higher level on construction scaffolding". Source and reading are now explicit.
   - The さんきょう readings in kanji/桟.md and the new kanji/橋.md note are correct.
2. **栽培 aquaculture sourcing: resolved.** The article now says "Digital Daijisen also records an aquaculture application". JMdict 1294910 has one sense, "cultivation", so the Daijisen-only attribution is accurate.
3. **楼 / 数 wording: resolved.** The new wording says the 米-over-女 group on 楼's right also appears on the left of 数. This is unambiguous and accurate.
4. **桟 たな: resolved.** The new note says Kanjipedia lists it outside the standard-use table and keeps it out of the frozen metadata.

**Findings:** None open. No regressions in the changed passages.
- **核 citation:** "senses 1–5" is exact against JMdict 1205510:
  - Sense 1: fruit stone. Sense 2: organizational core. Sense 3: nuclear weapons (xref 核兵器). Sense 4: atomic nucleus. Sense 5: cell nucleus.
  - Senses 6–10 are specialist, so "additional specialist senses" holds.
  - The new related entry 1205700 is 核兵器.
- **核 さね note:** "fruit stone or seed" matches 2216570 sense 1 (seed of a fruit; pit; stone). Its xref to 核・かく・1 confirms the link to 核.
- **枢 からくり row:** correct against 1003010, which lists no 枢 spelling and glosses mechanism / trick.
- **枢 くるり note:** correct against 2221960 (hinge/bolt) and 1631840 (adverb).
- **枠 / 箱:** JMdict 1562610 sense 2 includes "box". 1585650 is 箱.
- **某 related IDs:** 1311110 is 私 (わたし).
- **棟 / 峰 and 廃棄 / 終了 prose:** consistent with 1448350 sense 2, 1516250 sense 2 and 1333040.
- **Other edits:** 棺 かん/ひつぎ/きゅう is unchanged and still exact. The 鐘 ショウ row is consistent with quizOnyomi [] and quizKunyomi [かね]. The 岸, 墓, 外科 and 私 changes are links only.

**Optional:**
- 核 "short form for nuclear weapons": the JMdict extract gives sense 3 an xref to 核兵器 but no abbreviation tag. The claim rests on the xref and Daijisen. Low impact.
- The 桟橋 and 棺 Dictionary lines do not cite 岸 (1217040) and 墓 (1514840), which are now linked.
- Carried over, unchanged:
  - 中枢 "nerve center" gloss.
  - 某: JMdict also lists the humble "I" sense under ぼう (1519700 sense 2). The article attributes first-person uses to separate readings and to "not the prefix taught".
  - 枠 and 栽 mnemonic wording.
  - Kanjipedia outside-table readings not mentioned: 枢 かなめ, 棟 かしら, 楼 やぐら.

**Limits:**
- I retried web_fetch for Weblio and it was denied again. All Daijisen and Kanjipedia confirmations (桟橋 headings and senses, 栽培 aquaculture, 育苗, 桟 たな) are the author's recheck, not my own access.
- JMdict checks use the supplied extracts only.
- Not read: the other confirm-* files, including comparison, ledger, meaning, manifest, reading, local-proofs, batch-audit, protocol-deviation and word-* files. I saw the three *-followup-task.txt filenames in the directory listing but did not open them.
- Quiz safety, exclusion lists, link-target existence, consistency and comprehensibility are not reviewed. I checked the exclusion changes only against the prose claims attached to them.
- Unchanged 鐘 card text, such as the 警鐘 gloss, was not re-audited.
- My initial trace had one response with two simultaneous reads, as you noted.
- No native, device or Android verification, and no model ranking.
