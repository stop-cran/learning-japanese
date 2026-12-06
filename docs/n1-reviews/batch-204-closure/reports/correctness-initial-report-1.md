B204 N1 BLIND CORRECTNESS REVIEW — REPORT

## Snapshot
- Snapshot 33545cd8713e21c077d80b8c9db8cc82700bb4ff; base 46ef1be9…; contentVersion 5026189a7eeb2065.
- The common inventory SHA256 matched: ca0c172e…f96f68.
- The mechanical supplement was not opened, so its inventory hash (5952e492…a235) was not verified. See Limits.

## Scope
Read in place, all serially:
- snapshot.txt and inventory.json.
- In full: common-01 (6 kanji) and common-02 (6 words).
- changed-01 (the exact retained diff) and reused-01 (the 6 retained cards).
- support-policy-01, frozen-01, n1-contract-01, dictionary-index-01 and scope-01.
- families-01 through families-05, in full.
- primary-01, which holds all six primary JMdict entries: 1235860, 1321590, 1561900, 1588680, 1598520 and 1646370.
- source-record-01: the first shard, which ends mid-file.
- The comparison article kanji/匠.md (comparison-04, read in full with 叔, 叙, 口, 右 and 吉).
- Targeted grep of content-contract-01 and format-01 for the tag and `phonetic` field rules.

My own fresh retrieval on 2026-12-06, separate from the supplied observations:
- University of the Ryukyus president page.
- kotobank 字通 匡 (477597).
- Kanjipedia 叡 (0000401400).
- kotobank 匡正, covering Digital Daijisen, 精選版日国 and 字通.

Not read:
- source-record-02, external-01, pin-01, stroke-evidence-01, rubric-01, article-bindings-01, the quiz-* files and catalog-scope-01.
- The comparison articles other than 匠. 巨, 臣, 偉, 俵, 督, 叔, 矯正, 訂正, 修正, 忍ぶ and 邦人 were located but not read, apart from 叔 and 叙, which happened to share a shard with 匠.

## Verdicts

| Facet | Correctness | Scoped coverage |
|---|---|---|
| Kanji metadata (readings/okurigana, radical/number, strokes, grade, JLPT) | CLEAN against the frozen KANJIDIC2 data for all six | CLEAN |
| Structure/phonetic fields | CLEAN; `phonetic` may be omitted (content-contract-01:108; format-01:55) | CLEAN |
| Origin claims | CLEAN: 字通 匡 = 形声 with an image-only phonetic (fresh retrieval); Kanjipedia 叡 = 会意 from 目 and an abbreviated 㕡, listing かしこい (fresh retrieval) | CLEAN |
| Kanji Notes, comparisons and distractors | NEEDS FIX: finding F1 | UNVERIFIED for comparisons whose articles I did not read |
| Word identity, sense, spelling, type and inflection (6 words) | CLEAN | CLEAN |
| Examples and translations | CLEAN: natural; 叡知 tagline verified; 匡正 example is original, not copied from Daijisen | CLEAN |
| Reading allocation and source-only rows | CLEAN for what I inspected | UNVERIFIED for quiz-side dispositions (quiz-* files unread) |
| Retained diff (人 天 射 心 正 知) | CLEAN: only adds a common-word line and a metadata id; 射's metadata collapsed onto one line, as policy requires | CLEAN |

Overall: correctness is NEEDS FIX because of F1; scoped coverage is CLEAN with the UNVERIFIED portions above.

## Findings

### F1 — Medium — kanji Notes/comparison — factual error
- **Location:** repository kanji/匡.md:50 (packet kanji-匡.md:51).
- **Claim:** "Compare the 王-like interior with 工 in [匠](匠.md)."
- **Why it is wrong:** 匠 is 匚 + 斤. It does not contain 工. The comparison article kanji/匠.md (comparison-04) never describes a 工 interior; it mentions 工 only as a related craft kanji.
- **Learning impact:** this is a shape-discrimination note for a meaning-quiz distractor (匠 is in `distractors`), so it teaches a false visual cue.
- **Remedy:** say "斤 in [匠]" or "斤 (axe)". Alternatively, contrast 匠 with 工 as a related craft kanji, not as an interior shape.
- **Confidence:** high.

