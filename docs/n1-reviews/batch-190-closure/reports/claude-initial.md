**Snapshot:** b5c7955c2f3854b0449bcbd9271ca4828701a323. The packet says it is a clean committed candidate, and I assumed no uncommitted changes.

**Scope:** I reviewed correctness (readings, allocation, restricted senses, constructions, examples, formation claims) and scoped coverage only. The reviewer is Claude Sonnet 5.5 (claude-sonnet-5.5). I covered:
- the 10 new kanji cards;
- the 18 new word articles;
- the 14 changed articles (13 kanji cards plus `words/いじめる.md`);
- `external.txt`, `families-1` to `families-8`, the quiz reading dispositions and support mappings, and the sources files.

Comprehensibility and quiz-safety/consistency are **not reviewed**.

**Verdicts** (correctness / scoped coverage; comprehensibility not reviewed)
- **Kanji:**
  - 藩, 藻, 虐, 虜, 虞, 蛮, 衡, 衰, 衷: CLEAN / CLEAN.
  - 褐: **UNVERIFIED** (F1) / CLEAN.
- **Words:**
  - CLEAN / CLEAN: 藩, 藩主, 藻, 海藻, 虐げる, 虐待, 虜, 捕虜, 恐れ, 均衡, 平衡, 衰える, 衰退, 折衷, 褐色, 野蛮.
  - 蛮勇: CLEAN (language) / CLEAN. The Kanjipedia model-clause attribution is author-recorded but not re-fetched by me (L1).
  - 衷心: CLEAN (language) / CLEAN. The clause attribution is UNVERIFIED (F2).
- **Changed:**
  - `kanji/` 主, 勇, 均, 平, 待, 心, 恐, 折, 捕, 海, 色, 退, 野 and `words/いじめる.md`: CLEAN / CLEAN. See Optional O1 for いじめる.

**Findings** (no demonstrated linguistic errors)
- **F1. Unresolved attribution (Minor, correctness/readings, confidence low–medium).**
  - **Where:** `kanji/褐.md`, Notes, last bullet: "Kanjipedia calls カチ an older on reading in that color word…".
  - **Impact:** `external.txt` records the Kanjipedia 褐 entry as on カツ and kun ぬのこ only. Its 褐色/かちいろ finding says only "very dark indigo… distinct from かっしょく". Nothing in the packet supports the "older on reading" label. JMdict 2842922 gives standalone 褐 as かち/かつ (dark indigo; coarse cloth) but does not classify it as an on reading.
  - **Remedy:** cite the exact Kanjipedia page, or reword to the JMdict-supported statement without the "on reading" classification.
- **F2. Unresolved attribution (Minor, confidence medium).**
  - **Where:** `words/衷心.md`: "The first is a short Kanjipedia model clause", for 衷心より同情する.
  - **Impact:** `external.txt` records only that the supplied usage "uses 衷心より", not the full clause. The sentence itself is grammatical and natural, and 衷心より… is a standard formal frame, so the exposure is attribution only.
  - **Remedy:** cite the full clause from Kanjipedia, or drop the attribution.

**Verified (supporting evidence)**
- **虞 restriction:** JMdict 1236660 lists 虞 as "rarely used kanji form" with no `stagk` restriction, and 虞れ as search-only. Only sense 2 carries "usually kana". So "虞 alone as a rare spelling of the complete おそれ" in `words/恐れ.md` and `kanji/虞.md` is accurate.
- **おそれ construction:** the rules in `words/恐れ.md` are right: plain verb + おそれがある, and noun + の.
- **褐色 restrictions:** `re_restr` in 2723690 is correct: かちいろ for 褐色/搗色, かついろ for 褐色/勝つ色, かちんいろ for 褐色. 1208800 is かっしょく (dark brown; tanned skin).
- **Verb and noun types:**
  - 衰える (1372430) is Ichidan, intransitive.
  - 衰退 (1372550) is suru, intransitive.
  - 均衡 (1241270) is suru, intransitive.
  - 折衷 (1385960) is suru, transitive, with 折中 as an alternate spelling.
  - 虐待 (1226950) is suru, transitive.
  - 虐げる (1226910) is Ichidan, transitive.
  - 野蛮 (1537590) is a na-adjective and noun.
- **Separate families:** 虜 とりこ 1585420 vs archaic りょ 2845719; 屠戮 とりく is unrelated; 藩/藩主 are historical terms. All as stated.
- **Sound changes:** 折衷 → せっちゅう, 褐色 → かっしょく, 蛮勇 with long ゆう, and 捕虜 ほりょ.
- **Metadata:** strokes, radicals, and on/kun readings in all 10 card front matters match the frozen metadata in `sources-members.txt`.
- **Reading dispositions:** 虞 (グ and 7 verbal kun), 虜 (ロ, とりく) and 蛮 (えびす) are all marked source-only. This matches `external.txt`, and no verbs are invented.
- **Examples:** all examples in the 28 new word articles are grammatical and natural, and the translations match.

**Optional**
- **O1.** `words/いじめる.md` now says 虐 writes いじ. This is accurate as the JMdict alternate spelling 虐める in 1195140. But `kanji/虐.md` lists only しいた.げる, and `external.txt` records Kanjipedia's kun as しいたげる and むごい. A one-clause note on the 虐 card marking いじ as an outside-table recognition reading would make the allocation traceable.
- **O2.** `words/恐れ.md` omits that おそれがある is formal or written (news and official notices). It also omits the negative おそれはない.
- **O3.** `words/蛮勇.md` could mention that JMdict also glosses "savage valour; brute courage", and could explain the 振るう collocation.
- **O4.** `words/衰える.md` could mention JMdict's antonym 栄える (さかえる). Its footer cites 1600620 (はえる), which the text never uses.
- **O5.** `words/虐待.md` writes 濫用 only; 乱用 is JMdict's ichi1 spelling of 1549120.
- **O6.** In `kanji/藩.md`, "originally associated with an enclosure or fence" has an ambiguous antecedent. `external.txt` records only "Phonetic formation with 艸 and 潘" and まがき.

**Limits**
- **L1.** My fetch of the Kanjipedia 蛮勇 page was denied for lack of an interactive approval. I did not independently check the clause 蛮勇を振るって断行する. The phrase 蛮勇を振るう is standard and natural to me.
- **L2.** Kanjipedia formation and reading claims for the 10 kanji rest on the author's `external.txt` records. I did not re-fetch them. The author's 虞美人草 fetch failed (HTTP 500), so グ rests on JMdict 1245270 alone.
- **L3.** I did not open some related-entry IDs in word footers (for example 1218560, 1360930, 1427360, 1434250, 1477720, 1481670, 1592250, 1591430).
- **L4.** There is no native-speaker or device verification, and the bounded Python ports are not native execution.
- **L5.** I did not review comprehensibility or quiz safety. For example, I did not check answer labels, excluded pairs, or reverse or fallback choices.
- **L6.** The 虐 card note "…remain unchanged" reads like a changelog. I did not review it, because it belongs to the comprehensibility facet.
