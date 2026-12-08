I sent the B211 correctness check for the revised candidate 1807d9fd to the N1 kanji completion session. The revision introduced one new minor error; 17 of the 18 articles pass correctness, and coverage is clean for all 18.

**New error (N1, minor) in `kanji/昂.md`:** line 37 now says JMdict "marks only 高ぶる as common." In the dictionary data, 高ぶる carries only the news2/nf44 priority tags, and JMdict reserves its "common" mark for news1, ichi1, spec1, spec2 and gai1. So 高ぶる is not marked common. The previous wording ("whose priority tags belong to 高ぶる") was correct and should be restored, in the article and in the matching ledger entry.

The same kind of claim on 旭 (朝日) and 昌 (繁盛) is correct.

**My original two optional notes:**
- **晃 origin attribution:** resolved; the card now credits Shin Jigen, cited by Kanjipedia.
- **晃晃 / 意気軒昂 typing hints:** resolved as far as correctness goes. The hints are clearer and the articles explain which spelling each card practices. Grading the other spellings Wrong is a quiz-design choice outside my facet.

**Other revised text checked with no defects:** the name-use (jinmeiyō) note on all five kanji, the new examples and quotations, the new 宿る/宿す rows on 宿, and the typing-quiz paragraphs on 隆昌, 隆盛 and 繁栄.

**Two optional wording suggestions:**
- The "JMdict does not list…" lines on 昂, 昌 and 晃 dropped "pinned snapshot", but the evidence is still only that snapshot.
- On 宿, "Unlike the noun やど" compares a noun's transitivity, which doesn't apply.

**Limits:**
- I did no fresh web retrieval; the new dictionary pages and quotations rely on the author's captures.
- The definition of JMdict's "common" mark comes from my knowledge of the dictionary format, since the packet doesn't include it.
- I didn't inspect renders, typing behaviour or quiz pools.

**Disclosures:**
- One broad search matched lines in other batches' review files (B180, B200). I didn't open or use them.
- The required diff contained ledger fields naming other reviewers' findings; I didn't use them for verdicts.

I made no edits.