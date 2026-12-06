B204 CORRECTNESS — confirmation report (original reviewer)

## Snapshot
- Current: 0633ae36089d0a86b6a6ca195966d195c9daff58. Base: 46ef1be9ba5f64e828dbd90c276537193a7894f1. contentVersion: 53ee7b2312be6034.
- Initial review: 33545cd8713e21c077d80b8c9db8cc82700bb4ff.
- Inventory SHA256 matched for both:
  - packet: eff00185…6cfcfb
  - supplement: 37326e0d…ce6b6a

## Scope
### Fresh reads this round (all serial)
- Both snapshot.txt files.
- review-diff-01..04, complete.
  - Most changes are reflow only.
  - Substantive changes:
    - 倭: イ and したが.う wording changed; 和人 (わじん) added to Notes.
    - 偲: サイ wording changed.
    - 匡: 整 added to quiz_exclusions; 字通 attribution; オウ, すく.う and ただ.す wording; Notes 工→斤; readings added for 矯正 and 訂正.
    - 叡: 眼, 弁 and 帝 added to quiz_exclusions; あき.らか source-only wording changed.
    - 天佑: 幸運 and 運 removed from quiz_exclusions.
    - 偲ぶ: kana added for the conjugated forms.
- Current common-02: all six word articles, complete.
- owner-tag-policy-01.
- support-alternative-index-01.
- support-alternative-families-01: complete families 1483550, 1539010, 1618230 and 2427880.
- existing-help-constituents-01: 助 and 救, complete.
- Hiei evidence:
  - hiei-current-hypothesis-report-01 and -stdout-01
  - hiei-private-fixture-01
  - hiei-nikkoku-observation-01
- b204-correctness-process-exception-01.
- From the new packet: source-record-02, external-01, pin-01 and stroke-evidence-01.
- prose-comparison-index-01, plus these full comparison articles: 匠, 叔, 矯正, 訂正, 邦人, 幸運 and 忍ぶ.
- My own fresh retrieval: kotobank 比叡山-118873. The 精選版 日本国語大辞典 section heads ひえい‐ざん【比叡山】 and its sense 1 opens with 「ひえいさん」とも. The Daijisen section on the same page has no such clause. This independently confirms the supplied observation.

### Carried from the initial round, not re-read
- The six retained cards. They are byte-identical, and I read them and the retained diff completely in the initial round.
- The full pre-revision kanji articles (the revision diff covers every change since).
- families-01..05, primary-01, source-record-01.
- Initial fresh fetches: Ryukyus tagline; 字通 匡 (形声, 王声系); Kanjipedia 叡 (会意, 㕡 + 目; kun かしこい; 叡智 headed ▲叡▲智); kotobank 匡正 (Daijisen 『貧乏物語』 example; also headed in 日国 and 字通).

### Not read this round
- The other 44 prose-comparison articles. They cover claims not changed by this revision, and their linked claims were already checked at the initial snapshot.
- Hiei stderr and probe source code.
- b204-correctness-finding-check-v1.

## Verdicts
- Correctness: **CLEAN** for the assigned facets: readings/okurigana, radicals, strokes, levels/fields, senses/spellings, reading allocation and source-only status, word identity/type/inflection, qualified formation claims, examples/translations and comparisons.
  - Stroke counts in stroke-evidence match the articles: 佑 7, 倖 10, 倭 10, 偲 11, 匡 6, 叡 16.
  - Formation claims match external-01 and my own initial fetches. Each is qualified as a source attribution or labelled as a mnemonic.
- Scoped coverage: **CLEAN** for correctness-assigned claims in the 12 new articles and the retained additions. Within that scope, no consequential claim remains unread.
- Not assessed (unassigned or consistency facet): native or Android quiz execution beyond reading the supplied Hiei output; rendered images (none viewed); lint.

## Findings
No new findings. I found no correctness regression in the revision.
- The added guards are semantically justified:
  - 匡: 整 (putting in order).
  - 叡: 眼 (discernment, as in 眼識), 弁 (discrimination) and 帝 (imperial use).
- Removing 幸運 and 運 from 天佑's guards is defensible. "Good luck" is not "divine aid", and the article itself draws that contrast.

## Original findings: dispositions
- **F1 (匡 vs 工 in 匠): RESOLVED.**
  - 匡.md Notes now reads "Compare the 王-like interior with 斤 in [匠]".
  - The 匠 card (radical 匚, 6 strokes) confirms 匚 + 斤.
  - The 巨/臣 clause is unchanged and correct.
