B202 blind correctness and scoped-coverage review. Initial, read-only.

SNAPSHOT
- Candidate: 92667b1f6e4b3459db0bc38f0417984b0c548886
- Base: 8c9644c2
- Selection base: 301651e1
- contentVersion: 2a7f0bb8ad5cb0e3
- Packets: b202-packet-92667b1f6e4b and b202-mechanical-92667b1f6e4b, read in place. I made no edits, wrote nothing to Git, opened no reports and was denied no access.

SCOPE
- Facets reviewed: correctness and scoped coverage only. Comprehensibility, consistency, quiz machinery and UI were not reviewed.
- New articles, read in full (common-01 and common-02): kanji 之, 也, 亘, 亦, 亨; words にわたって, 一之宮, 也, 亨通, 心頭を滅却すれば火も亦涼し.
- Retained articles: I read the full diff (changed-01 and changed-02). I also read all 13 retained articles in full (reused-01..03): 一, 却, 宮, 布, 心, 涼, 渡, 滅, 火, 通, 頭, これ, また.
- Dictionary families: all 41 complete pinned JMdict families (primary-01 and families-01..03) and the dictionary index.
- Comparison articles: the front-matter type and reading of every word comparison article in comparison-16..23, used for the type convention and the おうじ readings. I did not read the kanji comparison bodies in full; see Limits.
- Supplied evidence also read: external-01.txt and frozen-01.txt (the head entries; 之 and 也 metadata confirmed). The card front matter for all five kanji matches KANJIDIC2 as frozen.

VERDICTS (correctness / scoped coverage)
- kanji 之: CLEAN / CLEAN. KANJIDIC readings match. の is the selected reading. This dictionary family writes の with 之 only as a search-only spelling, and 之れ as a search-only spelling of これ. 之く is attributed to Kanjipedia only, with no JMdict claim; I did not freshly verify Kanjipedia.
- kanji 也: CLEAN / CLEAN.
- kanji 亘: CLEAN / CLEAN. The 亘る search-only spelling and the "occ. written 亘る" note on sense 2 of JMdict 1444680 match. 連亘 matches JMdict 1916660 (archaic). Limit L3 applies.
- kanji 亦: CLEAN / CLEAN. また is a rare spelling and every sense is usually written in kana (rK, uk). 如露亦如電 にょろやくにょでん matches JMdict 2413010.
- kanji 亨: CLEAN / CLEAN. The Kanjipedia-only readings (に.る, キョウ, ホウ) are taken from the supplied record; I did not verify them freshly.
- word にわたって: CLEAN / CLEAN. Optional item O1.
- word 一之宮: CLEAN / CLEAN. Findings F1 (type) and O2.
- word 也: CLEAN / CLEAN. Finding F2 is low.
- word 亨通: CLEAN / CLEAN.
- proverb 心頭を滅却すれば火も亦涼し: NEEDS FIX (low) / CLEAN. Findings F1 and F3.
- retained 一, 却, 宮, 心, 涼, 渡, 滅, 火, 通, 頭, これ, また: CLEAN / CLEAN. The bounded additions are accurate. Examples:
  - 滅 + 却 is めっきゃく.
  - 涼し is the シク-type literary adjective form.
  - In 亨通, the reading is noted against 交通.
  - The rK statements for これ and また match.
- retained 布: correctness CLEAN; scoped coverage UNVERIFIED. The distractors changed from 市, 師, 希 (which share 巾) to 右, 左, 内. The new contrast note is accurate. The change is not a B202 linguistic need, and its rationale is a quiz/UI-facet question. I flag it as possible scope drift only, not as an error.

FINDINGS
F1. Low, correctness/metadata. common-02 一之宮.md:5 and 心頭を滅却すれば火も亦涼し.md:5 both say `type: kango`.
- 一之宮 is a mixed reading: イチ, then native の and みや, as stated at source line 30.
- The proverb is a whole sentence with kun readings and grammar. Its own body says it is not one all-on compound.
- Mitigation: the corpus already uses kango loosely for mixed words (布団 and 座布団 are kango in comparison-19), so this is a weak convention, not a hard defect.
- Remedy: either accept the convention, or give the proverb a non-kango type if the schema allows one. At minimum, make sure no reader-facing text derives "Sino-Japanese compound" from this metadata.
- Confidence: medium.

