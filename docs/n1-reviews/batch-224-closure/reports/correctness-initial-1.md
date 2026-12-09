B224 blind correctness + scoped-coverage review — candidate 0d7cd4a40c5fa86d458028351cac489d23d5cb52 (parent f31da40f8cbaf522ada0a15c8e75bb4233a81b39). Reviewer model: Claude Opus 5.5 (claude-opus-5.5). Read-only; one direct tool call per turn; no agents/parallelism; no denials encountered.

VERDICT TABLE (correctness | scoped coverage)
| Path | Correctness | Coverage |
|---|---|---|
| kanji/稀.md | CLEAN (one Low advisory, F1) | CLEAN |
| kanji/稜.md | CLEAN | CLEAN |
| kanji/穣.md | CLEAN | CLEAN |
| kanji/竣.md | CLEAN | CLEAN |
| words/稜線.md | CLEAN | CLEAN |
| words/豊穣.md | CLEAN | CLEAN |
| words/竣工.md | CLEAN | CLEAN |
| kanji/工.md | CLEAN (changed lines + direct interactions) | CLEAN |
| kanji/線.md | CLEAN (changed lines + direct interactions) | CLEAN |
| kanji/豊.md | CLEAN (changed lines + direct interactions) | CLEAN |
| words/まれ.md | CLEAN (changed line only) | CLEAN |
No Blocking/High/Medium findings.

ACTIONABLE FINDINGS
F1 — Low — kanji/稀.md Metadata line (link label "Digital Daijisen and *Jitsū*, 稀" → kotobank.jp/word/稀-472007); also 04-declarations publisherHeadings for 稀 (two デジタル大辞泉 sections: まれ【×稀／▽希】 and き【稀】［漢字項目］) and sourceContexts "まれ".
- Evidence: two fresh fetches of that URL (percent-encoded and raw) today returned only 精選版 日本国語大辞典 (まれ【稀・希・罕】) and 普及版 字通 (稀); no デジタル大辞泉 section appeared. The same fetch method did return Daijisen sections on the 稜, 穣, 竣, 稜線, 豊穣 and 竣工 pages, so this is page-specific. The ledger (24) records that page captures vary and that it holds a 2026-12-09 capture hash; I could not reproduce that capture.
- Consequence: low. No claim in the 稀 card body depends on Daijisen (body claims rest on Kanjipedia, Shin Jigen as cited by Kanjipedia, Jitsū and JMdict, all confirmed below). Only the source label may be inaccurate for current readers, and the page actually shows Seisenban, which the label does not name.
- Remedy (choose one): re-confirm against the saved capture; if Daijisen is currently not served, relabel to "*Seisenban Nihon Kokugo Daijiten* and *Jitsū*, 稀" (and align the declarations), or keep the label with the capture hash as provenance.
- Confidence: medium (fetch variance is plausible; absence observed twice).

FRESH SOURCE CHECKS (performed by me today, short paraphrase only)
- Kanjipedia 稀: on キ・ケ; kun まれ・うすい; two senses (rare / thin-sparse, with 稀有 and 稀薄); 希 is the 書きかえ字; なりたち cites 角川新字源 (形声, 禾 + 音符希). Card claims all match.
- Kanjipedia 稜: on リョウ・ロウ; kun かど only; three senses (corner/edge; みいつ, majestic authority, 稜威; vigor); なりたち cites 新字源: 形声 禾 + 夌, originally the 俗字 of 棱. Word list includes 〈稜威〉(いつ). Card matches (いつ row correctly attributes the reading to KANJIDIC2 and the word 稜威 to Kanjipedia).
- Kanjipedia 穣: on ジョウ; kun みのる・ゆたか (no わら); old form 穰; sense = grain ripening richly, 豊穣; 新字源 形声 禾 + 襄 (abbreviated). Matches.
- Kanjipedia 竣: on シュン; kun おわる; senses ① end/complete (竣工, 竣成) ② stop/stay; 新字源 形声 立 + 夋. Matches; "Kanjipedia gives only シュン" true.
- Kotobank 稜: Daijisen 漢字項目 (かど; 稜線, 山稜, 岩稜) and noun りょう【×稜】 sense 2 = polyhedron edge where two faces meet; Jitsū gives 正字 with 木-type form. Matches card.
- Kotobank 稜線: Daijisen = line running peak to peak, 尾根; 類語 include 尾根, 山稜, 分水嶺. Seisenban ① ridge line; ② = りょう（稜）②. Card's "second, technical sense ... same as 稜" matches.
- Kotobank 穣: Daijisen 漢字項目 = grain ripens richly, 豊穣; Jitsū: old form 穰 with 襄 sound, "used mostly in the 豊穣 sense". Matches.
- Kotobank 竣: Daijisen 漢字項目 シュン only, sense = construction ends; Jitsū: 立 = a person standing in a fixed place. Matches.
- Kotobank 竣工: Daijisen = completion of building/civil-engineering work, 類語 完工・竣成・落成; Seisenban glosses 竣 as "end" in a parenthetical; 家とインテリアの用語がわかる辞典 gives ⇔起工. All four card attributions match.
- Kotobank 豊穣: Daijisen [名・形動], examples include 五穀豊穣を祈る and 豊穣な（の）秋; 類語 豊作・満作・豊熟. Jitsū present. Matches exactly.
- Issue 60 comment 7058679348 point 4 (read via gh API): all three new word articles have the required shape (title, kanji, curated quiz_exclusions, meaning + two examples, how the kanji combine, synonyms/antonyms, distinctive meaning, Dictionary line with JMdict entry/sense and Daijisen entry), no jlpt field, and they link every kanji with a card.

