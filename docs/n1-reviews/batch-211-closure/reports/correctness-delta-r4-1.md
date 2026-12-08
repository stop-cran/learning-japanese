B211 final delta confirmation (correctness, with scoped coverage reported separately). Candidate 2f40c704631423066b4ed5b8a856cd13b3fddc3a, contentVersion 1d31985c73541652, manifest ea80605f…f997, compared with my confirmed 6142f8de.

Scope
- I read in full, one file at a time, from packet b211-delta-2f40c7046314: snapshot.json, since-r3-01.txt (the whole diff: three files, frontmatter plus one Typing-quiz paragraph each), and article-15/16/17 (繁栄, 隆昌, 隆盛).
- I checked the claims against JMdict entries I verified earlier in this review: 1853030 (隆昌, noun only, which Nikkoku also gives as 〘名詞〙), 1552940 (隆盛, noun and な-adjective) and 1481670 (繁栄, noun and suru-verb). I also used the carried Daijisen capture, which treats 隆昌 as equivalent to 隆盛.
- I did no fresh web retrieval, read no peer reports, and did not look at how the grader is implemented.
- Model: claude-opus-5.5. The coordinator verifies the execution records.

Per affected article (correctness / scoped coverage)
- words/繁栄.md: CLEAN / CLEAN.
  - The new note says 繁栄 and 隆昌 both name a state and that only 繁栄 forms 繁栄する. This is correct: 隆昌 is noun-only.
  - The shared sense (prosperity, flourishing as a noun) is genuine, so accepting either word for the other's clue is linguistically sound.
  - The frontmatter typing_alternatives [隆昌] matches the prose.
- words/隆昌.md: CLEAN / CLEAN.
  - "The clues ask for a noun; these words do not share every grammatical use" is accurate.
  - It agrees with the Distinctive-meaning paragraph: 隆昌 is noun-only, 隆盛 has the な-adjective pattern, and 繁栄 has the する-verb.
  - It now states the two-way acceptance correctly: 隆昌 counts for each partner's clue.
- words/隆盛.md: CLEAN / CLEAN.
  - "Only 隆盛 has the な-adjective use" is correct compared with 隆昌 (JMdict 1552940 adj-na; 1853030 noun only).
  - "Shown below" points to "隆盛な is an available adjectival form" in Distinctive meaning. That passage states the form but gives no example sentence, which is acceptable.
  - The overlap in noun sense matches Daijisen's 隆昌 = 隆盛.
  - The frontmatter matches the prose.
- The three notes are consistent with one another. None claims a 隆盛 ↔ 繁栄 alternative, so the omission creates no contradiction.

Prior N1 status
- RESOLVED as of 6142f8de. kanji/昂.md did not change in this delta, so the resolution carries forward.

Actionable findings
- None.
- Optional, not a defect: 隆昌 is noticeably more formal and literary than 繁栄 and 隆盛. A learner who sees it accepted for the plain "prosperity; flourishing" clue might assume the register is the same. The 隆昌 card already calls it formal.

Carried forward
- The other 15 scopes are unchanged in this delta and keep their existing verdicts, all CLEAN / CLEAN. This includes kanji/昂.md, CLEAN after N1.
- 隆盛 and 繁栄 remain limited to the changed paragraph and its interaction with 隆昌. Their inherited teaching is not recertified.
- Earlier optional wording notes remain optional: the unbounded "JMdict does not list…" wording, the phrase "Unlike the noun やど", and "elated" in the 昂 たか.ぶる row.
- Limits carry forward:
  - The negative-spelling claims are bounded by the pinned families.
  - TKG and Kotobank captures come from the author and were not fetched.
  - Peer finding labels were exposed incidentally in the round-2 ledger diff; I did not use them.
  - I did not inspect renders, Type or grader mechanics, Android, or other facets.
- CLEAN means no actionable defect was established. It is not an exhaustive certification.