F2. Low, correctness/translation. 也.md:18 says "The traditional explanation is that no fractional amount follows."
- Daijisen (fresh): 「金額にそれ以下の数字がないことを示す」, meaning no lower figures follow.
- Nikkoku seisen (fresh): 「以下の端数のないことを示す」, meaning no odd remainder below the stated figure.
- "Fractional" suggests fractions or decimals. The sources mean no further lower-order or odd amount.
- Remedy: say "that no further, smaller amount follows the stated figure".
- Confidence: medium-high.

F3. Low, correctness/framework. 心頭を滅却すれば火も亦涼し.md:30 (table row) says "すれば is the conditional form of する".
- In this literary or kanbun-style saying, すれば is classical す in its 已然形 (realis form) plus ば. That is a factual "since/when" or general condition, not the modern hypothetical-conditional framework.
- The article already marks 涼し as literary, but this row imports the modern framework without saying so.
- Remedy: "すれば: する/す + ば, 'when/if one ...'; in this literary saying it states a general condition".
- Confidence: medium. The modern reading also gives a usable gloss, so learner impact is small.

OPTIONAL
O1. にわたって.md:42 says "It does not by itself say that an activity continued without breaks."
- The article cites Daijisen 渡る sense 7, which I verified freshly. Sense 7 is defined as 「ある時間・期間とぎれずに引き続く」, continuing uninterrupted.
- The claim is defensible at the construction level: Bunpro's seven-class example and Daijisen sense 5 (range) support it. But it sits next to a citation whose wording says the opposite for the time sense.
- Suggested wording: "Daijisen describes the time use as continuing without interruption; with counted occasions (seven lessons) it covers a series."

O2. 一之宮.md:20–24.
- Example 1 uses 「この地方の一之宮」 after the article stresses the historical province (国). Daijisen sense 2 (fresh) says 一国内…その国で最も由緒.
- Example 2's gloss "meaning a provincial chief shrine" and the line-24 claim "not the name of a particular town" are not settled by a bare sign. Daijisen itself notes 「各地に地名として残る」, that the term survives as a place name in many areas.
- Suggestion: use 「この国（旧国）の一之宮」, or rephrase the sign example (for example 「〇〇神社は尾張国の一之宮です」), and drop the "not a town" assertion.

O3. 也.md:153 says "not … the ordinary noun 'money'". JMdict 1536290 sense 3 has noun and suffix POS ("sum of money"). This is a mild tension only. The wording is acceptable because the article teaches the formula.

LIMITS
- L1. Fresh source evidence, fetched by me and checked against the headed publisher sections:
  - Kotobank なり-590074: Daijisen なり［助動］, copular entry, supplementary note on 金参万円也, plus the Nikkoku [二]④ block.
  - Kotobank 渡る-665358: Daijisen senses 5 (亘る) and 7, plus the Nikkoku blocks.
  - Weblio 一の宮: Daijisen senses 1 and 2.
- L2. Supplied evidence only, not fetched freshly:
  - Daijisen 亨 (lists 亨通).
  - 字通 亨通 (Zhang Zai citation).
  - Daijisen proverb entry and the Daijisen 涼しい literary form.
  - Bunpro にわたって.
  - All Kanjipedia claims: 之 ゆ.く, こ.の, 之く; 也 や; 亘 セン; 亨 に.る, キョウ, ホウ; 滅 ベツ.
- L3. にわたって has `kanji: []` yet is the only linked practice word for 亘's selected reading わた.る. Whether the quiz binding treats this correctly belongs to another facet and is not certified here.
- L4. Comparison articles: I inspected only the word comparison front matter (type and reading) and a few targeted readings: 王子 and 皇子, both おうじ, confirm the 一之宮 claim. I did not read the kanji comparison bodies in full (乃, 是, 享, 京, 亭, 旦, 宣, 垣, 赤, 又, and so on), the mechanical native-cloth files, or the support-policy, article-bindings, source-record, pin and stroke-evidence files.
- L5. I inspected no images. No native, phone or font certification was performed.