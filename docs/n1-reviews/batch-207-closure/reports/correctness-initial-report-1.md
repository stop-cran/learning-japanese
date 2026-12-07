B207 CORRECTNESS review (blind, read-only; scoped coverage reported separately)

## Snapshot
- Signed snapshot 832e38bf973109d7bbac23b803214bafc272ffe8; base b9228b49c381aa1ddbd9478e49e4d9996cbe5420; contentVersion 494c5621c64b6a0a. Not published.
- I reviewed only the packet sample. I read neither the worktree nor the primary checkout.
- Execution model: the system reports Claude Opus 5.5 (claude-opus-5.5). I have no dispatch record to verify this independently.

## Scope
Read in full:
- Packet: snapshot.txt, rubric-01.txt, accuracy-agent-01.txt (kanji-accuracy-reviewer rubric), common-01.txt, common-02.txt (all 11 new articles), reused-01.txt (all 6 retained articles) and changed-ignore-cr-01.txt.
- Dictionary data: primary-01.txt, families-01 to families-04 (all supplied JMdict families), dictionary-index-01.txt, frozen-01.txt and pin-01.txt.
- Sources: source-characterEntries-01, source-publisherObservations-01, source-readingSafetyAdditions-01, source-readingSafetyQualifications-01, source-reusedReadingSafetyAdditions-01, source-supplementalWordReadings-01 and source-dictionaryPin-01.
- Comparison articles, read in full: kanji 厳, 喬, 険, 領 and 高.
- Mechanical supplement: snapshot.txt and the file listing.

Not read:
- The other 92 comparison articles. I listed only their headings.
- scope-*, the content and N1 contracts, and the other mechanical raw files.

Evidence status:
- All dictionary and publisher evidence is carried from the packet. I made no fresh web retrievals: KanjiPedia, kotobank 字通 堯堯たらず and Daijisen 君が代 巌となりて were not re-fetched.
- I inspected no render images.

## Verdicts
| Article | CORRECTNESS | SCOPED COVERAGE |
|---|---|---|
| kanji/尭.md | CLEAN | CLEAN |
| kanji/峻.md | CLEAN | CLEAN |
| kanji/嵩.md | NEEDS FIX (minor, F2) | CLEAN |
| kanji/嶺.md | CLEAN | CLEAN |
| kanji/巌.md | CLEAN | CLEAN |
| words/分水嶺.md | CLEAN | CLEAN |
| words/尭尭.md | CLEAN | CLEAN |
| words/峻別.md | CLEAN | CLEAN |
| words/嵩.md | CLEAN | CLEAN |
| words/嵩む.md | CLEAN | CLEAN |
| words/巌壁.md | NEEDS FIX (minor, F1) | NEEDS FIX (minor, F1) |
| words/岩.md (retained, changed passage) | CLEAN | CLEAN |
| words/峰.md (retained, changed passage) | CLEAN | CLEAN |
| kanji/分.md (retained, changed passage) | CLEAN | CLEAN |
| kanji/別.md (retained, changed passage) | CLEAN | CLEAN |
| kanji/壁.md (retained, changed passage) | CLEAN | CLEAN |
| kanji/水.md (retained, changed passage) | CLEAN | CLEAN |

For retained articles, only the changed passages and their interactions were certified. I did not recertify unchanged teaching.

## Findings

### F1 — Minor; correctness and coverage — words/巌壁.md:33 (packet common-02.txt:189)
- **Claim:** The card says 「岸壁 (がんぺき), a quay or wharf, has the same pronunciation but a different first character.」
- **Problem:** The entry the card itself cites, JMdict 1217050 (岸壁), has two senses:
  - Sense 1: quay; wharf; jetty.
  - Sense 2: "wall-like shoreline; cliff wall", cross-referenced to 岩壁.
