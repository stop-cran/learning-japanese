B198 blind linguistic-correctness review — report

## Snapshot
- Snapshot 181eda62b441b4be3b8df5c191a7a81acfed2cc5, base 3011533ca283f8ee0205272ed98da8b37610b61b, contentVersion 73bb8acb2faaeaa9. The candidate is unpublished. I used the immutable COMMON packet in place, read-only.

## Scope
- **Read in full, one view call each, serially, every extent complete (no truncation or denial):**
  - snapshot.txt, rubric-01, format-01
  - common-01..04 (all 23 new articles)
  - reused-01..03 (all 14 reused articles), changed-01..02
  - frozen-01
  - families-01..08 (all 141 families)
  - primary-01..02, external-01, quiz-readingDispositions-01
- **Other requests:** one grep over common-0*.txt to get line numbers, and one fresh retrieval (kotobank 阻む, Seisen-ban Nikkoku).
- **Facets:** (1) linguistic correctness; (2) scoped coverage of that review.
- **Model:** my system context identifies me as Claude Opus 5.5 (claude-opus-5.5). I cannot independently verify the runtime dispatch.

## Verdicts
- Linguistic correctness: **CLEAN**. One optional naturalness suggestion; no blocking or required defect.
- Scoped coverage: **CLEAN** within the bounds in Limits.

## Findings
No required fixes.

**Verified against primary sources:**
- **Frozen readings.** All 20 KANJIDIC2 readings, grades, radicals (金167/門169/阜170) and stroke counts match the cards.
- **Reading dispositions.** 15 readings are selected and each links an article whose exact spelling and reading come from the cited entry. Five are source-only (レン, ケン, おさえ, けみ.する, あらそ.う) and are qualified as recognition-only. Dispositions match the families (1613650 おさえ = 抑え/押さえ; 2113400 閲する えっする/けみする; 1400620 争う with no 闘う spelling).
- **Dictionary claims checked:**
  - 戦う/闘う "esp." split matches 1596960.
  - 鎮める/静める and 鎮まる/静まる "esp." notes match 1594280 and 1594270.
  - 閑散 is adv-to, adj-na or n (1215700); 閑散としている/とした is licensed (Daijisen also cited in external-01).
  - 鍛練 is a variant (1419170); 精錬 has a "training" sense restricted to 精錬 (1380250).
  - 鎌をかける (1852260), and 鎌 sense 2 "leading question" (1632980); 大鎌 おおがま (1861970).
  - 閑 (ひま) and 閑か are rare kanji forms (1577280, 1381820).
  - 門 かど "house; family" (2868800); 文鎮 (1622140); 閣下 (1206280).
  - 鎮 しず (2249270): archaic Buddhist "a weight". The card's wording is acceptable; strictly, that sense covers ちん as well and しず is tagged obsolete kana.
  - 陛下 (1508740): Your/His/Her Majesty, honorific.
- **Kana, okurigana and conjugation:** えつらん, ちんあつ, とうそう, そし, かっか, はばつ, たんれん; 阻んで (godan む→んで), 鍛える/鎮める (ichidan): all correct.
- **Examples:** all are grammatical and their translations accurate (内閣は新しい方針を決めた / その政党には複数の派閥がある / 体を鍛えています / 鎌で草を刈ります / 怒りを鎮めた / 暴動を鎮圧した / 閑散としていた / 古い新聞を閲覧した / 賃上げを求めて闘争を続けた / 侵入を阻止した / 皇后陛下が式典に出席された).
- **Reused-file diffs** (下 争 内 圧 戦 散 止 派 覧 錬 静; 戦い 戦う 静まる) add links, metadata and 闘/鎮 alternate-spelling sentences only. These are consistent with 1596950, 1596960 and 1594270; no linguistic problem.

## Optional
**O1 — low severity, linguistic correctness (naturalness); words/阻む.md, about line 17 (packet common-03.txt:245).**
- **Text:** 倒れた木が道を阻んでいる — "A fallen tree is blocking the path."
- **Issue:** 阻む centres on stopping an advancing party. Fresh retrieval, Seisen-ban Nikkoku: "進んでくる相手を押えとどめる". The stronger collocation is 行く手/進路/通行を阻む. 道を阻む is attested but less idiomatic, and for a static obstruction ふさぐ is the default.
- **Learning impact:** small. A learner may over-generalise 阻む as "block (a road)".
- **Remedy (optional):** 倒れた木が行く手を阻んだ / 大雪が登山者の行く手を阻んだ.
- **Confidence:** medium-low. This is a naturalness preference, not an error.

**O2 — informational, words/陛下.md, about line 15 (packet common-04.txt:16).**
- **Text:** "used for an emperor, empress, king or queen."
- **Assessment:** correct per 1508740 ("Her Majesty") and for reigning queens (女王陛下). Japanese imperial 女王 (princess, 1345020 sense 4) are styled 殿下, not 陛下.
- **Remedy:** none required. Optionally add "(reigning) queen".

## Limits
- **Not read:** comparison-01..39 article bodies, source-record-01..03, pin-01, mappings, and MECHANICAL\snapshot.txt. None of my claims depend on comparison-article prose; the cross-referenced spelling and sense facts were checked in the families.
- **Unchanged historical prose** in the reused articles is reviewed only as far as this change relies on it.
- **Not certified:** consistency or quiz safety, rendering, the raw lint (red: 42 errors / 40 warnings, per the brief), Android, or corpus frequency.
- **Out of scope (consistency):** the 戦い/戦う/静まる word metadata lists only 戦/静 while linking 闘/鎮 spellings. I did not assess this.
- **No native-speaker validation.** The fresh retrieval covered only the 阻む sense description.