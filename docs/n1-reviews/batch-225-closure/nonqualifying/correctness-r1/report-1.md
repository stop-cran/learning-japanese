B225 review 1: Japanese correctness and scoped coverage. Candidate a6c2f8312a0bcab086b8b3d174af9076ec25a91e, parent e105985fc291b5b7f8740833c74b04b5185becee. Reviewer model: Claude Opus 5.5. Read-only: nothing was written, published or delegated.

**Read directly, one serial view per turn.** shared-read-list.json, then all ten listed files: 00, 01, 02-articles-01..04, 03-retained.diff, 04-declarations.json and 05-selected-families.xml. I read 04 in the five assigned ranges (1–220, 221–440, 441–660, 661–880, 881–1058); the last returned extent ended at line 1058 with the closing brace. Every other file returned in full.

I also read these:
- Repository docs/content-format.md:175 (the type rule for mixed on+kun words), found by grep. The grep also returned tools/validate.py:32 (WORD_TYPES).
- A glob of words/冷*.md.
- Issue 60 comment 7058679348, read through gh api; I checked point 4 and point 2's selection constraints.

There were no access denials.

**Not opened.** 23-citation-declarations.json, although the shared read list names it. I also did not open 06/family-packets, 07 stroke files, 08–22, or the render/screenshot directory. Dictionary headings, Kanjipedia sets and the KANJIDIC2 lists are accepted as the packet records them; I did not re-fetch the live dictionaries. I did not independently verify the 弘仁格序 830 text behind 八紘 example 1, or the JMdict glosses for 絹紬/繭紬 and つる (弦/絃), which sit outside 05.

**Verdict table (correctness / scoped coverage)**

| Path | Correctness | Coverage |
|---|---|---|
| kanji/笙.md | CLEAN (optional O2) | CLEAN |
| kanji/紗.md | CLEAN | CLEAN |
| kanji/紘.md | CLEAN | CLEAN |
| kanji/紬.md | CLEAN | CLEAN |
| kanji/絃.md | CLEAN | CLEAN |
| words/笙の笛.md | CLEAN | CLEAN |
| words/薄紗.md | CLEAN | CLEAN (optional O4) |
| words/寒冷紗.md | CLEAN | CLEAN |
| words/八紘.md | CLEAN | CLEAN (example 1 source text UNVERIFIED) |
| words/紬.md | CLEAN (optional O3, O5) | CLEAN |
| kanji/八.md (changed passages) | CLEAN | CLEAN |
| kanji/冷.md (changed passages) | CLEAN | CLEAN (optional O1) |
| kanji/寒.md (changed passages) | CLEAN | CLEAN |
| kanji/笛.md (changed passages) | CLEAN | CLEAN |
| kanji/薄.md (changed passages) | CLEAN | CLEAN |
| words/弦楽.md (changed passages) | CLEAN | CLEAN |

There are no blocking or NEEDS FIX findings.

**Checked against the packet sources (all matched)**

*Readings and allocations*
- 05 confirms each word's reading and headword: 薄紗 はくさ (1901540), 寒冷紗 かんれいしゃ (1714690), 八紘 はっこう (1476740), 紬 つむぎ with 紡ぎ as a search-only form (1956710), 笙の笛 しょうのふえ/そうのふえ (2230260), and 弦楽 with 絃楽 げんがく (1263050).
- The Daijisen headings さ【紗】→しゃ, そう【笙】 and そう‐の‐ふえ support the source-only readings and the alternate-reading statements.
- Each word uses one KANJIDIC2 reading of its new kanji, as point 2 requires: 笙 ショウ, 紗 サ and シャ, 紘 コウ, 紬 つむぎ, 絃 ゲン. None has an irregular, rare, outdated, ateji or gikun flag in 05.
- The quizzed on/kun keys in 04 match the selected rows. Source-only readings are labelled and kept out of the quiz.
- The retained rows in 八 (ハツ はっこう), 冷 (レイ), 寒 (カン), 笛 (ふえ in 笙の笛) and 薄 (ハク はくさ) attach the correct readings.

