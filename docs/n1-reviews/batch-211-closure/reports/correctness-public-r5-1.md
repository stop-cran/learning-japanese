B211 public-candidate delta confirmation (correctness, with scoped coverage reported separately): words/晃晃.md only. Result: CLEAN / CLEAN, no actionable findings.

Snapshot
- Candidate 00765611e5bedb76ed0c30b696d026621909a818, public parent 6283e4e6.
- contentVersion f4064d84d7bd8f46, manifest 329a8f06…c2ec, runtime sha 26e76438…ed1.
- This follows my review of 2f40c704.

Scope and actual reads
I read the following one at a time, in full, in b211-public-delta-00765611e5be:
- snapshot.json
- since-r4.diff
- word.md
- sources.json

One fresh retrieval:
- I fetched https://www.aozora.gr.jp/cards/000160/files/3230_7212.html.
- Its SHA-256 is EE587DFF…2644052, which matches sources.json.
- I decoded it as cp932 and searched for 煌.

Entry 1569020 was not reopened. It relies on my round-1 reading of the pinned family: forms 煌々, 煌煌, 晃々 and 晃晃; adj-t and adv-to. The new text is consistent with that.

Removed lines: two retired example lines are given only as digests, and I did not inspect them. The diff says the new text replaces them, so nothing withdrawn is reintroduced.

Model: claude-opus-5.5, by my own report; the coordinator verifies the execution records.

Verdict for words/晃晃.md: correctness CLEAN, scoped coverage CLEAN.
1. Market example: 夜明け前の市場では、天井の照明が晃晃と輝いていた。
   - 晃晃と輝く is the standard こうこうと + shining-verb collocation, used as an adverb (adv-to).
   - 市場 is correctly read いちば for a physical market.
   - The では topic framing and the past progressive are natural.
   - The furigana are complete and correct.
   - The English ("Before dawn, the overhead lights in the market were shining brilliantly.") is accurate.
2. Stage example: 晃晃たる照明に目が慣れると、舞台の奥にピアノが見えた。
   - 晃晃たる is the correct たる-adjective form modifying the noun 照明.
   - [N]に目が慣れると is idiomatic.
   - 舞台の奥, 見えた and the readings are correct.
   - "dazzling" is an acceptable rendering of こうこうたる. "brilliant" would also do.
   - The English is accurate.
3. Distinctive-meaning revision:
   - 晃晃と says how the lights shine and 晃晃たる describes 照明 (しょうめい). Both are correct.
   - The old reference to 光る was correctly removed along with its example.
4. Source and spelling distinction, checked against the fetched page:
   - The Aozora text has 煌々 with ruby こうこう, in 煌々たる水銀灯の下 (twice) and 煌々たる青白い光線.
   - It also has the adverbial 天井の水銀灯が、煌々と点火した.
   - The article's claim is accurate: the spelling is 煌々, with たる modifying a lamp (水銀灯, a mercury lamp).
   - The article does not claim 晃晃 appears there. "Both sample sentences are original" agrees with sources.json.
   - The existing paragraph explaining that 煌々 is JMdict's head spelling covers the spelling difference.

Findings: none actionable.

Optional
- "the noun pattern" could be misread as 晃晃 being used as a noun. "the たる-before-a-noun pattern" would be clearer. This is wording only.

Carried forward
- The 17 unchanged scopes keep my R4 verdicts, CLEAN / CLEAN. That includes kanji/昂.md, where N1 is RESOLVED.
- Earlier optional notes and limits stand unchanged.

Limits
- I did not fetch Daijisen, Kanjipedia, Nikkoku or 字通 again; those captures were carried by the author.
- Entry 1569020 rests on my earlier reading of the pin.
- I did not see the removed lines, only their digests.
- I did not inspect rendering, Type or grader behaviour, the Android app, peers, or other facets.
- CLEAN means no actionable defect was established. It is not exhaustive certification.