PACKET-EVIDENCE CHECKS (accepted from supplied files, not freshly fetched)
- JMdict (05, 06, family packets): 1604280 稀/希 まれ, kana-usually, ichi1/news1/nf24; 1627190 豊穣 n/adj-no/adj-na, 豊穰 marked outdated; 1796010 稜線 untagged, りょう線 search-only; 1341260 竣工 news2/nf47, n/vs/vi, 竣功 rarely-used form; 2558030 稜 "edge; angle" + "ridge (e.g. of a mountain)"; 2863368 御稜威 みいつ honorific + poetical; 1453920 童 わらべ/わらわ dated; 1396660 疎ら まばら kana-usually; 1548780 落成 "completion (of a building)"; 1780770/1222880/1591380/1663670/1593150/1616280 spelling orders match the 稀 card's "also written"/"listed after" statements. All match.
- KANJIDIC2 reading sets (稀 キ ケ/まれ まばら; 稜 リョウ ロウ/いつ かど; 穣 ジョウ/わら ゆたか; 竣 ドウ シュン/わらわ わらべ おわ.る): accepted as recorded in front matter, gate-reading_options and 20-sparse-binding; not freshly checked (one jisho fetch attempt returned only navigation chrome).
- Reading allocation: each new kanji quizzes only the reading used by its declaring article (稀 kun まれ via words/まれ.md; 稜 リョウ, 穣 ジョウ, 竣 シュン via the three new words); all other readings are source-only, and the Kanjipedia-only うすい/みのる are explained but not added to metadata. Consistent with 04 curatedProjection and readings.
- Reciprocity: the 7 required pairs in 04 are present in the text (稀↔まれ, 稜/線↔稜線, 穣/豊↔豊穣, 竣/工↔竣工).
- 15-links: 95 local links checked, all external links 200 (accepted as recorded; I did not independently confirm words/峰.md, 分水嶺.md, 地平線.md, 水平線.md, 頂上.md, 凶作.md, 収穫.md, 豊富.md, 豊か.md, 完成.md exist).

RETAINED PATHS: changed passages and direct interactions
- kanji/工.md: 竣工 added to the コウ row and Common words; しゅんこう uses コウ, which is correct; the metadata JMdict 1341260 addition matches. The existing グ/selective-table text is unchanged and out of scope.
- kanji/線.md: 稜線 りょうせん added to the セン row and Common words; correct; JMdict 1796010 added.
- kanji/豊.md: 豊穣 ほうじょう added to the ホウ row and Common words; correct, with no conflict with the ブ/とよ notes; JMdict 1627190 added.
- words/まれ.md: only the 稀 spelling sentence now links ../kanji/稀.md; reading, examples and exclusions are unchanged. The unchanged Weblio citation was not re-checked.

TRANSLATED EXAMPLES (new words): all six are natural Japanese, the kana readings match, and the English is faithful (豊穣 ex.1 renders 五穀豊穣 loosely as "an abundant harvest", which is acceptable). None reproduces a dictionary example: Daijisen's 新社屋が竣工する and 豊穣な秋 phrases appear only as short cited phrases, not as card examples.

OPTIONAL (non-blocking)
- O1 words/稜線.md Meaning: Seisenban sense ② is "= 稜②" (the mathematical edge where two faces meet); its own attestation is a ceiling–wall junction, so "the line where two surfaces meet" would be slightly broader and closer than "two faces of a solid". This is wording only.
- O2 kanji/稜.md Meaning: Daijisen's noun 稜 sense 1 is simply "corner/edge"; the card mentions only sense 2 (polyhedron edge). This is accurate as worded.

LIMITS / WHAT I READ
- Read in full: shared-read-list.json, 00-readme.txt, 01-snapshot.json, 02-articles-01.txt, 02-articles-02.txt, 03-retained.diff, 04-declarations.json (ranges 1–200, 201–400, 401–600 and 601–771; returned through line 771), 05-selected-families.xml, 23-citation-declarations.json, 24-ledger-limits.json, 06-family-lookup.json and 15-links.json.
- Partial reads: family-packets-01 478–600, family-packets-02 50–100 and 738–790, family-packets-03 286–320; grep for ドウ/わらわ across the packet.
- Not read: 08–14, 16, 18–22, gate-* (except the one grep hit), quiz/typing slices and renders (b224-0d7cd4a40c5f-render). Selector, typing and option-ambiguity results and visual rendering are outside this review and unverified by me. I did not verify the inventory.json sha256. No device or font checks.