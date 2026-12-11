B229 delta recheck, r1 4e751459 → r3 89718c03a79c2083b1b569361037fc9b25427e84 (manifest 9df9fd6b…5b91b5). Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

## Verdicts (correctness / scoped coverage)
- kanji/芙.md — CLEAN / CLEAN
- kanji/芹.md — CLEAN / CLEAN
- kanji/苑.md — CLEAN / CLEAN
- kanji/蓉.md — CLEAN / CLEAN
- words/外苑.md — CLEAN / CLEAN
- kanji/外.md — CLEAN / CLEAN
- words/芙蓉.md and words/芹.md: unchanged. Their bindings match r1 (24e6fec0…, 9f7dbe6e…), so my r1 CLEAN / CLEAN stands.
No NEEDS FIX findings.

## Reconciliation of my r1 report
1. **蓮 overlap in the 芙/蓉 meaning quiz:** resolved for B229, no change needed. Severity is now none at B229 (was Low–Medium).
   - Evidence: the author states there is no 蓮 kanji card and that 荷 is titled "load; baggage; burden".
   - I could not confirm that 蓮 is absent; the packet has no repo listing. I accept the author's statement.
   - The obligation for the future 蓮 card to exclude 芙 and 蓉 is the right remedy.
2. **Kanjipedia evidence for 舗 フ / 陶 ヨウ:** resolved. I verified both claims on the live pages:
   - kanjipedia.jp/kanji/0006315500 (舗) gives on readings ホ and, marked 外 (outside the jōyō list), フ.
   - kanjipedia.jp/kanji/0005195200 (陶) gives on readings トウ and, marked 外, ヨウ; kun すえ.
   - Both cards' collision rationale is therefore accurate. I did not see the `collisionReadingProvenance` ledger itself, because it is not in the packet.
3. **Optional: loan note on 芹菜:** resolved; it was applied. The wording is correct (see below).
4. **Optional: keep 芙蓉 examples in kanji:** optional, kept. I agree.
5. **Optional: 外苑 in 外's Common words:** optional, kept. I agree; the required reciprocal pair justifies it.
6. **Optional: add 芙蓉蟹 フーヨーハイ:** optional, not applied. Fine.

## New and changed claims
- **苑 オン row (鹿苑 / 鹿野苑):** correct.
  - Live Daijisen 鹿苑 entry: 「ろくおん〔ロクヲン〕【鹿苑】⇒鹿野苑ろくやおん」. This supports "another name for 鹿野苑 (ろくやおん)" and the reading ろくおん, in which 苑 supplies おん.
  - Live Daijisen 鹿野苑 entry: a park in the ancient kingdom of 波羅奈国 in central India where Śākyamuni first preached after his enlightenment, corresponding to present-day Sarnath in the northern suburbs of Varanasi; the entry ends with 鹿苑 as another name. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the entry's opening and closing clauses.]
  - That entry confirms "Deer Park", "present-day Sarnath", "near Varanasi" and "where the Buddha first preached". JMdict 1917050 ("Magadaava (where Buddha delivered his first sermon); The Deer Park") agrees, as do Nipponica and Heibonsha on the same page.
  - Nuance, not a defect: Nihon Kokugo Daijiten also gives a separate word 鹿苑 read ろくえん, meaning an ordinary deer park. The card attributes its gloss only to Daijisen, which it quotes correctly, so the attribution is accurate.
- **芹 キン row (芹菜):** correct. JMdict 2854372 has `lsource xml:lang="chi"` qíncài, and JMdict conventionally writes loanword readings in katakana. That supports "a loanword from Chinese (qíncài), which is why JMdict writes its reading in katakana".
- **外苑 (庭園 ていえん):** correct. JMdict 1436140 gives 庭園 / ていえん, "garden; park" (ichi1, news1).
- **苑 Metadata:** correct. The new Kotobank links 鹿苑-663290 and 鹿野苑-152696 resolve to the cited Daijisen entries, and entry 1917050 is the 鹿野苑 entry.
- **外 Metadata:** correct. Entry 1613950 is 外苑.

## Regression check
- **Source-only intro sentence.** It was removed from 芙, 芹 and 蓉, none of which has a source-only row, so the removal is correct. It is kept on 苑, whose う.つ row is still marked source-only, which is also correct.
- **Unchanged parts.** Frontmatter, selected readings, exclusions, distractors and declarations (04) are unchanged from r1. Reading allocation and links are intact. The retained 外 diff (03) now equals the r1 diff plus the Metadata line, and nothing else in 外 changed.
- **Placement.** Every edit is inside its intended passage. I found no new unsourced claims.

## Optional suggestions (not defects)
- **外 Metadata wording.** 外 says "continuation snapshot 2026-12-01"; the new cards say "continuation 2026-12-01". The "Additional word pair:" prefix is also unique to this line. Harmonise only if the house style differs. I cannot see other retained cards to compare.
- **苑 オン row: possible example.** 鹿苑寺 (ろくおんじ), the formal name of Kinkaku-ji, would be a familiar hook for the ろくおん reading. This is not needed for the card to be usable.

## Exact material read
- **Packet** `b229-89718c03a79c-blind`, read completely:
  - shared-read-list.json
  - 01-snapshot.json
  - 02-articles-01.txt, 02-articles-02.txt and 02-articles-03.txt
  - 03-retained.diff
  - 04-declarations.json
  - 05-relevant-families-01.xml and 05-relevant-families-02.xml
  - 06-publisher-evidence.json
  - 08-article-delta.diff
  - 09-revision-bindings.json
- **Delta evidence** `b229-89718c03a79c-delta-evidence`: revision-sources.json and jmdict-entries.xml.
- **Live public pages:**
  - kotobank.jp/word/鹿苑-663290
  - kotobank.jp/word/鹿野苑-152696
  - kanjipedia.jp/kanji/0006315500 (舗)
  - kanjipedia.jp/kanji/0005195200 (陶)

## Limits
- **Not read:** the progress ledger (collisionReadingProvenance), stroke files, the repo, and the native quiz and Type trial outputs.
- **Accepted on the author's word:** that the quiz reruns passed, and that no 蓮 card exists.
- **Live pages:** checked only for the claims above.
- **Method:** no Git, edits, commands or other agents were used.