# Confirmation of revision e7dd3e3330a406747c91f50d6e887a37651d6318 (original snapshot c3afa2adf7c44b6e73caa31276a04f6c40fd7db5)

Reviewer: Claude Sonnet 5.5.

## Scope
This confirmation covers correctness and scoped coverage only, in the 13 changed articles and their diffs.

- **Read:** `confirm-articles-1/2`, `confirm-diff-1/2` and `confirm-source-evidence.json`.
- **Read as needed:** `confirm-families-1`, `confirm-comparison-1/2`, `confirm-meaning-1`, `confirm-word-reading-proof.json`, `confirm-native-word-options.txt`.
- **Not reviewed:** consistency, quiz safety and comprehensibility.

## Source access
- **My own checks** are of the supplied JMdict extracts, the comparison articles and the native option excerpt.
- **My live fetch** of the Weblio and Kanjipedia pages was denied again, as in the first round. I made no live-source check.
- **Author-supplied only, not independently re-fetched:**
  - Daijisen よう‐かん.
  - Kanjipedia 旺 sense 2 and 昆 sense 1.
  - Daijisen 敢えて sense 2(a).
  - Daijisen 排斥.

## Reconciliation of original observations

| # | Observation | Status | Basis |
|---|---|---|---|
| 1 | 排斥 example 2 (提案 plus 委員会から) | **Resolved** | It is now 「当時、その国では外国製品が排斥された。」, "foreign-made goods were shunned in that country". The sentence is grammatical. The Distinctive line now says "the goods are rejected". The author reports that Daijisen's own example uses foreign-made goods as the object. My objection was usage judgement, not source-demonstrated. I withdraw any claim that 提案 or passive から is wrong, and the replacement is better grounded. |
| 2 | 勇敢 ようかん, "Dictionaries also preserve…" | **Resolved**, on author evidence | The text now reads "Digital Daijisen also records the historical reading ようかん". The author's recheck cites the heading よう‐かん【▽勇敢／▽勇×悍】, with classical na-adjective morphology, an equivalence to ゆうかん and an Okagami citation. This matches JMdict 1539730, which lists only ゆうかん. |
| 2b | My earlier impact claim that ようかん "would be marked correct" | **Withdrawn** | The native excerpt `ReadingOptions.build` returns only `target.reading` as the correct option, `(chosen + target.reading)`. The attested-reading list is a collision check. |
| 3 | 昆 "insect-related sense" | **Withdrawn** | Author evidence: Kanjipedia sense 1 reads "むし。「昆虫」", so the sense is illustrated by 昆虫 itself. The 昆 card (unchanged) says only "an insect-related sense in 昆虫", and the 昆虫 article says "an insect-related sense here", both correctly scoped. My "many/crowd" point was an unsupported recollection about formation. Neither article asserts a formation. |
| 4 | 旺 "shining sense" | **Resolved**, on author evidence | Kanjipedia sense 2 "光を放って美しく輝く". This is consistent with KANJIDIC2 "beautiful", and the 旺 card is unchanged. |
| 5 | 敢えて negative sense missing | **Resolved** | See the 敢えて check below. |
| Opt 1 | 斗 sense list | **Resolved** | The text now says "Other dictionary senses include…". |
| Opt 2 | 擁 embrace sense | **Partly addressed** | A note on 擁する "employing or commanding people" is added. JMdict 1545740 sense 3 is "to command; to lead; to employ", which supports it. 抱擁 was not added, and the author declined it. The awkward おうご sentence is unchanged (see Optional below). |
| Opt 3 | 擬える | **Withdrawn** | The author declined to add it; it is outside the frozen inventory. |
| Opt 4 | 敢 adverb wording | **Resolved** | The card now reads "the adverb 敢えて can describe…". |
| Opt 5 | 斤 "loaf-sized portions" | **Remains optional** | Unchanged and not defective. |
| Opt 6 | 昆虫 spider example | **Resolved** | It now reads "a spider is not a 昆虫; everyday 虫 is a broader label that can also include spiders". |

## Checks on the revised passages
- **敢えて**
  - JMdict 1212850 sense 2 is "(used with neg. verb) not necessarily / not particularly / not especially". Sense 3 is archaic "definitely not". The new text matches both.
  - The example 敢えて驚くには当たらない and its gloss "There is no particular reason to be surprised" are correct. The article's example string equals the author's recorded Daijisen 2(a) example.
  - The caution that a negative can still mean "deliberately not" is correct.
  - The citation "senses 1, 2" with sense 3 described as archaic and separate is consistent.
  - The new exclusions 必ずしも, 別に and 大して are semantically sound. JMdict 1487410, 1509480 and 1412970 gloss them "(not) necessarily" or "(not) particularly".
- **擁護 and 旺盛 exclusions**
  - 警備 (1252490) glosses "defence; guard; security". The 旺盛 entry (1180550) includes "healthy", and 健康 (1256170) glosses "healthy". The pairs are valid.
- **擁 card**
  - The distractor swap to 唯 matches the 唯 card (口 left, 隹 right). 雇 is 戸 over 隹, as stated.
  - 雇 is now excluded rather than offered as a distractor, which fits 擁する sense 3.
- **斗 and 斤**
  - 一斗は約十八リットルです is correct, about 18.039 L. The ten-升 relation stays in prose.
  - The 一斤 and 一斗 citations are correct. The 斗 card's 升 link resolves to the existing card.
  - The 斤 article's 枚 link and its 1166710 and 1524610 citations are supported ("thin, flat objects"; "one sheet").
- **盛 card**
  - The セイ row edit is consistent with `quizOnyomi: []`.

## Verdicts (correctness and scoped coverage)
- **CLEAN:** 擁, 敢, 斗, 斤 and 盛 (kanji); 勇敢, 排斥, 擁護, 敢えて, 斗, 斤, 旺盛 and 昆虫 (words).
- **CLEAN by carry-over (unchanged files):** 撲, 擬, 敏, 斥, 旺, 昆, 打撲, 敏感 and 模擬 stay as in the original report. 旺 and 昆 are now CLEAN on author-supplied Kanjipedia evidence. The reused changes were not re-reviewed.
- **Consequential unresolved claims:** none that I can establish.
- **Demonstrated defects:** none.
- **Evidence limit:** the four author-supplied Daijisen and Kanjipedia clauses above remain unverified by me.

## Optional (non-blocking)
1. **擁 card:** "Its separately recorded Buddhist reading おうご is not an alternative pronunciation to substitute in every modern use." This still implies おうご could substitute in some uses. It is a different Buddhist word (JMdict 2843701).
2. **斤 word:** "loaf-sized portions" is wider than JMdict's "loaf (of bread)" (sense 3).
3. **敢えて:** an affirmative-clause example of "deliberately did not" could show the contrasting reading.

No native-speaker, device, Android or phone verification is claimed.
