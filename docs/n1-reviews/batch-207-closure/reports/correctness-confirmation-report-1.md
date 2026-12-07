B207 confirmation — correctness facet (coverage verdicts separate), original reviewer, read-only. Both findings are fixed. No regressions and no unresolved consequential claims in my facet.

## Snapshot
- Corrected snapshot: f25e5cbbf4d61761a391f33ba0ed352b0312e817. Initial snapshot: 832e38bf973109d7bbac23b803214bafc272ffe8.
- Content version 3a812523c47529f3. Manifest SHA256 f472ef0b…a37 (as stated in the packet).
- Model: the system reports Claude Opus 5.5 (claude-opus-5.5). I cannot verify this independently.

## What I read
- Confirmation packet, read in full: snapshot.txt, learner.diff, corrected-articles.txt (both complete corrected articles), relevant-families.txt (JMdict 1217050, 1839140, 1372880, 2016200 and 2185610) and writer-source-recheck.json.
- I did not read article-bindings.json, the native or mechanical results, the lint output or the renders. I relied on the packet's statement that the other 15 articles are byte-identical; I did not check that myself.
- My original report-1.md is preserved as it is. I did not reread or rewrite it.

## Fresh vs carried evidence
- One fresh check of my own: I fetched kotobank 普及版字通 「尭尭」 today. It shows 「〔墨子、親士〕…王[gaiji]は堯堯たらず」 with the gloss 高いさま, which confirms the card's short fragment 堯堯たらず and its Mozi attribution.
- Everything else is carried evidence:
  - KanjiPedia Shinjigen origin headings for 尭, 峻, 嵩, 嶺 and 巌.
  - The 峻 phonetic image (夋).
  - The Daijisen 君が代 fragment 巌となりて (いわお).
  - These rest on the packet's publisher observations and the writer's own recheck, which is the writer's record, not my verification.

## F1 — words/巌壁.md: FIXED
- The 岸壁 line now gives both senses from JMdict 1217050: (1) quay or wharf; (2) wall-like shoreline or cliff wall, cross-referenced to 岩壁. It notes the cliff sense overlaps with 巌壁/岩壁 and tells learners to use spelling and context rather than sound.
- It makes no frequency claim and adds no new card or example.
- Nothing else in the article changed. The examples, the ガン+ペキ explanation and the statement that 巌壁 and 岩壁 are the same word (1839140) all remain correct.
- **Correctness: CLEAN. Scoped coverage: CLEAN.**

## F2 — kanji/嵩.md: FIXED by removal
- The speculative note linking "grow worse" to growing debt was deleted, with no replacement. No rare example or extra reading was added.
- The rest of the article is unchanged. The readings table, metadata arrays, source-only rows, the Shinjigen 山+高 account and the かさ/かさむ explanation remain consistent with JMdict 1956520, 1372880 and 1886630.
- **Correctness: CLEAN.**
- **Scoped coverage: CLEAN.** The KANJIDIC "aggravated / grow worse" gloss is no longer explained anywhere. That is acceptable: the card's title and selected words don't teach that sense, and 嵩じる/嵩ずる is just an alternative spelling of 高じる/高ずる (2016200, and 2185610, which is marked rare). Its origin remains unestablished, but this card no longer makes a claim about it.

## The 15 unchanged articles
- Each keeps its initial verdict, but only within my original scope:
  - The 9 new articles were read in full in the initial review.
  - The 6 retained articles were reviewed only for their changed passages and how those interact with the rest.
- I did not reread them now. Their verdicts are not recertified.

## Scope clarification 1: source-dependent verdicts
- The historical/phonetic statements (尭 = 兀+垚 abbreviated; 峻 = 夋; 嵩 = 山+高; 嶺 = 領; 巌 = 嚴 abbreviated) and the classical fragments are each attributed to a source in the articles.
- My scoped CLEAN verdicts on them were based on adequate carried evidence: the packet's publisher observations match each claim, nothing in JMdict or KANJIDIC contradicted them, and the cards present them as source accounts, not as certain history.
- "Plausible" in my limits section meant I had not independently confirmed them. It did not mean a consequential claim was left open.
- Status now:
  - The Mozi fragment is independently confirmed by my fresh fetch.
  - The KanjiPedia origin headings and the 君が代 fragment are still not independently confirmed by me. The writer's recheck supports them.
- No consequential claim remains unresolved.

## Scope clarification 2: the 岩/峰 comparisons
- The comparison articles I listed but did not read were kanji/岩.md (comparison-04) and kanji/峰.md (comparison-05).
- I did read the retained word articles words/岩.md and words/峰.md (reused-01.txt), and reviewed their changed passages.

## Regressions and open items
- No regression found in my facet.
- No consequential claim is unresolved.
- Still open but not blocking: the source of the KANJIDIC "grow worse" gloss for 嵩 is unestablished; the card no longer depends on it.
- The 峰/ね diagnostic (136) is outside my facet and I did not assess it.