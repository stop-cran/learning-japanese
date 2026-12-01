## Snapshot
247c12b5c0f271d2117086e4c27e03d3f3e6f62a. I read the packet files at `…\b173-packet-247c12b5c0f2\`. Reviewer: Claude Sonnet 5.5 (model ID claude-sonnet-5.5).

## Scope
- **Facet:** correctness (readings, allocation, restricted senses, constructions, examples, formation claims) and scoped coverage.
- **Reviewed:**
  - 10 new kanji cards.
  - 17 new word articles.
  - The reused diffs in changed.txt, reused-1.txt and reused-2.txt.
- **Evidence read:** primary-1/2, families-1..4, comparison-1..3, sources-1/2, external-1, local-proofs.json, quiz-1/2, labels-1 and reverse-reading-1.
- **Not reviewed:** consistency, quiz safety and comprehensibility. I looked at quiz-1/2 only for reading dispositions and allocation relevance.

## Verdicts
Each verdict covers correctness and scoped coverage.

**Kanji**

| Card | Verdict | Basis |
|---|---|---|
| 排 | CLEAN | ハイ matches KANJIDIC2; no kun is claimed. |
| 控 | CLEAN | コウ, ひか.える and ひか.え are correct. The のぞ.く kun is outside the table, and the card's subtracting sense is supported by Kanjipedia. |
| 措 | CLEAN | ソ is correct. おく is shown as source-only, and 措く 1647520 is a separate entry from 置く. |
| 搬 | CLEAN | ハン and the うんぱん handakuon are correct. |
| 搭 | CLEAN | トウ is correct. |
| 携 | CLEAN | ケイ, たずさ.える and たずさ.わる are correct. |
| 搾 | CLEAN | サク and しぼ.る are correct. The さくしゅ formation claim has no sokuon, which is right. |
| 摂 | CLEAN | セツ and と.る are correct. ショウ, おさ.める and かね.る are source-only and labelled as such (摂受 2850341). |
| 摘 | CLEAN | テキ and つ.む are correct. |
| 撤 | CLEAN | テツ is correct. |

**Words**

| Word | Verdict | Basis |
|---|---|---|
| 指摘 | CLEAN | JMdict 1309940. |
| 排除 | CLEAN | JMdict 1472370. |
| 控え | CLEAN (see Finding 2) | JMdict 1279050 senses 1 and 3 match the article. The reserve-player sentence is grammatical, but 試合を待つ is a questionable choice for a reserve (see Finding 2). |
| 控える | CLEAN | JMdict 1279060 senses 1–2 are transitive, and the allocation ひか|える is correct. |
| 控除 | CLEAN | JMdict 1279080 and the Kanjipedia のぞ.く support the subtracting sense. |
| 措置 | CLEAN | JMdict 1396530. |
| 搬送 | CLEAN | JMdict 1481300 senses 1–2, and the うんぱん handakuon is correct. |
| 搭乗 | CLEAN | JMdict 1447400. It is an intransitive suru verb, as the article says. |
| 携える | CLEAN | JMdict 1250650 is transitive, and たずさ|える is correct. See Optional. |
| 携わる | CLEAN | JMdict 1250660 is intransitive, as the article says. |
| 携帯 | CLEAN | JMdict 1250680. The reading restriction is stated correctly: sense 1 has stagr けいたい, while sense 2 (mobile phone, "usually kana") has none. |
| 搾る | CLEAN | Entry 1594520 sense 2 has s_inf "esp. 搾る", and 絞る sense 1 is "esp. 絞る". The spelling-preference claim matches. |
| 搾取 | CLEAN | JMdict 1298170 senses 1–2, with no sokuon in さくしゅ. |
| 摂る | **NEEDS FIX (minor)** | See Finding 1. |
| 摂取 | CLEAN | JMdict 1385710. The senses are intake, absorption of knowledge, and the Buddhist "reception and protection" sense. |
| 摘む | CLEAN | JMdict 1437060 sense 2 (stagk 摘む, snip/cut/nip/trim) and the Kanjipedia つむ entry support はさみで枝の先を摘んだ. つまむ 1598080 is kept separate. |
| 撤回 | CLEAN | JMdict 1437710. |

**Reused changes**
- **Scope:** only link lines and metadata lines were added.
- **Pairs checked:** 乗↔搭乗, 取↔搾取/摂取, 回↔撤回, 帯↔携帯, 指↔指摘, 置↔措置, 送↔搬送, 除↔排除/控除, and the links added in 絞る.
- **Verdict:** CLEAN. I found no factual or reading defect in any of these.

**Scoped coverage:** CLEAN. All 27 samples carry JMdict entry numbers and sense numbers. Readings are allocated and formation claims stated as needed, and quiz-1 records 21 reading dispositions (17 selected, 4 source-only).

## Findings
**Consequential unresolved claims:** none identified.

**Demonstrated defects (minor)**
1. **words-摂る.md, example 2**
   - **Passage:** 「食事からビタミンを摂る。」 is translated "Take in vitamins through meals."
   - **Problem:** the Japanese is a plain declarative, but the English is an imperative. The imperative also reads as advice, which contradicts the article's own Distinctive meaning ("not a recommendation to take supplements").
   - **Support:** JMdict 2021030 sense 1.
   - **Fix:** "I get my vitamins from meals." or "(One) takes in vitamins through meals."
   - **Confidence:** moderate-high.

**Unresolved naturalness concerns (low confidence, non-blocking)**
2. **words-控え.md, example 2**
   - **Passage:** 「彼は控えの選手として試合を待っていた。」 is translated "He was waiting for the game as a reserve player."
   - **Problem:** the sentence is grammatical and 控えの選手 is correct. But 試合を待つ means waiting for a match to start, whereas a reserve waits for his turn. JMdict 1279050 has a "waiting one's turn" sense.
   - **Fix:** ベンチで出番を待っていた, or keep the sentence and soften the translation.
   - **Confidence:** low-moderate.

## Optional
- **携える, Distinctive meaning vs. example 2:** from my earlier read, the Distinctive-meaning discussion centres on 携えてきた, while example 2 is 携えて訪ねてきた, where くる attaches to 訪ねる. This is cosmetic. I am citing it from memory of that read and did not re-read the file.
- **携える:** could note its literary or formal register.
- **控除, example 1:** 合計金額から送料を控除した is grammatical. 控除 is more typical for taxes, insurance or fees.
- **搾る, example 1:** it uses 汁, where レモン汁 or 果汁 is more usual. It is inherited from the existing 絞る article.
- **Kanji cards:** 搭 omits Kanjipedia's outside-table kun のる/のせる. 搬 omits はこぶ. 摂 omits か.わる.

## Limits
- I made no fresh web fetches. Dictionary claims rely on the pinned JMdict (2026-12-01) and the author-recorded Kanjipedia/Daijisen observations in external-1.txt.
- **Unread files:**
  - labels-2/3
  - gate-*.txt
  - manifest-*.txt
  - native-word-reading-builder.txt
  - the reading_options and reading_exposure ports
  - reverse-meaning-1
  - inventory.json
  
  These are mostly outside my facet.
- I did not verify Android reachability or quiz safety.
- There was no native-speaker or device verification.
- The naturalness findings are my own judgment, not corpus-checked.