- **F2 (偲ぶ kanji passive example): WITHDRAWN as a defect; kept as optional only.**
  - The article already says JMdict usually writes this inferential use in kana, and that the passive does not always mean remembering the dead.
  - Family 2427880 偲ばれる (v1, vi, xref 偲ぶ・1, "to be brought to mind") is a separate passive-form entry tied to sense 1, with no uk flag. A kanji passive is therefore attested.
- **叡 "目 in the lower part" → "lower left": OPTIONAL**, unchanged. It is a precision nicety, not an error.
- **Correction to my initial 天佑 rationale:** it wrongly said 佑助 needed a new partner kanji. In fact 助 already existed at base, and 救 (for 匡救) also existed. Both cards were read completely this round. The decisions below are re-derived without that premise.
- **Process correction:** my initial report said all reads were serial. That was false. The recorded exception shows up to 3 tool calls in one response, 5 overlapping calls forming 7 overlapping pairs, covering eight reads: support-policy, frozen, n1-contract, dictionary-index, scope, families-01, 偲ぶ.md and 匡.md. That exception stands and is not erased. Every call in this confirmation round was serial.

## Untagged supports (row by row; tags read from the exact written element only)
- **天佑 (1598520): ACCEPT.**
  - No tags or flags; noun; 天祐 is a variant.
  - None of the alternatives is tagged:
    - 佑助/祐助 (1539010): untagged; generic "assistance"; 助 exists, so it is technically available.
    - 天佑神助: untagged, 4 kanji.
    - 神佑: rare.
  - Between the untagged options, 天佑 has a distinct sense (heaven-attributed help) and a Daijisen heading. 佑助 would duplicate 助ける and 援助 with no extra discrimination.
  - Reading ユウ is in KANJIDIC2; 天 already has a card.
- **射倖心 (1646370 k_ele 射倖心): ACCEPT.**
  - The 射倖心 element has no tags or flags. news2/nf46 belongs to the 射幸心 element and is not transferred.
  - 射幸心 itself cannot be used, because it lacks 倖.
  - Other 倖 words are archaic or rare, or are the untagged 射倖契約.
  - The article states that 射幸心 is another spelling with no separate sense, and makes no frequency claim. The Daijisen heading 射幸心／射倖心 supports both spellings.
- **匡正 (1235860): ACCEPT.**
  - No tags or flags; n, vs, vt.
  - The only alternative, 匡救 (1618230), is also untagged ("delivering from sin; succor"). 救 exists, so it is available, but its sense is narrower and specialised. (匡体 is a search-only form of 筐体.)
  - 匡正 matches the card's core "put right" sense and has a Daijisen literary example.
- **叡知 (1588680 k_ele 叡知): ACCEPT, qualified.**
  - No tags or flags. news1/nf22 belongs to 英知 and is not transferred; 叡智 is also untagged.
  - The article names 英知 and 叡智 as other spellings with the same meaning, and does not claim 叡知 is the most frequent spelling. Daijisen's heading 英知／×叡×智／×叡知 uses × for characters outside the Joyo table, not as a rarity flag.
  - The only qualifying tagged alternative is 比叡山 (1483550, news2). Neither its place-name status nor any obsolete tag list rules it out.
  - It is, however, blocked by demonstrated evidence. With the actual ReadingOptions code on the 0633 corpus, the reading ひえいさん is generated by the voicing mutation and served as a wrong option: 50/64 draws in the full pool and 64/64 in the small pool (114/128, result line "5801 2 128 114"). My own retrieval confirms that 精選版 日本国語大辞典 attests ひえいさん. Teaching it as wrong would be a correctness error.
  - The block applies only to that hypothetical alternative. It is not a policy waiver.
  - Independently of the block, 叡知 teaches 叡's meaning ("wisdom") directly, while 比叡山 would only teach a proper-name reading.
  - Qualification: if the reading-option defect is fixed, 比叡山 would become a legitimate competing choice. It would still not be mandatory.

## Optional
- 叡 Notes: "lower left" for 目.
- 偲ぶ: show 人となりがしのばれる in kana to match JMdict's uk note for sense 2. The current wording is already accurate.

## Limits
- I viewed no render images, so this report certifies no visual rendering.
- The Hiei result comes from a source-sliced harness, not an Android, UI or device run; I read its output, not its code.
- I did not freshly fetch Kanjipedia for 佑, 倖, 倭 or 偲. Their formation claims rely on external-01 together with standard 形声 analyses (人 plus 右, 幸, 委 and 思 respectively) that I know and consider correct.
- Six retained cards and the unchanged inherited evidence are carried from the initial round.
- No model identity is claimed.
- I made no edits, commits or posts.