*Senses and register*
- 笙: 17 pipes, sounded by blowing and drawing in breath (吹いたり吸ったり), as the article says.
- 紗: raw silk (生糸) and summer wear (夏物), with さ as an alternate reading.
- 寒冷紗: thin cotton cloth (薄地綿布) used for mosquito nets (かや), per Daijisen. 盆栽用語集 adds cotton or nylon (木綿/ナイロン) as a shield against direct sun and frost (直射日光/霜). The article's cheesecloth caveat is accurate.
- 紘: a crown's tie cord (冠の結びひも) and the ends of the earth (大地のはて). The kanji card keeps the cord sense separate from the sense used in 八紘.
- 八紘: matches JMdict's three glosses. The cross-reference to 八荒 and the 830 弘仁格序 citation are in the packet.
- 八紘一宇: Daijisen's whole world (全世界), Second World War period (第二次大戦期) and overseas aggression (海外侵略) support the article's warning. The claim that the two-character 八紘 is older is true.
- 紬: plain weave (平織り), 大島紬 and 結城紬 are attested.
- 絃: string stretched on an instrument (楽器に張る糸), and 弦 as the substitute spelling.
- 薄紗: light woven fabric (軽い織物), and the 続日本紀 court-dress example (薄紗朝服).

*Spelling distinctions*
- In 絃 and 弦楽, the claim that swapping 弦/絃 changes neither sound nor meaning is supported by the dual headings in JMdict and Daijisen.
- The 弓-versus-糸 typing cue is accurate. The display text [絃楽] links to the 弦楽 headword and is explained in place.
- 笙の笛 correctly assigns ふえ to 笛, not 笙.
- 紗 and 砂 share the 少 side and the readings サ/シャ, which is correct.

*Word type*
- 笙の笛 uses `type: kango` for an on-first mixed word, and the body states that the reading is mixed. This follows content-format.md:175.

*Components*
- The Shin Jigen phonetic attributions 竹+生, 糸+少, 糸+厷, 糸+由 and 糸+玄 are consistent. The 宏 comparison for 厷 is correct.
- The quiz distractor labels in 04 are accurate glosses.

*Examples and article shape*
- Every new word has the point-4 shape and exactly two examples. The examples are grammatical, and their kana renderings are correct: がくにん, ころも, かや, やっつ, たんもの.
- 八紘's register guidance is appropriate: recognize it in historical writing, and use 世界 in conversation.

**Optional comments (none required)**

- **O1 — low, coverage. kanji/冷.md, Readings intro and レイ row, the added lines.**
  - Claim: the only on-reading example of レイ is 寒冷紗.
  - Learner impact: learners meet レイ only through a rare textile term, although words/冷蔵庫.md, 冷静.md, 冷凍.md and 冷房.md exist.
  - Remedy: optionally also list 冷蔵庫 れいぞうこ or 冷静 れいせい as plain text. Check that no quiz declaration changes.
  - Source: the glob of words/冷*.md. Confidence: high on the facts; whether to change it is editorial.
- **O2 — low, correctness nuance. kanji/笙.md, Meaning and origin: "生 does not mean 'life' in the name of the instrument."**
  - Claim: the sentence states a strict rule.
  - Learner impact: minimal.
  - Source: the traditional Shuowen gloss explains 笙 through 物生 (things coming to life in the first month), which treats 生 as also carrying meaning (亦聲).
  - Remedy: optionally soften to "Here 生 is cited for its sound, not read as 'life'."
  - Confidence: medium. Evidence limit: I did not consult Shuowen; this comes from reviewer knowledge.
- **O3 — low. words/紬.md, Distinctive meaning: "Use 紬 for the fabric taught here, not 紡ぎ."**
  - Claim: the sentence states a strict prohibition.
  - Evidence: JMdict 1956710 records 紡ぎ as a search-only kanji form of this noun. The Dictionary line acknowledges this, so the prohibition describes the standard spelling, not an absolute rule.
  - Remedy: optionally "紡ぎ is a nonstandard spelling for the cloth."
  - Confidence: high.
- **O4 — low, coverage. words/薄紗.md, example 2 (展示の説明には「薄紗」と書かれていた。).**
  - Claim: the sentence only mentions the word on a label.
  - Learner impact: it does not show the word's sense.
  - Remedy: optionally replace it with a descriptive sentence about the material.
  - Confidence: medium; this is editorial.
- **O5 — low. words/紬.md, Meaning: "a textured Japanese silk fabric."**
  - Claim: JMdict says "traditional rough-surfaced cloth woven from raw silk", not "Japanese".
  - Learner impact: a slight over-narrowing; the context is otherwise accurate.
  - Remedy: optionally use "traditional".
  - Confidence: medium.

Stopping here.