- **Learning impact:** 岸壁 and 岩壁/巌壁 overlap in the cliff-face sense. The card implies 岸壁 is only a harbour structure, so a learner may treat 岸壁 in a "cliff wall" context as an error. The closing warning about sound-alone identification remains valid.
- **Remedy:** Add that 岸壁 can also mean a cliff-like shoreline wall (JMdict 1217050 sense 2), so the two words partly overlap. Keep the quay sense as the main contrast.
- **Evidence:** Packet families-*, JMdict 1217050 senses 1 and 2; primary 1839140 (岩壁/巌壁: wall of rock, rock cliff, rock face).
- **Confidence:** High on the dictionary fact. The severity judgement is moderate.

### F2 — Minor; correctness — kanji/嵩.md:48 (packet common-01.txt:149)
- **Claim:** The card says 「The source's "grow worse" association can fit unwelcome increases, such as growing debt.」
- **Problem:** The packet contains a more direct lexical source for the KANJIDIC glosses "be aggravated; grow worse". Context families 嵩じる/嵩ずる (こうじる/こうずる; JMdict 2016200 and 2185610) are glossed "to be aggravated; to get worse". The card does not mention them. Instead it attaches the "worse" sense to かさむ/debt, which is an author inference: JMdict 1372880 かさむ is neutral ("mount up; increase").
- **Learning impact:** The card is hedged and not strictly false, but it may imply that かさむ itself carries "worsen". It also hides the actual こうじる word.
- **Remedy:** Either attribute "grow worse" to 嵩じる/嵩ずる こうじる (e.g. 病が嵩じる), marked recognition-only, or drop the debt rationalisation.
- **Evidence:** Packet frozen-01 KANJIDIC meanings for 嵩; families 2016200, 2185610 and 1372880.
- **Confidence:** Medium. I did not fetch KANJIDIC provenance for that gloss.

## Optional (not defects)
- 尭.md and 巌.md carry the phonetic-compound tag but have no explicit phonetic field (垚 and 嚴 respectively). Their prose does name the sound components, consistent with KanjiPedia.
- 峰.md hedges that 嶺 is unrestricted in JMdict 1516250, which technically covers the blade-back sense too. The hedge is accurate. No change is needed.

## Verified and consistent (carried evidence)
- **KANJIDIC metadata:** strokes, radical, radical number and on/kun readings match frozen KANJIDIC for all five kanji.
- **Etymology statements:** they match the publisher observations (堯 = 兀 + 垚 abbreviated; 峻 = 山 + 夋; 嵩 = 山 + 高 meaning compound; 嶺 = 山 + 領; 巖 = 山 + 嚴 abbreviated). They are framed as source accounts, not mnemonics.
- **Word readings and senses:** they match the primary families: 1871470 (taru/adverb, "high (as of a mountain)"); 1340990; 1956520; 1372880; 1503850 (both senses); 1839140; and 2801250 いわお (poetical; 巖 out-dated).
- **Examples:**
  - 借金がかさむ is attested (1881710).
  - 水かさ's "water level" rendering is acceptable (1371700 volume of water).
  - 嵩高 すうこう (1886630, archaic) supports the スウ row.
  - 峻しい search-only and 嶮しい rare (1260530) match the 峻 card.
- **Retained changes:** they are link, typing-hint and note additions. 岩.md's 巌 = いわ (1217270) and いわお distinction is correct. 壁's ヘキ/ペキ row for 巌壁 is correct.
- **Comparisons:** none conflict with 厳 (strictness, not 巌), 喬 (separate たか.い kanji) or 険 (the ordinary けわしい).

## Limits
- I made no fresh fetches. I did not independently verify the Mozi 堯堯たらず fragment, the 君が代 巌となりて passage or KanjiPedia phonetics; they rest on packet observations. I treat them as plausible but not freshly confirmed.
- I read 5 of the 97 comparison articles in full. The other 92, for example 岩, 峰, 区別, 境, 峠, 高い and 険しい, I saw only as headings and did not compare.
- I inspected no render images (0 of 34 full, 0 of 10 mobile).
- Mechanical evidence: I read only snapshot.txt. It reports 136 pre-existing 峰/ね word-reading exposures. These are noted as carried and were not assessed under this facet.
- I did not read any peer reports, author adjudications, scorecards or ledger.