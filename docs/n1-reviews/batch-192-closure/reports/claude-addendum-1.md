B192 correctness / scoped-coverage ADDENDUM (continuation; original report preserved, unchanged, as the earlier partial report)

SNAPSHOT: 7f7be7b49fd1bedfcded94a8eab2bf07402a1dd4 (base f2aa86a0…, contentVersion 73a73511f76a6f25), unchanged.

SCOPE
- Process: this continuation used ONE tool call per response, strictly sequential. The original round was NOT serial (parallel/batched calls) and I do not describe it as such.
- Fresh SERIAL reads (this round): snapshot.txt; all 10 kanji-*.md (該 誉 誠 諭 諮 諾 謀 謁 謄 謹); all 15 words-*.md; changed-01 and changed-02 in full; reused-01 lines 1–~170 (厳, 反, 名, 問 start), reused-02 lines 1–120 (当, 慎, start of 教), reused-03 lines 1–70 (許, start of 陰). Remaining tail of reused-01/02/03 (rest of 問, 教, 実, 本, 見, 陰, ほめる, 反-adjacent baseline prose) was NOT re-read serially; those articles' actual edits are fully covered via changed-01/02 and I claim no exhaustive review of baseline prose.
- Sources FRESHLY INSPECTED this round (live): Kanjipedia 該, 誉, 誠, 諭, 諮, 諾, 謀 (partial header), 謁, 謄, 謹; kotobank Digital Daijisen 教諭. Packet XML families read this round: 2862739, 1580555, 2407950, 2603500, 2603510, 2603520, 1520050, 1600660, 2185000, 2194350, 1598000. Packet primary-01 / frozen / source-record / external-01 are SUPPLIED OBSERVATIONS (read earlier, not independent verification).
- NOT claimed: that all 229 families were freshly reviewed. Fresh XML review is limited to those listed above plus the 謁 family from the original round.

GAP CLOSURE
1. 諾 variants (families-11): 2407950 諾う/肯う/宜う うべなう (godan, "dated term", assent/accept); 2603500 諾 だく noun "agreement/assent" (+Norway abbreviation); 2603510 宜/諾 むべ/うべ adverb "truly", archaic, 諾 rarely-used form; 2603520 諾 お/う/せ archaic interjection. Card note ("dated 諾う; むべ/うべ and お/う/せ separate entries") MATCHES. Kanjipedia 諾: ダク, 外うべなう, 会意形声, 若 variant = "したがう" not "young": matches. CLOSED.
2. 謀 (families-08/10/11): 1520050 謀 はかりごと (news2/nf34; 籌 rarely-used form) noun plan/scheme/stratagem/plot/trick; 1600660 図る/謀る はかる — sense "to plot/conspire/scheme" tagged s_inf "esp. 謀る", sense "aim for/strive" stagk 図る only, "deceive/trick/take in" present; 2185000 謀る たばかる — sense 1 "usually kana", deceive; senses 2–3 archaic (think up/discuss). Card claims MATCH: はか.る planning vs 図る-only striving; たばか.る deceive/usually kana/planning senses archaic; はかりごと noun. Note 1600660's third sense (deceive/trick) is also はかる under 謀る; the card's はか.る row says only "scheme or plot" – incomplete but not wrong (see Optional O1). Kanjipedia 謀 formation 言+某(sound) confirmed earlier; the header readings (ボウ/ム/はかる) were not in the fetched range, so those are not freshly confirmed (supplied: KANJIDIC2). Source-only rows remain disclosed. CLOSED apart from that header detail.
3. 教諭 non-occupation sense: Digital Daijisen fresh read: 教諭／教喩 [名](スル) 1 "教えさとすこと" 2 (教諭) licensed teacher. The article's "some dictionaries separately record teaching or admonishing under 教諭… not a verb formed from this job title" is correct and attributable to Daijisen (JMdict 1237360 has only the teacher sense; confirmed earlier). Caveat: the article says "not a verb", but Daijisen marks sense 1 [スル] (suru-noun). The practical point (don't use 教諭する for "work as teacher") is right; the unqualified "not a verb" could mislead for sense 1. See O2. CLOSED (no defect).
4. 謀反 separate archaic entry: families-11 2194350 謀反 むへん/ぼうへん, noun, archaic, xref 八虐, s_inf "sometimes むほん", gloss "plotting to overthrow the government (by assassinating the emperor)". Article's description matches; the "sometimes むほん" s_inf slightly softens "not alternates", but the article is about modern usage. CLOSED.
5. Kanjipedia component/origin and additional readings (fresh): 該 形声 言+亥, 外カイ/かねる/そなわる/その ✔; 誉 old form 譽 言+與, 外ほめる ✔; 誠 形声 成, 外ジョウ ✔ (frozen-English admonish/warn NOT supported by Kanjipedia and not taught ✔); 諭 形声 兪 ✔; 諮 会意形声 言+咨, 外とう ✔; 諾 ✔; 謀 ✔ (formation); 謁 旧字 形声 言+曷(カツ→エツ), 外まみえる ✔; 謄 形声 言+(チン→トウ) images 2316/3549, 外うつす ✔; 謹 旧字 形声 言+堇(キン), つつしむ/かしこまる ✔. All "modern-shape mnemonic, not etymology" disclaimers are present and appropriate.

