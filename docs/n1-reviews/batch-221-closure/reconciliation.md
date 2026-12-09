# B221 review reconciliation

B221 adds the kanji 瑞, 瑳 and 瑶 and the words 瑞宝章, 瑞々しい, 切瑳 and 瑶池. The retained cards 切, 宝, 池 and 章 each list the new word in their on-reading row and its JMdict ID on an additional-word-pair Metadata line. 瑛 and 甫 from the same source window stay held. 瑛's only pinned family is the untagged 玉瑛, and 甫's four families give only a rare spelling, an untagged word and two specialist terms.

Three candidates were reviewed, each a signed commit whose sole parent is the public head `69ee4e1e514ab7d26cf12b79098e50eb833f67d4`:

- R1 `b597f7f7725ba70e52a0017ee3b45dc48ec77392`;
- R2 `1b8fde7dcd4dd993b9a00fd8af2a207ed92524d1`, which added six quiz exclusions to 切瑳;
- R3 `57917d87b9f66f9daca8555d5c309eb2fed81c4f`, which added one dated sentence to the 瑶池 Dictionary line.

No file changed after the R3 reviews, and no integration merge was needed.

## Reviews and verdicts

Three blind reviewers, each from a different model family, worked one after another:

- **Correctness:** Anthropic, `claude-opus-5.5`. Initial report on R1, delta report on R3.
- **Consistency and quiz safety:** OpenAI, `gpt-6.1-sol`. Initial report on R1, delta reports on R2 and R3.
- **Comprehensibility:** Google, `gemini-4-neon`. Initial report on R3.

On R3, all 11 paths are CLEAN for correctness, consistency and quiz safety, and comprehensibility. Scoped coverage is CLEAN on ten paths. On 瑶池 the consistency reviewer's coverage verdict stays UNVERIFIED, and closure relies on an owner exception (below).

- **切瑳 and 苦心 (consistency C1, resolved):** The consistency reviewer's R1 report marked 切瑳 NEEDS FIX. Its label, “working hard; cultivating one's character”, competed with the retained word 苦心, “painstaking effort; taking pains”, which the word quiz offered as a high-scoring wrong option.
  - R2 added 苦心, 奔走, 努める, 一生懸命, 凝らす and 精錬 to 切瑳's direct quiz exclusions. The label is unchanged.
  - The pinned selector applies an exclusion in both directions, so 苦心 needed no reciprocal edit.
  - The consistency delta reports on R2 and R3 mark the finding resolved, and the correctness delta report found no regression.
- **瑶池 and Digital Daijisen (partially resolved; owner exception):** The batch rule (issue 60, comment 7058679348, point 4) asks each word's Dictionary line to cite JMdict and Digital Daijisen. 瑶池 cites JMdict entry 1914590 and the *Seisenban Nihon Kokugo Daijiten* heading 瑤池, because no Digital Daijisen heading was found.
  - R3 added this sentence to the Dictionary line: “Digital Daijisen has no heading for this word in either spelling on Kotobank or Weblio (checked 2026-12-09).”
  - The consistency reviewer confirmed that the attribution is accurate and the disclosure consistent. It kept coverage UNVERIFIED, because a disclosure neither meets nor amends the requirement.
  - On 2026-12-09 the owner accepted the citation and the dated sentence as published (`c2=accept`). The owner also made the fallback the rule for later batches (`future=true`): when Digital Daijisen has no heading for a word, cite another named dictionary that has one, add a dated note saying where Daijisen was checked, and never label the other dictionary as Daijisen.
  - The reviewer's UNVERIFIED verdict is recorded unchanged in the closure, as owner exception `yochi-daijisen-absence`.

## Optional suggestions, not applied

Nine optional suggestions were weighed against the cards and left unchanged:

- **切瑳 label:** Narrow the label to study or self-cultivation, the consistency reviewer's alternative to exclusions. The exclusions removed the ambiguity without changing the meaning the card teaches.
- **瑶池 wording:** Say that no Digital Daijisen heading “was found”. The owner chose to publish the sentence as it stands; this closure describes the lookup as bounded to those two sites.
- **瑞々しい kana example:** Write the second example in kanji. JMdict marks the word as usually written in kana, and the article says so, so the kana example shows the common spelling.
- **水々しい:** Teach this variant (Daijisen heading 水水しい). The card teaches the 瑞 spelling this batch is about.
- **瑞 as an abbreviation:** Mention 瑞 alone, read ずい, for Sweden or Switzerland. The スイ row already shows 日瑞 and 瑞西 for these countries.
- **切 Metadata line:** The new additional-word-pair line follows a Notes section with no KANJIDIC2 sentence, which the parent already lacked. Other retained cards, such as 不 and 中, use the same line.
- **精練:** Exclude 精練, “thorough training”, as a closer neighbour of 切瑳 than 精錬. 精練 has no card, so no exclusion can be declared; nor do 練磨, 研鑽, 修練, 修養 or 錬磨.
- **Yaochi:** Gloss the romanized name, for example as “the jade pond”. The heading gives ようち, and the line above the examples describes the legendary pond in the Kunlun mountains.
- **切瑳する example:** Show the verb in an example. The article already says the word is uncommon on its own. No attested 切瑳する sentence was at hand, and an invented one could teach an unnatural collocation.

