# Snapshot
5aa25308b8f16e25c5e719fcb3f166ffd3d8f49c. Reviewer: Claude Sonnet 5.5. Facet: correctness and scoped coverage only.

# Scope
- **Shared sample:** all 20 files, 10 kanji and 10 word articles.
- **Changed and reused:** changed.txt, changed-full-1/2 and reused-1/2/3. This covers the reused cards for 不, 候, 印, 司, 和, 姓, 定, 御, 素, 結, 軍, 非, しばらく, ぜひ and ぜひとも.
- **Evidence:** primary-1, families-1 to 5, sources-1/2, external-1/2, external-exception-1, labels-1, quiz-1 (support mappings and reading dispositions) and word-reading-targets-1.
- **Not reviewed:** comprehensibility, consistency and quiz safety, auditor code, line endings, manifests and hashes.

# Verdicts
Kanji cards (readings, allocation, formation and look-alike claims):
- 昭, 晶, 暁, 暫, 曹, 朕, 朱, 朴, 朽: CLEAN.
- 是: UNVERIFIED for one claim (F2). Otherwise correct.

Word articles:
- 昭和, 結晶, 暁, 朕, 素朴, 御曹司: CLEAN.
- 不朽, 軍曹: CLEAN, with optional polish (O1, O2).
- 暫定: NEEDS FIX (minor, F1).
- 朱印: UNVERIFIED for the shrine/temple sense (F3). Otherwise correct.

Reused changed articles:
- 不, 候, 印, 司, 和, 姓, 定, 御, 素, 結, 軍, しばらく, ぜひ: CLEAN for the changed passages.
- 非 and ぜひとも: UNVERIFIED for the "normally kana-written" wording (F2).

All the readings and allocations I checked are correct:
- 昭和 ショウ+ワ.
- 結晶 けっ+しょう.
- 暫定 ザン+テイ.
- 軍曹 グン+ソウ.
- 御曹司 おん+ぞう+し.
- 朱印 シュ+イン.
- 素朴 ソ+ボク.
- 不朽 フ+キュウ.
- 暁 as whole-word あかつき. The obsolete あかとき is rightly omitted.

The senses and sense restrictions match the pinned JMdict entries. The 暁 s_inf "usu. as 〜の暁に" and the "anticipated, not yet realized" explanation are correct. All 24 frozen reading dispositions in quiz-1 agree with the cards.

# Findings
No finding changes a learner's understanding of a reading or meaning.

**F1. 暫定 carries an unsupported suru-verb tag.** Minor, demonstrated.
- **Where:** words/暫定.md line 7, `tags: [kango, noun, suru-verb, decisions]`. Line 15, "暫定 means settling on an arrangement provisionally", also reads as verbal.
- **Evidence:** JMdict 1304450 in primary-1 lists only noun (common) and adj-no. It has no vs tag. The glosses are provisional, temporary, tentative, interim.
- **Impact:** the tag implies 暫定する is a valid verb.
- **Remedy:** drop `suru-verb`. Reword line 15 to a noun gloss. Optionally teach the 暫定の pattern, which JMdict supports. Line 32 only warns against 暫定な.
- **Confidence:** high.

**F2. "Normally kana-written" for 是非 and 是非とも is weakly supported.** Minor, unresolved.
- **Where:** kanji/是.md line 40, "是非とも … normally kana-written". The same wording is in the reused 非 card's Common words, as I read it. Line 39 (是非) carries no such caution.
- **Evidence:** the packet's JMdict 1374530 and 1610700 have no "usually kana" tag. Both are ichi1, and 是非 is also news1.
- **Impact:** the claim is directionally plausible, but it is not source-backed in the packet and is inconsistent between lines 39 and 40.
- **Remedy:** soften to "often written in kana", or cite the Daijisen or ぜひ article evidence.
- **Confidence:** medium.

**F3. The 朱印 shrine/temple sense goes beyond JMdict sense 1.** Unresolved.
- **Where:** words/朱印.md line 4 (title), line 15 (Meaning), line 18 (example 2, 寺で朱印をいただいた).
- **Evidence:** JMdict 1328480 has the single sense "red seal". The shrine/temple and 御朱印 claims rest on the author's Daijisen paraphrase in the external files. I could not fetch Weblio, so I did not verify them independently.
- **Impact:** the claim is plausible and consistent with common usage, and it is disclosed as an observation, so the risk is low.
- **Remedy:** keep it if a reviewer with access confirms Daijisen. Example 2 is acceptable, but 御朱印 is the more idiomatic form.
- **Confidence:** medium.

# Optional
- **O1.** words/不朽.md line 18: 功績 is normally left by a person, so a discovery as the subject is slightly stiff. A person subject or 不朽の足跡 would be more natural.
- **O2.** words/軍曹.md line 30: "not the name of every present-day JSDF rank" is weak. 軍曹 is simply not a current JSDF rank. The 曹長 > 軍曹 > 伍長 ordering for the former army is correct.
- **O3.** The 御曹司 dictionary line does not cite JMdict 曹司 (1400370), which supports the "room, then occupant" claim. The related entries it does cite are correct.
- **O4.** The 是 card does not show 是認, 是正 or 是とする (1374520, 1374510, 2856825) for the "right; approve" part of the title, and the title's "approve" has no word card. It also omits Kanjipedia's ただ.しい.
- **O5.** Several Kanjipedia outside-table readings are omitted from the cards: 昭/晶 あき.らか, 朱 ス, 暫 しば.し, 朽 すた.れる, 朴 すなお, 曹 つかさ/ともがら, 朕 われ/きざ.し. They are recognition-only and not required.
- **O6.** The 暁 title's "hoped-for outcome" is narrower than JMdict's neutral "event; occasion". It is consistent with both examples and the author's Daijisen observation.

# Limits
- My one web fetch (Weblio 朱印) was denied. No public page was independently checked, so all Daijisen and Kanjipedia claims rest on the packet's author paraphrases.
- No native-speaker, device or Android verification.
- I judged kanji look-alike and component claims visually from general knowledge.
- I did not read labels-2/3, comparison, gate, auditor, manifest, line-endings, inventory or word-reading-proof files.
- Line numbers count from the first `---` of each article, excluding the packet's "FILE" header. The 非 card quote is from my reading notes and is not line-cited.
- Unassigned facets were not reviewed. No model ranking.
