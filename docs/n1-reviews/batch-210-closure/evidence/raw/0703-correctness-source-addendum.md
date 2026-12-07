> Public derivative: one complete proprietary dictionary definition was removed. The source heading and short attested example remain; no review verdict was changed. The untouched local original has SHA-256 `ebce162e9b21df0f8124a92479c18002354d9d4f75640eae6544e11cb3d9fd13`. This derivative is not byte-identical to that original.

B210 correctness addendum, same snapshot bb68643ca658 (base 5bb77c76, contentVersion ae1dc7be3dcf87fb). The initial report is unchanged except where this addendum changes or narrows it.

Additional reads (strictly serial, read-only, no nested agents, no access denied)
- Read in full: rubric-01.txt and support-policy-original-01.txt (issue 60 comment 7058679348).
- inventory.json, lines 1–200 of the 30.9 KB file. It is a per-file sha256/bytes/lines index. It confirms the packet files I use but defines no article scope beyond the eighteen given.
- Full directly compared bodies:
  - comparison-25: words/賢い.md, 迅速.md, 鋭い.md
  - comparison-23: words/敏感.md
  - comparison-21: words/優雅.md, 切手.md, 判子.md
  - comparison-24: words/美しい.md
  - comparison-20: words/きれい.md
- Targeted metadata greps:
  - primary-01 ke_pri for 1180530, 1491080, 1614860, 1887480, 1903740
  - catalog-words rows for 惇厚 and the compared words
- Fresh direct fetches of the actual headed pages:
  - Kotobank 押捺-449227
  - Kotobank 敏捷-614644
  - Kanjipedia kotoba/0005836800 (斐然)

Source observations now directly supported
1. 押捺: the Digital Daijisen heading おう‐なつ【押捺】 has ［名］(スル), [full proprietary definition omitted; it describes seal stamping], and the example 「受領書に押捺する」. The example sits in that Digital Daijisen section, not in Nihon Kokugo Daijiten (NKD) or Jitsu. My Optional item 1 (attribution) is WITHDRAWN: the article's "short example in Digital Daijisen" is correct.
2. 敏捷: the NKD heading びん‐しょう【敏捷】 is 〘名詞〙(形動). Sense ① 動作のすばやいこと has the quotation 「その時の敏捷(ビンショウ)な身のこなしを」 (島尾敏雄, 1962). Sense ② かしこくて理解や判断が早いこと. This supports the article's NKD-example claim, its senses 1–2 and its noun/na use.
3. 斐然: the Kanjipedia heading ▲斐然 ヒゼン has "あやがあって、美しいさま" and 「―として章(あや)をなす」. This supports the article's expression, the あや reading of 章 and the "patterned beauty" title.
4. The comparison bodies are consistent with every comparison sentence in the new articles:
   - 迅速 means "swift; prompt" and acting without delay.
   - 敏感 means sensitivity or a keen response to a stimulus.
   - 賢い means "wise; clever".
   - 鋭い means "sharp; keen; perceptive".
   - 美しい and きれい are broad everyday beauty words; きれい is also "clean".
   - 優雅 means elegance or grace (also leisurely).
   - 判子 is the seal object, used with はんこを押す.
   - 切手 is a postage stamp, which supports 押捺's stamp-versus-seal distinction.
   None contradicts a new article.

Selected-support policy fit (support-policy-original, point 2)
The policy's requirements are:
- prefer a tagged spelling (news1, ichi1, spec1 or gai1; news2 and spec2 are qualifying per n1-contract);
- an untagged word needs "a justification reviewed for that row";
- the spelling and reading must have no irregular, rare, outdated, ateji or gikun mark;
- the reading must use one KANJIDIC2 reading of the kanji;
- the word's other kanji must have cards.

Assessment by selection:
- 捺 → 押捺 1180530 (news2, nf31), ナツ: all criteria met. FIT.
- 捷 → 敏捷 1491080 (untagged), ショウ:
  - Unmarked spelling and KANJIDIC reading, and 敏 has a card.
  - Untagged, so a reviewed row justification is required. That justification is in the withheld author ledger. UNVERIFIED.
- 斐 → 斐然 1903740 (untagged), ヒ: same position (unmarked; 然 has a card; justification withheld). UNVERIFIED.
- 敦 → existing 惇厚.md, entry 1614860:
  - The 敦厚 spelling is unmarked and untagged, and the reading トン is from KANJIDIC.
  - The article's model spelling is 惇厚, and its `kanji` field is [惇, 厚]. 敦 is supported only through an unflagged variant spelling of the same entry.
  - The policy allows reusing an existing article after checking "its spelling, reading and senses". It does not say whether a non-model variant spelling counts as the supporting spelling.
  - The selection rule that defines a declaring article is not in the packet.
  - Policy fit is UNVERIFIED.
- 於 → 正義の名において 1887480 (untagged):
  - The supporting spelling 正義の名に於て is unflagged. 於 writes おい, which matches the frozen おい.て.
  - The model spelling is kana, and `kanji` is [正, 義, 名], without 於.
  - This is the same variant-spelling question as 敦/惇厚, plus the untagged-justification requirement.
  - Policy fit is UNVERIFIED.
- Linguistically, every allocation is correct: 於 = おい in 於て (and お in 於いて), and トン in 敦厚. The open item is policy conformity only, not linguistic correctness.

Revised verdicts
Correctness:
- 捺: CLEAN (carried)
- 押捺: CLEAN (carried; attribution now verified)
- 捷, 敏捷, 斐, 斐然: UNVERIFIED, policy fit only (untagged row justification not in the packet); linguistic content CLEAN
- 敦: UNVERIFIED, policy fit only (variant-spelling support through 惇厚); linguistic content CLEAN
- 於, 正義の名において: UNVERIFIED, policy fit only (variant-spelling support plus untagged justification); linguistic content CLEAN
- Retained kanji/敏, 押, 然, 正, 義, 名 and words/惇厚, 速い, 押す: CLEAN (carried; the changed passages are not affected by the policy-fit question)

Scoped coverage: CLEAN for all 18 scopes (carried). The comparison bodies confirm that the distinctions the new articles rely on are actually taught where they are linked.

Narrowed statement (replaces the catalog-screen conclusion)
My catalog-words greps were selected title/word searches. They are not evidence that no quiz collision exists. Consistency and quiz safety (distractor and exclusion collisions, typing alternatives, navigation, counts, manifest integration) are not assigned to me and are not reviewed.

Optional
- Item 1 is withdrawn.
- Items 2–4 are carried unchanged: 捷い はしっこい; the 斐然 study example; the rhetorical first-person example in 正義の名において.

Limits
- The author ledger and row justifications were withheld by design, and the selection-rule comment (6971336084) is not in the packet. The three UNVERIFIED policy fits stay open until the coordinator checks them against those records.
- The fetches were current pages read on 2026-12-07, not pinned captures.
- Stroke evidence, the mechanical supplement and the remaining comparison articles were not read.

Model exposed to me: Claude Opus 5.5 (claude-opus-5.5).