## Scope and evidence

**Shared sample.** The shared sample was:

- all seven new articles;
- the changed reading rows, Metadata lines and direct interactions on 切, 宝, 池 and 章.

**Dictionary support.** The 54 complete dictionary families support four new word identities and eight frozen reading dispositions.

**Readings.** Three on readings are practised: ズイ, サ and ヨウ. One kun reading is practised: みず- on 瑞, through 瑞々しい. 瑞's スイ is kept for recognition only. しるし on 瑞, みが.く on 瑳 and たま on 瑶 are explained as source readings only.

**瑞々しい spelling.** 瑞々しい is usually written in kana; the card teaches the kanji spelling and gives one kana example.

**瑶 and 瑤.** The 瑶 card directs learners to the 13-stroke form, not the older 14-stroke 瑤.

**Links.** All eight mapped kanji–word pairs link both ways.

**Evidence handling.** A reviewer's link to evidence does not imply the reviewer personally read every external source. Kotobank's raw responses differ between fetches, so the dictionary pages were checked by heading and source terms, not byte identity.

**Quiz safety.** The installed checks covered 42 kanji and 44 word meaning-exclusion pairs. The curated distractors are:

- 端, 瑠 and 環 for 瑞;
- 差, 佐 and 理 for 瑳;
- 揺, 謡 and 理 for 瑶.

Selector trials ran against Android core `fb79ecd8` on 2,117 kanji and 5,881 words. None of their meaning-exclusion or reading checks failed, including 118 kanji reading prompts. Each Type stage ran 48 inputs. Removing the new declarations changed 17 results, and every change was a hint: the typing hints 瑞 (for 瑞々しい, nine results) and 王 (for 切瑳, eight results) disappear. No result changed grade. In the recorded trials 瑶池 is drawn from a three-option isolated pool.

Small-pool trials on the current tree ran 85 arms over 切, 宝, 池, 瑞, 瑳, 瑶 and 章, with no hit. The 18 word arms had one hit, inherited from the public parent: a two-card 九 plus 句 pool offers く as a wrong option in 128 of 128 trials. The 爾 plus 泥 trial was not rerun. 爾, 泥, 九 and 句 are byte-identical to the public parent, so both inherited residuals are unchanged; B221 neither introduced nor fixed them.

The reverse reading screen found no new collision on an ordinary reading. It found two new collisions on KANJIDIC2 name readings: in a Starter pool with the target and 瑶 added, 暢 (チョウ) and 雄 (ユウ) can be offered よう as a wrong option. KANJIDIC2 lists よう for both kanji only as a name reading. The consistency reviewer called these name-only and not ordinary on-reading defects. B214 accepted the same kind of case: after 椰 was added, a 露 prompt (ロ) could be offered the name-only reading や.

**Reviewer evidence limits.** Some direct reads delivered only part of a file:

- consistency initial review: `09-reverse-kanji.json` (522 of 1,131 lines) and `words-meaning-04.txt` (19 of 108);
- consistency delta review on R2: `gate-word_quiz.txt` (452 of 915) and `words-meaning-03.txt` (72 of 118).

The reviewers report covering the rest through other reads, which the view counter does not credit.

The receipts record screenshot requests, not confirmed pixel exposure:

- comprehensibility: 15 requests;
- consistency: three in the initial review and one (`mobile-10`) on R3;
- correctness: none.

The comprehensibility reviewer fetched no external page except issue 60 comment 7058679348.

The Digital Daijisen absence for 瑶池 is a bounded lookup, not proof of absence:

- Kotobank's 瑶池 page returned 404;
- its 瑤池 page (2090990) has only the *Seisenban* section;
- Weblio's pages for both spellings show only Wikipedia;
- no reviewer could run a Kotobank search.

The delta reviewers carried their earlier conclusions forward on byte-identical files.

**Validation and delivery limits.** The canonical validator reported zero errors, and the suite passed 528 tests.

Historical lint reported 12 errors and 18 warnings:

- Five errors object to the phonetic key on 瑞 and 瑳 and to the phonetic-compound tag on all three new kanji. The current authoring rules support both.
- Seven errors are retained metadata readings of 切 with no Readings row. 切 declares its table selective, and the public parent already had these gaps.

The metadata scan lists seven whole-run gaps, all on lines of 章 and 切 that this batch did not change. The historical quiz-safety check reported zero errors and 38 warnings.

The examples are not quotations, and dictionary pages support readings, senses and register, not frequency. None of the 11 articles uses a rare glyph.

The authoring ledger verified 2,310 required pairs, including all 810 frozen pairs. The four **locally built** packages hold 11,527 files and 39,356,446 compressed bytes. The local archive verified 11,526 runtime hashes with no legacy warnings.

The 22 browser captures of the 11 articles are not handset, font or scheduling checks, and no Android import receipt was produced for B221. Public signatures, CI, the served ZIP and downloads belong to the later publication receipts.

After publication, 1,127 of the 1,232 frozen source members will have cards and 101 will remain, so this batch does not complete issue 60.
