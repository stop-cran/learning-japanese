B196 CORRECTNESS REVIEW (facet 1 of 3)

Snapshot: e153f59b6357…, base d63eadfa…, contentVersion 42a50346b8cac72c.

Scope and model:
- Model: Claude Sonnet 5.5 (claude-sonnet-5.5).
- Read in full: snapshot, rubric-01, format-01, inventory.json, common-01..04, reused-01..04, changed-01, changed-02, frozen-01, pin-01, source-record-01 and primary-01.
- Read only targeted ranges of families-04, families-05 and families-06 (the entries for 報いる/酬う, 屋敷/邸/廓, 酪 and 郎), plus grep hits across common-*.
- Not read: the remaining family ranges, content-contract-*, external-01, source-record-02, stroke-evidence, quiz-*, comparison-*. So the remaining 126-family set was not walked line by line. Claims not covered by those entries rest on the author's text and on my own knowledge.
- changed-01's tail was cut off earlier, but changed-02 supplied the rest of the 素, 輪, 農, 風 and 魔 diffs, plus the じゃま, おじゃまします and 風邪 diffs.
- No fresh web lookups.
- Not covered: mechanical proofs, release, phone rendering.

Verdicts:
- Correctness: NEEDS FIX (one minor finding). Everything else I checked against the entries was consistent, but the review is incomplete as listed above.
- Scoped coverage: CLEAN within what I read. The selected and recognition-only reading splits look sensible and match the frozen KANJIDIC2 metadata. 旦 ダン and 郎 リョウ are correctly marked recognition-only.

Findings:
1. MINOR – words/応酬.md, common-03.txt:96. The article says 応酬 "can also describe replying to a letter or reciprocating another gesture".
   - JMdict 1179910 sense 2 glosses it as reply/answer/response/reciprocation/retort/riposte/tit for tat. It has no letter-reply sense.
   - Learning impact: a learner may use 応酬 where 返事 or 返信 is the right word.
   - Remedy: replace "replying to a letter" with something like "a retort or reply in kind".
   - Confidence: high.

Spot-checks that held:
- 邸: 邸 is news1/nf10 in 屋敷 (1605460), with no rare tag, so "not marked rare" is right.
- 郭: くるわ is written 廓/郭/曲輪 (1872820), and the "wide and empty" sense is limited to 廓 (stagk). Right.
- 酬: 酬いる is a rarely used spelling of 報いる (1515630). 酬う is a rarely used form of the godan 報う (2005410). Fine, but see the optional note below.
- 帰還: 饋還 is a rare spelling, but the stagk restricts the first sense to 帰還 only. That means 饋還 covers the feedback sense. Right.
- 輪郭: 輪廓 is a rarely used form, and 輪かく is search-only. Right.
- 邸宅: 第宅 is a rarely used form. Right.
- 発酵: 醗酵 and 醱酵 are recorded. 発酵 is on the news1/nf17 list. Right.
- 旦那: the Sanskrit dāna source, the senses, and 檀那 ("alms/almsgiver", orig. meaning, usually written 檀那) all match.
- 風邪: the かぜ reading is a gikun, and ふうじゃ is also recorded. Right.
- 酪: 酪 らく means a sour fermented-milk drink in the Buddhist five flavors (2844079). Right.
- 郎: JMdict has the suffix "nth son" for 太郎 etc. The article's "not a general counter" caveat is consistent.
- 官邸: JMdict gives "official residence". The article's wording is acceptable.
- 邦人: JMdict gives "Japanese national (esp. abroad)". Not verified further.
- お邪魔します: matches 1002050 (a greeting used when entering someone's home).
- 邪魔: the Buddhist demon sense is labelled orig. meaning. Right.

Optional:
- 酬.md: the 酬う vs 酬いる explanation could say 酬う is a rare form of 報う (むくう), to avoid implying a different word.

Limits: this is a partial correctness review, not exhaustive.