謁見 ADJUDICATION (policy decision)
- Facts verified: JMdict 1175290 untagged (no ke_pri); the 謁 family (1175280 謁する, 2409870 謁す, 1472240 拝謁, 謁える inside 2056520 まみえる) has no tagged 謁 spelling; 見える 1259140 is tagged but is a different lexical item with no 謁 spelling. So no qualifying spelling is displaced.
- Policy reconciliation: my original finding 1 (docs 435–457 lack a "cannot displace" rule) is WITHDRAWN as a defect; it was a citation-location observation. 435–457 is the B159 precedent (伯叔 objected; qualifying 叔母 used; 太后/官吏 accepted with row-specific reasons; 又聞き "usually kana" rejected as a reason). 681–685 is the route: untagged word needs a reviewed row-specific justification. No docs edit needed.
- The recorded rationale (no tagged 謁 spelling found; meaning of superior-audience; エツ+ケン→えっけん; no tag borrowing, no inferred JLPT level, no waiver of review) is factually accurate, is not a rejected-type reason (not "usually kana"), and does not displace anything qualifying. As this facet's reviewer I ACCEPT it. "Review-pending" is satisfied by this acceptance within my facet. No separate owner decision is required by the existing route. Only residual, optional policy question for the owner: whether untagged admissions should in future carry independent frequency evidence beyond "no tagged spelling + useful meaning" — not required by current text. Confidence: medium-high; limited to the discovery being complete in the supplied pinned XML (I verified the family; I did not re-run the discovery).

PER-ARTICLE VERDICTS (correctness / scoped coverage)
Kanji (all N1 new):
- 該: CLEAN / CLEAN
- 誉: CLEAN / CLEAN (誉む 2862739 separate archaic ほむ confirmed)
- 誠: CLEAN / CLEAN (1580555 まこと confirmed)
- 諭: CLEAN / CLEAN (name-only ゆ latent exposure for 唯 憂 裕 雄 露 disclosed, not erased)
- 諮: CLEAN / CLEAN
- 諾: CLEAN / CLEAN (variant families now fresh)
- 謀: UNVERIFIED (narrow: header readings ボウ/ム/はかる/はかりごと on Kanjipedia not freshly seen; supplied KANJIDIC2/external only) / CLEAN. Source-only rows はか.る, たばか.る, はかりごと remain disclosed; quizKunyomi [].
- 謁: CLEAN / CLEAN
- 謄: CLEAN / CLEAN
- 謹: CLEAN / CLEAN (source-only つつし.む disclosed; 慎 contrast verified against 1598000: 謹む "to be reverent" stagk-restricted)
Words:
- 該当: CLEAN / CLEAN (1204700)
- 名誉: CLEAN / CLEAN (1531870, senses 1–3 incl. prefix "honorary")
- 誉れ: CLEAN / CLEAN
- 誠実: CLEAN / CLEAN
- 誠に: CLEAN / CLEAN (真に plain; 寔に/実に/洵に rare; stated correctly)
- 教諭: CLEAN / CLEAN (see O2 optional)
- 諭す: CLEAN / CLEAN
- 諮問: CLEAN / CLEAN
- 諮る: CLEAN / CLEAN
- 許諾: CLEAN / CLEAN
- 陰謀: CLEAN / CLEAN (隠謀 rare noted; sense 2 legal)
- 謀反: CLEAN / CLEAN
- 謁見: CLEAN / CLEAN, with the exception accepted as above
- 謄本: CLEAN / CLEAN (see O3)
- 謹厳: CLEAN / CLEAN
Reused (actual edits only, changed-01/02): ほめる (誉める link + "誉 writes ほ"): CLEAN/CLEAN. 当, 名, 実, 教, 問, 許, 本, 見, 厳 (link + metadata lines): CLEAN/CLEAN. 反 (new ホン row, 謀反 むほん; "table illustrates ハン, ホン and そ.る"): CLEAN/CLEAN. 陰 (イン row now "on, not selected here" with 陰謀; 陰気 retained): CLEAN/CLEAN. 慎 ("[謹] now explains…"): CLEAN/CLEAN (O4). Baseline prose not exhaustively reviewed.

FINDINGS (defects)
- No High, Medium or Low defect established. The sole narrow open item is the 謀 Kanjipedia header readings (UNVERIFIED, low consequence; supplied KANJIDIC2 lists ボウ, ム, はか.る, たばか.る, はかりごと and the article text is consistent with fetched senses/formation).
- Original finding 1 withdrawn (see policy reconciliation).

OPTIONAL (not defects; framework-dependent)
- O1 謀 card はか.る row: add that 謀る (1600660) also carries a "deceive/trick" sense, so the row is not only "scheme/plot"; avoids implying 謀る(はかる) is only planning.
- O2 教諭: "not a verb formed from this job title" could add "although Daijisen sense 1 (教えさとすこと) is a suru noun" to avoid implying no suru use at all.
- O3 謄本: "本 a written document" – 本 here is the original/book sense (cf. 抄本/原本); consider "original text/document" wording.
- O4 慎 card "now explains" phrasing is time-relative; "see 謹" would age better.
- Carried optional from original: 諮る example 2 and 諮問 example 1 addressee wording.

REMAINING CONCRETE GAPS / LIMITS
- 謀 Kanjipedia header readings not freshly seen (above).
- Tail of reused-01/02/03 baseline prose not re-read serially; not claimed.
- Only the families listed above were freshly re-read this round; the remainder of the 229 is supplied observation.
- Consistency/quiz safety and comprehensibility: UNVERIFIED (unassigned), not approved. Disclosed source-only rows, latent/name-only reading cases (incl. 諭 ゆ), red legacy lint, and very/really readability diagnostics are preserved, not erased. No Android/native-phone acceptance claimed. Mechanical evidence is not linguistic approval. No model identity claimed.