### F2 — Low/optional — 偲ぶ Distinctive meaning — precision
- **Location:** words/偲ぶ.md, Distinctive-meaning paragraph. Packet lines 53–57; the repository offset is unconfirmed.
- **Issue:** the article cites JMdict's "usually written in kana" note correctly (sense 2: uk, "usu. in the passive as しのばれる"). However, its own model phrase 人となりが偲ばれる is written in kanji.
- **Related evidence:** JMdict also has a separate entry, 2427880 偲ばれる, glossed "to be brought to mind" with an xref to 偲ぶ・1 (sense 1, not sense 2).
- **Impact:** small. A learner may not see which sense the example illustrates.
- **Remedy (optional):** add one clause, for example "often written しのばれる", or tie the example to 2427880.
- **Confidence:** medium.

No other errors found in what I read. Checks that passed:
- **偲ぶ:** godan-bu and `transitive` match 1321590 senses 1–3. The "archaic praise sense 3" wording is accurate.
- **倭人 (1561900):**
  - Sense 1 is a historical term with the note "used in ancient China".
  - Sense 2 is restricted to 和人 (stagk).
  - The article's statement that 和人 is also a spelling of the historical sense is correct, because sense 1 has no restriction.
- **叡知:** 1588680 lists 叡知 with no ke_inf flag. The tagline 「島の叡知を世界へ、未来へ」 is confirmed verbatim on the president page.
- **匡正:**
  - 1235860 is n/vs/vt, matching the article.
  - The article says Daijisen's example concerns a rich–poor gap. That is accurate: the example is 河上肇『貧乏物語』, 貧富の懸隔.
- **Rare-form handling:** 佑ける and 倖せ are marked rare in JMdict, and the cards correctly exclude them from practice.

## Untagged-support decisions
For each of the four:
- Its JMdict k_ele and r_ele carry no `*_pri` tag.
- The selected spelling and reading carry no ke_inf or re_inf rarity, irregular or outdated mark.
- The reading is a KANJIDIC2 on reading of the new kanji.
- The partner kanji already has a card.
- No JLPT level is assigned.

| Word | JMdict entry | Decision | Rationale |
|---|---|---|---|
| 天佑 てんゆう | 1598520 (天佑/天祐) | ACCEPT (row-specific) | The headword spelling, unflagged. It is the most transparent ユウ word with an existing partner card (天). The alternatives are worse: 天佑神助 (1440430) is longer; 佑助 (1539010) has a new partner; 神佑 (1884290) is marked rare term. |
| 射倖心 しゃこうしん | 1646370 | ACCEPT, qualified | 射倖心 itself is untagged and unflagged. news2/nf46 belong only to 射幸心 and do not transfer. It is the only non-archaic, non-rare 倖 word with existing partner cards (射 and 心). The article should keep treating 射幸心 as the more usual spelling, but I did not check the article text for that. |
| 匡正 きょうせい | 1235860 | ACCEPT (row-specific) | The single spelling, unflagged; it supplies キョウ. The alternatives are weak: 匡救 (1618230) is also untagged and its partner needs checking; 匡体 is search-only. Both Daijisen and 精選版日国 head the word. |
| 叡知 えいち | 1588680 | ACCEPT, qualified | 叡知 is an unflagged k_ele. news1/nf22 belong only to 英知 and do not transfer. There is a real publisher-level usage (the Ryukyus tagline, fresh retrieval). 叡智 is equally unflagged and is the Kanjipedia headword (▲叡▲智). This should be acknowledged as the other spelling, which I did not verify in the article text. |

The tagged supports pass:
- 倭人: news2/nf31 on 倭人.
- 偲ぶ: news2/spec1.

## Optional
- 叡.md:51 "目 in the lower part": 目 sits lower-left, under the 㕡-derived element. Consider "lower left".
- 匡 also has kun すくう and ただす in 字通. The source-only labelling is fine.

## Limits
- The mechanical supplement folder was not opened, and its inventory hash was not verified.
- Unread files: source-record-02, external-01, pin-01, stroke-evidence-01, rubric-01, article-bindings-01, the quiz-* files and catalog-scope-01.
- Not verified as a result:
  - Quiz option vectors, reading dispositions, support mappings and reciprocal pairs.
  - Stroke evidence.
- Comparison articles beyond 匠, 叔 and 叙 were not read. Claims about 巨, 臣, 偉, 俵, 督, 矯正, 訂正, 修正, 忍ぶ, 慕う and 邦人 were checked only against my general knowledge and the JMdict families.
- Kanjipedia 佑, 倖, 倭 and 偲 were not freshly retrieved. I relied on the supplied source-record-01 observations for them.
- No visual inspection: Kanjipedia and 字通 gaiji and old-form images were not viewed.
- I did not interpret dictionary rarity symbols. The × in Daijisen's 匡正 heading is noted but not interpreted.
- I am not making any claim about the response model.